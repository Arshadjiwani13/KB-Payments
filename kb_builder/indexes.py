"""Browsable indexes (README.md per folder), catalogue, chunk export and build report."""

from __future__ import annotations

import csv
import io
import json
from urllib.parse import urlparse
from collections import Counter
from datetime import datetime, timezone

from .chunking import chunk_markdown
from .convert import parse_front_matter

PROBLEM_HELP = {
    "BLOCKED": "Publisher refused automated download — add the file under `_manual/` or find an open mirror.",
    "NOT_FOUND": "URL is dead — update the manifest URL.",
    "TITLE_MISMATCH": "URL returns a different document — correct the manifest URL.",
    "EXPECTED_PDF_GOT_HTML": "URL now opens a web page — point the manifest at the PDF.",
    "ROBOTS_DISALLOWED": "robots.txt disallows bots — add the file under `_manual/`.",
    "NETWORK_ERROR": "Network error/timeouts — usually transient; retried next run.",
    "HTTP_ERROR": "Server error — usually transient; retried next run.",
    "NO_TEXT_LAYER": "Scanned PDF and OCR unavailable — install Tesseract (`apt-get install tesseract-ocr`) or add a text version.",
    "TOO_LARGE": "File exceeds download size limit.",
    "CONVERSION_FAILED": "Converter error — see last_error.",
    "EMPTY_CONTENT": "Page has no extractable text (likely JavaScript-rendered) — add a PDF under `_manual/`.",
}


