"""PDF / HTML → Markdown with YAML front-matter.

PDFs go through ``pymupdf4llm`` (keeps headings, lists and tables, drops running
headers/footers); plain PyMuPDF text is the fallback. Every page is marked with
``<!-- page N -->`` so chunks and answers can cite page numbers.

HTML goes through ``trafilatura`` (main-content extraction, tables kept), with a
BeautifulSoup + html2text fallback.
"""

from __future__ import annotations

import re
import warnings
from datetime import date

import yaml

warnings.filterwarnings("ignore", category=DeprecationWarning)

PAGE_MARK = "<!-- page {n} -->"


# --------------------------------------------------------------------------- PDF
def pdf_to_markdown(pdf_bytes: bytes, layout_max_pages: int = 400) -> tuple[str, int, str]:
    """Return (markdown, page_count, engine).

    Layout-aware conversion (headings, tables) is slow on very long PDFs, so documents with more
    than `layout_max_pages` pages use plain page text instead (0 = always use layout mode)."""
    import pymupdf
    with pymupdf.open(stream=pdf_bytes, filetype="pdf") as doc:
        n = doc.page_count
        try:
            if layout_max_pages and n > layout_max_pages:
                raise RuntimeError("too many pages for layout mode")
            import pymupdf4llm
            pages = pymupdf4llm.to_markdown(doc, page_chunks=True, show_progress=False,
                                            use_ocr=False, header=False, footer=False)
            parts = []
            for i, p in enumerate(pages, 1):
                num = (p.get("metadata") or {}).get("page_number") or i
                parts.append(PAGE_MARK.format(n=num) + "\n\n" + _tidy(p.get("text", "")))
            md, engine = "\n\n".join(parts), "pymupdf4llm"
        except Exception:
            parts = [PAGE_MARK.format(n=i + 1) + "\n\n" + _tidy(doc[i].get_text()) for i in range(n)]
            md, engine = "\n\n".join(parts), "pymupdf-text"
    return md, n, engine


def ocr_available() -> bool:
    import shutil
    return shutil.which("tesseract") is not None


def pdf_ocr_to_markdown(pdf_bytes: bytes, max_pages: int = 300, dpi: int = 200,
                        language: str = "eng") -> tuple[str, int, str]:
    """OCR a scanned PDF page by page with Tesseract (via PyMuPDF). Returns (markdown, page_count, engine)."""
    import pymupdf
    parts = []
    with pymupdf.open(stream=pdf_bytes, filetype="pdf") as doc:
        n = doc.page_count
        for i in range(min(n, max_pages)):
            page = doc[i]
            tp = page.get_textpage_ocr(language=language, dpi=dpi, full=True)
            parts.append(PAGE_MARK.format(n=i + 1) + "\n\n" + _tidy(page.get_text(textpage=tp)))
    return "\n\n".join(parts), n, "tesseract-ocr"


def pdf_has_text(md: str) -> bool:
    body = re.sub(r"<!-- page \d+ -->", "", md)
    return len(re.sub(r"\s+", "", body)) > 200


# -------------------------------------------------------------------------- HTML
def html_to_markdown(html_bytes: bytes, url: str = "") -> tuple[str, str]:
    """Return (markdown, engine)."""
    html = html_bytes.decode("utf-8", errors="replace")
    try:
        import trafilatura
        md = trafilatura.extract(html, url=url or None, output_format="markdown",
                                 include_tables=True, include_links=True, include_images=False,
                                 include_comments=False, favor_recall=True)
        if md and len(md) > 300:
            return _tidy(md), "trafilatura"
    except Exception:
        pass
    from bs4 import BeautifulSoup
    import html2text
    soup = BeautifulSoup(html, "lxml")
    for t in soup(["script", "style", "noscript", "nav", "footer", "header", "aside", "form", "iframe"]):
        t.decompose()
    main = soup.find("main") or soup.find("article") or soup.find(id="content") or soup.body or soup
    h = html2text.HTML2Text()
    h.body_width, h.ignore_images = 0, True
    return _tidy(h.handle(str(main))), "html2text"


def _tidy(md: str) -> str:
    md = md.replace("\r\n", "\n").replace(" ", " ")
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = re.sub(r"(\.\s?){6,}", " … ", md)          # table-of-contents dot leaders
    return md.strip()


def word_count(md: str) -> int:
    return len(re.findall(r"\w+", re.sub(r"<!--.*?-->", "", md)))


# ------------------------------------------------------------------ front-matter
def front_matter(meta: dict) -> str:
    clean = {k: v for k, v in meta.items() if v not in (None, "", [])}
    return "---\n" + yaml.safe_dump(clean, sort_keys=False, allow_unicode=True, width=1000) + "---\n"


