"""Build orchestration: acquire → verify → convert → write library → export."""

from __future__ import annotations

import logging
import re
import shutil
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

from . import CONVERTER_VERSION, convert, fetch
from .indexes import write_exports
from .manifest import Document, load_all
from .state import State
from .taxonomy import load_taxonomy

log = logging.getLogger("kb")


def slug(text: str, n: int = 60) -> str:
    s = re.sub(r"[^\w\s-]", "", text.lower())
    s = re.sub(r"[\s_]+", "-", s)
    return re.sub(r"-+", "-", s).strip("-")[:n].rstrip("-")


class Layout:
    """Where everything lives inside knowledge-base/."""

    def __init__(self, kb_root: Path):
        self.root = kb_root
        self.manual = kb_root / "_manual"
        self.state = kb_root / "_state" / "state.json"
        self.export = kb_root / "_export"
        self.reports = kb_root / "_reports"
        self.cache = kb_root / ".cache"
        self.logs = kb_root / "_logs"

    def group_dir(self, group) -> Path:
        return self.root / group.folder

    def md_path(self, group, doc: Document) -> Path:
        return self.group_dir(group) / "docs" / f"{doc.id}-{slug(doc.label)}.md"

    def original_path(self, group, doc: Document) -> Path:
        return self.group_dir(group) / "originals" / f"{doc.id}-{slug(doc.label)}.pdf"

    def manual_file(self, doc: Document) -> Path | None:
        for ext in (".pdf", ".html", ".htm"):
            p = self.manual / f"{doc.id}{ext}"
            if p.exists():
                return p
        return None

    def rel(self, p: Path) -> str:
        return p.relative_to(self.root).as_posix()


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------- conversion job
def _convert_job(kind: str, path: str, url: str, layout_max_pages: int = 400, ocr: dict | None = None) -> dict:
    """Runs in a worker process."""
    data = Path(path).read_bytes()
    ocr = {"enabled": True, "max_pages": 300, "dpi": 200, "language": "eng", **(ocr or {})}
    try:
        if kind == "pdf":
            md, pages, engine = convert.pdf_to_markdown(data, layout_max_pages)
            if not convert.pdf_has_text(md) and ocr["enabled"] and convert.ocr_available():
                md, pages, engine = convert.pdf_ocr_to_markdown(data, ocr["max_pages"], ocr["dpi"], ocr["language"])
            if not convert.pdf_has_text(md):
                return {"ok": False, "error": "PDF has no text layer (scanned image) and OCR is unavailable or found no text",
                        "status": "NO_TEXT_LAYER", "page_count": pages}
            return {"ok": True, "body": md, "page_count": pages, "engine": engine}
        md, engine = convert.html_to_markdown(data, url)
        if len(md) < 200:
            return {"ok": False, "error": "Page has almost no extractable text", "status": "EMPTY_CONTENT"}
        return {"ok": True, "body": md, "page_count": None, "engine": engine}
    except Exception as e:  # noqa: BLE001 — report, never crash the build
        return {"ok": False, "error": f"{type(e).__name__}: {e}"[:300], "status": "CONVERSION_FAILED"}