def _md_escape(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ")


def _rows(manifests, state):
    for m in manifests:
        for d in m.documents:
            st = state.get(d.id)
            yield m.group, d, st


def _availability(st: dict) -> str:
    if st.get("has_output") and not st.get("stub"):
        return "stale" if st.get("stale") else "available"
    if st.get("retrieval_status") == "RESTRICTED":
        return "restricted"
    return "missing" if st else "not built"


def write_exports(L, groups, manifests, state, cfg) -> None:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    (L.export / "chunks").mkdir(parents=True, exist_ok=True)
    L.reports.mkdir(parents=True, exist_ok=True)
    ch = cfg["chunking"]

    catalog = []
    per_group = {g: Counter() for g in groups}
    problems = []
    for g, d, st in _rows(manifests, state):
        avail = _availability(st)
        per_group[g.id][avail] += 1
        row = {
            "id": d.id, "group": g.id, "also_in": d.also_in, "title": d.label, "source": d.source,
            "regulator": d.regulator, "jurisdiction": d.jurisdiction, "doc_type": d.doc_type,
            "tier": d.tier, "status": d.status, "effective_date": d.effective_date,
            "licence": d.licence, "url": d.url, "type": d.type, "availability": avail,
            "retrieval_status": st.get("retrieval_status", ""), "last_error": st.get("last_error", ""),
            "checked_at": st.get("checked_at", ""), "retrieved_at": st.get("retrieved_at", ""),
            "page_count": st.get("page_count"), "word_count": st.get("word_count"),
            "md_path": st.get("md_path", ""), "original_path": st.get("original_path", ""),
        }
        catalog.append(row)
        if avail in ("missing", "stale"):
            problems.append(row)

    (L.export / "catalog.json").write_text(json.dumps(catalog, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(catalog[0].keys()) if catalog else ["id"])
    w.writeheader()
    for r in catalog:
        w.writerow({**r, "also_in": ";".join(r["also_in"])})
    (L.export / "catalog.csv").write_text(buf.getvalue(), encoding="utf-8")

    # Chunks (one JSONL per group)
    total_chunks = 0
    for m in manifests:
        out = []
        for d in m.documents:
            st = state.get(d.id)
            if not st.get("has_output") or st.get("stub") or not st.get("md_path"):
                continue
            p = L.root / st["md_path"]
            if not p.exists():
                continue
            fm, body = parse_front_matter(p.read_text(encoding="utf-8"))
            body = body.split("\n---\n", 1)[-1]          # drop the citation header block
            for i, c in enumerate(chunk_markdown(body, ch["target_tokens"], ch["max_tokens"], ch["overlap_tokens"]), 1):
                heading = " > ".join(c["heading_path"])
                out.append({
                    "chunk_id": f"{d.id}#{i:04d}", "doc_id": d.id, "title": d.label,
                    "group": m.group.id, "group_title": m.group.title, "also_in": d.also_in,
                    "source": d.source, "regulator": d.regulator, "jurisdiction": d.jurisdiction,
                    "doc_type": d.doc_type, "tier": d.tier, "status": d.status,
                    "effective_date": d.effective_date, "source_url": d.url,
                    "page_start": c["page_start"], "page_end": c["page_end"],
                    "heading_path": c["heading_path"], "tokens": c["tokens"],
                    "md_path": st["md_path"], "retrieved_at": st.get("retrieved_at", ""),
                    "text": c["text"],
                    # Embed `context + "\n\n" + text`; kept separate so the text is not stored twice.
                    "context": f"{d.label}" + (f" — {heading}" if heading else ""),
                })
        total_chunks += len(out)
        path = L.export / "chunks" / f"{m.group.id}.jsonl"
        if out:
            path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out), encoding="utf-8")
        elif path.exists():
            path.unlink()

    # Group READMEs
    for m in manifests:
        gdir = L.group_dir(m.group)
        gdir.mkdir(parents=True, exist_ok=True)
        c = per_group[m.group.id]
        lines = [
            f"# {m.group.id} — {m.group.title}", "",
            f"**Scope:** {m.group.schemes}", "",
            f"**Sub-topics:** {m.group.subtopics}", "",
            f"Documents: **{len(m.documents)}** · available **{c['available']}** · stale **{c['stale']}** · "
            f"restricted (link only) **{c['restricted']}** · missing **{c['missing'] + c['not built']}**  ",
            f"Source list: [`url-lists/{m.path.name}`](../../url-lists/{m.path.name}) · last reviewed {m.last_reviewed or '—'}", "",
            "| ID | Document | Publisher | Juris. | Type | Tier | Status | Date | Library | Original |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        for d in m.documents:
            st = state.get(d.id)
            avail = _availability(st)
            md_rel = st.get("md_path", "")
            title = _md_escape(d.label)
            link = f"[{title}]({md_rel.split('/', 1)[-1]})" if md_rel else title
            orig = st.get("original_path", "")
            orig_link = f"[PDF]({orig.split('/', 1)[-1]})" if orig else ""
            badge = {"available": "✅", "stale": "⚠️ stale", "restricted": "🔒 link only",
                     "missing": f"❌ {st.get('retrieval_status', '')}", "not built": "⏳"}[avail]
            lines.append(f"| `{d.id}` | {link} | {_md_escape(d.source)} | {d.jurisdiction} | {d.doc_type} | "
                         f"{d.tier} | {d.status} | {d.effective_date} | {badge} | {orig_link} |")
        related = [(om, d) for om in manifests if om.group.id != m.group.id
                   for d in om.documents if m.group.id in (d.also_in or [])]
        if related:
            lines += ["", "## Also relevant — stored in other groups", "",
                      "Each document is stored once; these live in another group but cover this group's topics.", "",
                      "| ID | Document | Stored in | Juris. | Type | Library |", "|---|---|---|---|---|---|"]
            for om, d in related:
                st = state.get(d.id)
                md_rel = st.get("md_path", "")
                title = _md_escape(d.label)
                link = f"[{title}](../{md_rel})" if md_rel else f"[{title}]({d.url})"
                lines.append(f"| `{d.id}` | {link} | {om.group.id} | {d.jurisdiction} | {d.doc_type} | "
                             f"{'✅' if _availability(st) in ('available', 'stale') else '🔗 source link'} |")
        lines += ["", f"_Generated {now} by `python main.py build`._", ""]
        (gdir / "README.md").write_text("\n".join(lines), encoding="utf-8")

    # Library README
    tot = Counter()
    for c in per_group.values():
        tot.update(c)
    present = {m.group.id: m for m in manifests}
    lines = [
        "# Payments Knowledge Library", "",
        "Curated, verified reference documents on payments — rails, standards, regulation, risk, "
        f"operations and data — organised by the {len(groups)}-group taxonomy in [`taxonomy.yaml`](../taxonomy.yaml). "
        "Built automatically from the source lists in [`url-lists/`](../url-lists/).", "",
        f"**{len(catalog)}** catalogued documents · **{tot['available']}** available in full · "
        f"**{tot['stale']}** stale · **{tot['restricted']}** restricted (link only) · "
        f"**{tot['missing'] + tot['not built']}** missing · **{total_chunks:,}** retrieval chunks  ",
        f"Last build: {now}", "",
        "| Group | Title | Docs | Available | Missing |", "|---|---|---|---|---|",
    ]
    for gid, g in groups.items():
        if gid in present:
            c = per_group[gid]
            lines.append(f"| {gid} | [{g.title}]({g.folder}/README.md) | {len(present[gid].documents)} | "
                         f"{c['available'] + c['stale']} | {c['missing'] + c['not built']} |")
        else:
            lines.append(f"| {gid} | {g.title} | 0 | 0 | — no source list yet |")
    lines += [
        "", "## How to use", "",
        "- **Browse:** open a group folder; each document is a Markdown file in `docs/` with its original PDF in `originals/`.",
        "- **Search / RAG:** `_export/chunks/<GROUP>.jsonl` holds heading-aware chunks (~900 tokens) with full metadata "
        "(jurisdiction, regulator, tier, status, page numbers, source URL). Embed `context + \"\\n\\n\" + text` (document title and heading path, then the chunk).",
        "- **Catalogue:** `_export/catalog.csv` / `catalog.json` list every document and its retrieval status.",
        "- **Problems:** [`_reports/build-report.md`](_reports/build-report.md) lists documents that need attention; "
        "[`_reports/manual-downloads.md`](_reports/manual-downloads.md) is the checklist for adding blocked ones by hand.",
        "- **Add a blocked document by hand:** save it as `_manual/<document-id>.pdf` (or `.html`) and push; "
        "the next build converts it.", "",
        "Content belongs to the respective publishers and is reproduced for reference with attribution; "
        "licensed/paywalled sources are catalogued as links only.", "",
    ]
    (L.root / "README.md").write_text("\n".join(lines), encoding="utf-8")

    # Build report
    lines = [f"# Build report — {now}", "",
             f"{len(problems)} document(s) need attention.", "",
             "| ID | Group | Document | Status | Detail | What to do |", "|---|---|---|---|---|---|"]
    for r in sorted(problems, key=lambda r: (r["retrieval_status"], r["id"])):
        lines.append(f"| `{r['id']}` | {r['group']} | [{_md_escape(r['title'])}]({r['url']}) | "
                     f"{r['retrieval_status']}{' (stale copy kept)' if r['availability'] == 'stale' else ''} | "
                     f"{_md_escape(r['last_error'])[:160]} | {PROBLEM_HELP.get(r['retrieval_status'], '')} |")
    counts = Counter(r["retrieval_status"] for r in catalog)
    lines += ["", "## Retrieval status counts", "", "| Status | Count |", "|---|---|"]
    lines += [f"| {k or 'not built yet'} | {v} |" for k, v in counts.most_common()]
    (L.reports / "build-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Manual-download checklist: documents the builder cannot fetch, with the exact file name to save as.
    todo = [r for r in problems if r["availability"] == "missing"]
    by_host: dict[str, list] = {}
    for r in todo:
        by_host.setdefault(urlparse(r["url"]).netloc.removeprefix("www."), []).append(r)
    lines = [f"# Manual downloads — {now}", "",
             f"{len(todo)} document(s) cannot be downloaded automatically (publisher blocks bots, robots.txt, or "
             "site errors). For each one:", "",
             "1. Open the link in your browser (sign in if the publisher requires it) and save the file.",
             "2. Rename it exactly as shown in **Save as** (`.pdf` for PDFs; for web pages use the browser's "
             "*Save page as → Webpage, HTML only* and the `.html` name).",
             "3. Upload it to `knowledge-base/_manual/` — on GitHub: open that folder → **Add file → Upload files** "
             "→ commit.",
             "4. The next build converts it to Markdown, chunks it and lists it as available.", ""]
    for host in sorted(by_host, key=lambda h: (-len(by_host[h]), h)):
        lines += [f"## {host} ({len(by_host[host])})", "", "| Done | ID | Document | Download | Save as |",
                  "|---|---|---|---|---|"]
        for r in sorted(by_host[host], key=lambda r: r["id"]):
            ext = "pdf" if r["type"] == "pdf" else "html"
            lines.append(f"| ☐ | `{r['id']}` | {_md_escape(r['title'])} | [link]({r['url']}) | "
                         f"`_manual/{r['id']}.{ext}` |")
        lines.append("")
    (L.reports / "manual-downloads.md").write_text("\n".join(lines), encoding="utf-8")
