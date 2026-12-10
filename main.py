#!/usr/bin/env python3
"""
Payments Knowledge Base Builder — command-line entry point.

    python main.py validate                      # check url-lists/ against the schema
    python main.py build                         # build every group (incremental)
    python main.py build --group G02 G05         # build selected groups
    python main.py build --group G02 --force     # re-download and re-convert
    python main.py build --dry-run               # show what would be fetched and where
    python main.py build --offline               # re-convert from committed originals only
    python main.py check-links --group G03       # verify URLs without writing documents
    python main.py export                        # rebuild indexes and chunk export only
    python main.py discover --group G03          # search the web for candidate sources

Output goes to knowledge-base/ (see config.yaml) and is committed to the
repository by .github/workflows/build-knowledge-base.yml.
"""

from __future__ import annotations

import argparse
import logging
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from kb_builder.config import load_config


def _setup_logging(kb_root: Path, verbose: bool, command: str) -> None:
    fmt = logging.Formatter("%(asctime)s %(levelname)-7s %(message)s", "%H:%M:%S")
    root = logging.getLogger()
    root.setLevel(logging.DEBUG if verbose else logging.INFO)
    sh = logging.StreamHandler(sys.stdout)
    sh.setFormatter(fmt)
    root.addHandler(sh)
    log_dir = kb_root / "_logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    fh = logging.FileHandler(log_dir / f"last-{command}.log", mode="w", encoding="utf-8")
    fh.setFormatter(fmt)
    root.addHandler(fh)
    for noisy in ("urllib3", "trafilatura", "htmldate", "charset_normalizer"):
        logging.getLogger(noisy).setLevel(logging.WARNING)


def _groups(arg: list[str] | None) -> list[str] | None:
    if not arg or [a.upper() for a in arg] == ["ALL"]:
        return None
    out = []
    for a in arg:
        for part in a.replace(",", " ").split():
            part = part.upper()
            out.append(f"G{int(part.lstrip('G')):02d}")
    return out


def cmd_validate(builder, args) -> int:
    manifests, errors, warnings = builder.validate(_groups(args.group))
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    n = sum(len(m.documents) for m in manifests)
    print(f"\n{len(manifests)} manifest(s), {n} document(s), {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors or (args.strict and warnings) else 0


def cmd_build(builder, args) -> int:
    builder.build(only=_groups(args.group), force=args.force, offline=args.offline,
                  limit=args.limit, dry_run=args.dry_run, ids=args.id)
    return 0


def cmd_export(builder, args) -> int:
    from kb_builder.indexes import write_exports
    from kb_builder.manifest import load_all
    manifests, _, _ = load_all(builder.url_list_dir, builder.groups)
    write_exports(builder.L, builder.groups, manifests, builder.state, builder.cfg)
    print(f"Indexes and exports written under {builder.L.root}")
    return 0


def cmd_check_links(builder, args) -> int:
    from kb_builder import fetch
    manifests, errors, _ = builder.validate(_groups(args.group))
    if errors:
        print("\n".join(errors))
        return 1
    fetcher = fetch.Fetcher(builder.cfg)
    docs = [(m.group, d) for m in manifests for d in m.documents]
    with ThreadPoolExecutor(builder.cfg["download"]["workers"]) as pool:
        results = list(pool.map(lambda gd: (gd[0], gd[1], fetcher.fetch(gd[1])), docs))
    lines = ["| ID | Group | Status | Detail | URL |", "|---|---|---|---|---|"]
    bad = 0
    for g, d, r in results:
        if r.status not in fetch.GOOD:
            bad += 1
        lines.append(f"| `{d.id}` | {g.id} | {r.status} | {r.error[:120]} | {d.url} |")
        print(f"{d.id:14} {r.status:22} {r.error[:90]}")
    out = builder.L.reports / "link-health.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"# Link health\n\n{len(results) - bad}/{len(results)} OK\n\n" + "\n".join(lines) + "\n",
                   encoding="utf-8")
    print(f"\n{len(results) - bad}/{len(results)} OK — report: {out}")
    return 0


def cmd_discover(builder, args) -> int:
    from discover import run_discovery
    for gid in _groups(args.group) or []:
        run_discovery(group_id=gid, output_dir=builder.url_list_dir / "candidates",
                      max_results_per_query=args.max_results, min_score=args.min_score)
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Payments Knowledge Base Builder",
                                formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    p.add_argument("--config", help="path to config.yaml (default: ./config.yaml)")
    p.add_argument("--output", "-o", help="override kb_root output directory")
    p.add_argument("-v", "--verbose", action="store_true")
    sub = p.add_subparsers(dest="command", required=True)

    v = sub.add_parser("validate", help="validate url-lists/ manifests")
    v.add_argument("--group", "-g", nargs="*")
    v.add_argument("--strict", action="store_true", help="treat warnings as errors")

    b = sub.add_parser("build", help="download, verify, convert and index")
    b.add_argument("--group", "-g", nargs="*", help="G01 … G21 or ALL (default: ALL)")
    b.add_argument("--id", nargs="*", help="only these document ids (testing)")
    b.add_argument("--force", action="store_true", help="ignore cache; re-download and re-convert")
    b.add_argument("--offline", action="store_true", help="no network; reconvert committed originals/_manual")
    b.add_argument("--limit", type=int, help="max documents per group (testing)")
    b.add_argument("--dry-run", action="store_true", help="list what would be fetched, write nothing")

    c = sub.add_parser("check-links", help="verify every URL without writing documents")
    c.add_argument("--group", "-g", nargs="*")

    sub.add_parser("export", help="rebuild READMEs, catalogue, chunks and report from existing output")

    d = sub.add_parser("discover", help="web-search candidate sources into url-lists/candidates/")
    d.add_argument("--group", "-g", nargs="+", required=True)
    d.add_argument("--max-results", type=int, default=8)
    d.add_argument("--min-score", type=int, default=1)

    args = p.parse_args(argv)
    cfg = load_config(args.config)
    if args.output:
        from kb_builder.config import resolve
        cfg["_paths"]["kb_root"] = resolve(args.output)
    _setup_logging(cfg["_paths"]["kb_root"], args.verbose, args.command)

    from kb_builder.pipeline import Builder
    builder = Builder(cfg)
    return {"validate": cmd_validate, "build": cmd_build, "export": cmd_export,
            "check-links": cmd_check_links, "discover": cmd_discover}[args.command](builder, args)


if __name__ == "__main__":
    sys.exit(main())