def parse_front_matter(text: str) -> tuple[dict, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return yaml.safe_load(text[4:end]) or {}, text[end + 5:]
    return {}, text


def doc_meta(doc, group, retrieval: dict) -> dict:
    """Front-matter fields shared by full documents and stubs."""
    return {
        "document_id": doc.id,
        "title": doc.label,
        "group": group.id,
        "group_title": group.title,
        "also_in": doc.also_in,
        "source": doc.source,
        "regulator": doc.regulator,
        "jurisdiction": doc.jurisdiction,
        "doc_type": doc.doc_type,
        "tier": doc.tier,
        "status": doc.status,
        "effective_date": doc.effective_date,
        "licence": doc.licence,
        "source_url": doc.url,
        **retrieval,
        "tags": tags(doc, group),
    }


def tags(doc, group) -> list[str]:
    t = {group.id.lower()}
    for v in (doc.regulator, doc.jurisdiction, doc.doc_type):
        if v:
            t.add(v.lower())
    text = f"{doc.label} {doc.notes}".lower()
    for kw, tag in KEYWORD_TAGS.items():
        if re.search(rf"(?<![a-z0-9]){re.escape(kw)}(?![a-z0-9])", text):
            t.add(tag)
    return sorted(t)


KEYWORD_TAGS = {
    "iso 20022": "iso20022", "pacs": "iso20022", "camt": "iso20022", "pain": "iso20022",
    "iso 8583": "iso8583", "swift": "swift", "gpi": "swift-gpi", "cbpr+": "cbpr-plus",
    "sepa": "sepa", "instant": "instant-payments", "real-time": "instant-payments",
    "fast payment": "instant-payments", "upi": "upi", "fednow": "fednow", "pix": "pix",
    "paynow": "paynow", "fawran": "fawran", "aani": "aani", "rtgs": "rtgs",
    "ach": "ach", "direct debit": "direct-debit", "giro": "giro", "nach": "nach",
    "card": "cards", "emv": "emv", "pci": "pci-dss", "3-d secure": "3ds", "token": "tokenisation",
    "interchange": "interchange", "cross-border": "cross-border", "correspondent": "correspondent-banking",
    "remittance": "remittances", "fx": "fx", "cbdc": "cbdc", "stablecoin": "stablecoins",
    "open banking": "open-banking", "open finance": "open-finance", "api": "api",
    "psd2": "psd2", "psd3": "psd3", "aml": "aml-cft", "cft": "aml-cft", "sanction": "sanctions",
    "fraud": "fraud", "scam": "fraud", "fatf": "fatf", "travel rule": "travel-rule",
    "pfmi": "pfmi", "oversight": "oversight", "resilience": "operational-resilience",
    "cyber": "cyber", "cloud": "cloud", "outsourcing": "outsourcing", "liquidity": "liquidity",
    "settlement": "settlement", "clearing": "clearing", "trade finance": "trade-finance",
    "letter of credit": "trade-finance", "financial inclusion": "financial-inclusion",
    "statistics": "statistics", "consumer protection": "consumer-protection",
}


# ------------------------------------------------------------------------- bodies
def document_markdown(doc, group, body: str, retrieval: dict, original_rel: str | None) -> str:
    meta = doc_meta(doc, group, retrieval)
    lines = [front_matter(meta), f"# {doc.label}\n"]
    facts = [f"**Publisher:** {doc.source or '—'}"]
    if doc.jurisdiction:
        facts.append(f"**Jurisdiction:** {doc.jurisdiction}")
    if doc.doc_type:
        facts.append(f"**Type:** {doc.doc_type}")
    facts.append(f"**Tier:** {doc.tier}")
    facts.append(f"**Status:** {doc.status}")
    if doc.effective_date:
        facts.append(f"**Date:** {doc.effective_date}")
    lines.append("> " + " · ".join(facts) + "  ")
    src = f"> **Source:** <{doc.url}>"
    if retrieval.get("resolved_url") and retrieval["resolved_url"] != doc.url:
        src += f" (retrieved from <{retrieval['resolved_url']}>)"
    lines.append(src + "  ")
    extra = [f"**Retrieved:** {retrieval.get('retrieved', date.today().isoformat())}"]
    if retrieval.get("page_count"):
        extra.append(f"**Pages:** {retrieval['page_count']}")
    if original_rel:
        extra.append(f"**Original:** [{original_rel.split('/')[-1]}]({original_rel})")
    lines.append("> " + " · ".join(extra) + "  ")
    if doc.notes:
        lines.append(f"> {doc.notes}")
    lines.append("\n---\n")
    lines.append(body.strip())
    return "\n".join(lines) + "\n"


def stub_markdown(doc, group, retrieval: dict, manual_hint: str) -> str:
    meta = doc_meta(doc, group, retrieval)
    status = retrieval.get("retrieval_status", "")
    reason = {
        "RESTRICTED": "This source is licensed or paywalled, so only its catalogue entry is kept here.",
        "BLOCKED": "The publisher's site refused automated download (paywall or bot protection).",
        "NOT_FOUND": "The URL returned 404 — the document has moved or been withdrawn; the manifest needs a new URL.",
        "TITLE_MISMATCH": "The URL returned a different document than expected; the manifest URL needs correcting.",
        "EXPECTED_PDF_GOT_HTML": "The URL now opens a web page without a downloadable PDF.",
        "ROBOTS_DISALLOWED": "The site's robots.txt disallows automated download.",
    }.get(status, "The document could not be retrieved automatically.")
    body = [
        front_matter(meta), f"# {doc.label}\n",
        f"> **Not yet in the library** — status `{status}`.  ",
        f"> {reason}\n",
        f"- **Publisher:** {doc.source or '—'}",
        f"- **Source:** <{doc.url}>",
    ]
    if retrieval.get("retrieval_error"):
        body.append(f"- **Detail:** {retrieval['retrieval_error']}")
    if doc.notes:
        body.append(f"- **About:** {doc.notes}")
    body.append(f"\n**To add it manually:** download the file in a browser and commit it as "
                f"`{manual_hint}` (PDF or HTML). The next build converts it automatically.\n")
    return "\n".join(body)