# ---------------------------------------------------------------------- builder
class Builder:
    def __init__(self, cfg: dict):
        self.cfg = cfg
        paths = cfg["_paths"]
        self.groups = load_taxonomy(paths["taxonomy_file"])
        self.url_list_dir = paths["url_list_dir"]
        self.L = Layout(paths["kb_root"])
        self.state = State(self.L.state)

    # .................................................................. validate
    def validate(self, only=None):
        return load_all(self.url_list_dir, self.groups, only)

    # ..................................................................... build
    def build(self, only: list[str] | None = None, force: bool = False, offline: bool = False,
              limit: int | None = None, dry_run: bool = False, ids: list[str] | None = None) -> dict:
        manifests, errors, warnings = self.validate(only)
        for w in warnings:
            log.warning(w)
        if errors:
            for e in errors:
                log.error(e)
            raise SystemExit(f"{len(errors)} manifest error(s) — fix url-lists/ before building.")

        jobs: list[tuple] = []
        for m in manifests:
            docs = [d for d in m.documents if not ids or d.id in ids]
            jobs += [(m.group, d) for d in (docs[:limit] if limit else docs)]
        log.info("Building %d document(s) across %d group(s)", len(jobs), len({g.id for g, _ in jobs}))

        if dry_run:
            for g, d in jobs:
                tag = "restricted" if d.licence == "restricted" else d.type
                print(f"{d.id:14} {tag:10} {d.url}\n{'':25}→ {self.L.rel(self.L.md_path(g, d))}")
            return {"documents": len(jobs)}

        self.L.cache.mkdir(parents=True, exist_ok=True)
        fetcher = fetch.Fetcher(self.cfg)
        summary: dict[str, int] = {}

        # Phase 1 — acquire (threads; network-bound)
        acquired = []
        with ThreadPoolExecutor(max_workers=self.cfg["download"]["workers"]) as pool:
            futs = {pool.submit(self._acquire, fetcher, g, d, force, offline): (g, d) for g, d in jobs}
            for i, fut in enumerate(as_completed(futs), 1):
                g, d = futs[fut]
                try:
                    res = fut.result()
                except Exception as e:  # noqa: BLE001
                    res = fetch.FetchResult(fetch.NETWORK_ERROR, url=d.url, error=f"{type(e).__name__}: {e}")
                acquired.append((g, d, res))
                log.info("[%d/%d] %-14s %-22s %s", i, len(jobs), d.id, res.status, res.error or "")

        # Phase 2 — decide what needs converting
        to_convert = []
        for g, d, res in acquired:
            prev = self.state.get(d.id)
            entry = self._base_entry(d, prev, res)
            if res.status == fetch.NOT_MODIFIED or (
                res.status in fetch.GOOD and not force and res.sha256 and res.sha256 == prev.get("sha256")
                and self._has_output(g, d, prev)
            ):
                entry["retrieval_status"] = "UNCHANGED"
                self.state.put(d.id, {**prev, **entry})
                summary["UNCHANGED"] = summary.get("UNCHANGED", 0) + 1
                continue
            if res.status in fetch.GOOD and res.content:
                cache = self.L.cache / f"{d.id}.{res.kind}"
                cache.write_bytes(res.content)
                to_convert.append((g, d, res, entry, cache))
                continue
            # failed retrieval
            self._record_failure(g, d, prev, entry, res)
            summary[res.status] = summary.get(res.status, 0) + 1

        # Phase 3 — convert (processes; CPU-bound)
        if to_convert:
            log.info("Converting %d document(s)…", len(to_convert))
            with ProcessPoolExecutor(max_workers=self.cfg["conversion"]["workers"]) as pool:
                futs = {pool.submit(_convert_job, res.kind, str(cache), res.final_url or d.url,
                                   int(self.cfg["conversion"].get("layout_max_pages", 400)),
                                   self.cfg["conversion"].get("ocr", {})): (g, d, res, entry, cache)
                        for g, d, res, entry, cache in to_convert}
                for fut in as_completed(futs):
                    g, d, res, entry, cache = futs[fut]
                    try:
                        out = fut.result()
                    except Exception as e:  # noqa: BLE001
                        out = {"ok": False, "error": str(e), "status": "CONVERSION_FAILED"}
                    status = self._write_document(g, d, res, entry, cache, out)
                    summary[status] = summary.get(status, 0) + 1
                    log.info("  converted %-14s %s", d.id, status)

        # Housekeeping, exports, reports
        processed_groups = {g.id for g, _ in jobs}
        all_manifests, _, _ = load_all(self.url_list_dir, self.groups)
        self._prune(all_manifests, processed_groups, full=not ids and not limit)
        self.state.save()
        write_exports(self.L, self.groups, all_manifests, self.state, self.cfg)
        shutil.rmtree(self.L.cache, ignore_errors=True)
        log.info("Summary: %s", ", ".join(f"{k}={v}" for k, v in sorted(summary.items())))
        return summary

    # ............................................................... internals
    def _has_output(self, g, d, prev) -> bool:
        return (prev.get("converter_version") == CONVERTER_VERSION and prev.get("url") == d.url
                and not prev.get("stub") and self.L.md_path(g, d).exists())

    def _acquire(self, fetcher: fetch.Fetcher, g, d: Document, force: bool, offline: bool):
        manual = self.L.manual_file(d)
        if manual:
            kind = "pdf" if manual.suffix == ".pdf" else "html"
            return fetch.FetchResult(fetch.MANUAL, url=d.url, final_url=d.url, kind=kind,
                                     content=manual.read_bytes())
        prev = self.state.get(d.id)
        if offline:
            orig = self.L.original_path(g, d)
            if orig.exists():
                return fetch.FetchResult(fetch.OK, url=d.url, final_url=prev.get("resolved_url", d.url),
                                         kind="pdf", content=orig.read_bytes())
            return fetch.FetchResult(fetch.NETWORK_ERROR, url=d.url, error="offline: no local original")
        prev_for_cond = None if force else {**prev, "has_output": self._has_output(g, d, prev)}
        return fetcher.fetch(d, prev_for_cond)

    def _base_entry(self, d: Document, prev: dict, res: fetch.FetchResult) -> dict:
        e = {"url": d.url, "checked_at": _now(), "retrieval_status": res.status,
             "last_error": res.error or "", "http_status": res.http_status}
        if res.status in fetch.GOOD:
            e["last_error"] = ""
        if res.etag:
            e["etag"] = res.etag
        if res.last_modified:
            e["last_modified"] = res.last_modified
        if res.title_score is not None:
            e["title_score"] = res.title_score
        return e

    def _record_failure(self, g, d, prev, entry, res) -> None:
        md = self.L.md_path(g, d)
        if self._has_output(g, d, prev):
            # Keep the last good copy; flag it so the report shows the source needs attention.
            entry["stale"] = True
            self.state.put(d.id, {**prev, **entry})
            return
        retrieval = {"retrieval_status": res.status, "retrieval_error": res.error,
                     "checked": entry["checked_at"][:10], "access": d.access}
        md.parent.mkdir(parents=True, exist_ok=True)
        hint = f"{self.L.root.name}/{self.L.rel(self.L.manual / (d.id + '.pdf'))}"
        md.write_text(convert.stub_markdown(d, g, retrieval, hint), encoding="utf-8")
        self.state.put(d.id, {**entry, "stub": True, "has_output": False,
                              "md_path": self.L.rel(md), "converter_version": CONVERTER_VERSION})

    def _write_document(self, g, d, res, entry, cache: Path, out: dict) -> str:
        md = self.L.md_path(g, d)
        md.parent.mkdir(parents=True, exist_ok=True)
        prev = self.state.get(d.id)
        if not out.get("ok"):
            res2 = fetch.FetchResult(out.get("status", "CONVERSION_FAILED"), url=d.url, error=out.get("error", ""))
            entry.update(retrieval_status=res2.status, last_error=res2.error)
            self._record_failure(g, d, prev, entry, res2)
            return res2.status

        original_rel = None
        orig = self.L.original_path(g, d)
        st = self.cfg["storage"]
        if res.kind == "pdf" and st["keep_original_pdfs"] and len(res.content) <= st["max_original_mb"] * 2**20:
            orig.parent.mkdir(parents=True, exist_ok=True)
            if cache.resolve() != orig.resolve():
                shutil.copyfile(cache, orig)
            original_rel = "../originals/" + orig.name
        elif orig.exists():
            orig.unlink()

        today = datetime.now(timezone.utc).date().isoformat()
        retrieval = {
            "resolved_url": res.final_url if res.final_url != d.url else "",
            "format": res.kind,
            "page_count": out.get("page_count"),
            "retrieved": today,
            "retrieval_status": res.status,
            "sha256": res.sha256,
            "converter": f"{out.get('engine')}/{CONVERTER_VERSION}",
        }
        text = convert.document_markdown(d, g, out["body"], retrieval, original_rel)
        md.write_text(text, encoding="utf-8")
        self.state.put(d.id, {
            **entry, "resolved_url": res.final_url, "kind": res.kind, "sha256": res.sha256,
            "bytes": len(res.content), "page_count": out.get("page_count"),
            "word_count": convert.word_count(out["body"]), "engine": out.get("engine"),
            "converter_version": CONVERTER_VERSION, "md_path": self.L.rel(md),
            "original_path": self.L.rel(orig) if original_rel else "",
            "retrieved_at": today, "changed_at": today if res.sha256 != prev.get("sha256") else prev.get("changed_at", today),
            "stub": False, "stale": False, "has_output": True,
        })
        return "CONVERTED" if res.status != fetch.MANUAL else "CONVERTED_MANUAL"

    def _prune(self, manifests, processed_groups: set[str], full: bool) -> None:
        """Delete docs/originals no longer referenced by a manifest (only for groups built in full)."""
        if not full:
            return
        keep_ids = set()
        for m in manifests:
            expected = set()
            for d in m.documents:
                keep_ids.add(d.id)
                expected.add(self.L.md_path(m.group, d))
                expected.add(self.L.original_path(m.group, d))
            if m.group.id not in processed_groups:
                continue
            for sub in ("docs", "originals"):
                folder = self.L.group_dir(m.group) / sub
                if folder.exists():
                    for f in folder.iterdir():
                        if f.is_file() and f not in expected:
                            log.info("prune %s", self.L.rel(f))
                            f.unlink()
        if processed_groups >= {m.group.id for m in manifests}:
            self.state.prune(keep_ids)
