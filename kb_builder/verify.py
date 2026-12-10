"""Content verification: does the fetched document match what the manifest says?"""

from __future__ import annotations

import re
import unicodedata
from urllib.parse import urljoin, urlparse

STOPWORDS = {
    "the", "and", "for", "with", "from", "into", "onto", "that", "this", "these", "those",
    "are", "was", "were", "its", "our", "your", "their", "of", "on", "in", "to", "a", "an",
    "by", "or", "as", "at", "be", "is", "it", "via", "vs", "per", "pdf", "html", "page",
}


def normalise(text: str) -> str:
    text = unicodedata.normalize("NFKD", text or "")
    text = text.encode("ascii", "ignore").decode("ascii").lower()
    text = text.replace("-\n", "")              # de-hyphenate line breaks
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def tokens(text: str) -> list[str]:
    return [t for t in normalise(text).split() if (len(t) >= 3 or t.isdigit()) and t not in STOPWORDS]


def title_overlap(expected: str, haystack: str) -> float:
    """Share of the expected title's significant words found in the haystack."""
    want = tokens(expected)
    if not want:
        return 1.0
    have = set(normalise(haystack).split())
    return sum(1 for t in want if t in have) / len(want)


def phrase_present(expected: str, haystack: str) -> bool:
    e = normalise(expected)
    return bool(e) and e in normalise(haystack)


def matches(expected: str, haystack: str, min_overlap: float) -> tuple[bool, float]:
    if phrase_present(expected, haystack):
        return True, 1.0
    score = title_overlap(expected, haystack)
    return score >= min_overlap, score


def rank_pdf_links(html: str, base_url: str, hints: list[str], exclude: set[str] | None = None) -> list[str]:
    """Rank the likely 'download the PDF' links on a landing page (best first).

    Candidates must be on the same registrable host family as the page. They are
    ranked by word overlap of link text + href with the hints (expected title, label).
    """
    try:
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(html, "lxml")
        anchors = [(a.get("href", ""), a.get_text(" ", strip=True)) for a in soup.find_all("a")]
    except Exception:
        anchors = [(m.group(1), "") for m in re.finditer(r'href="([^"]+)"', html, re.I)]

    base_host = urlparse(base_url).netloc.split(":")[0]
    base_root = ".".join(base_host.split(".")[-2:])
    hint_tokens = set()
    for h in hints:
        hint_tokens.update(tokens(h))

    scored = []
    seen = set(exclude or ())
    for href, text in anchors:
        if not href or ".pdf" not in href.lower():
            continue
        url = urljoin(base_url, href)
        if url in seen:
            continue
        seen.add(url)
        host = urlparse(url).netloc.split(":")[0]
        if not host.endswith(base_root):
            continue
        cand = set(tokens(text + " " + urlparse(url).path.replace("-", " ").replace("_", " ")))
        score = len(cand & hint_tokens) / (len(hint_tokens) or 1)
        if "annex" in url.lower() or "summary" in text.lower():
            score -= 0.2
        scored.append((score, url))
    scored.sort(key=lambda t: -t[0])
    return [u for _, u in scored]


def html_title_sample(html: str, limit: int = 20000) -> str:
    """Title, headings and leading body text of an HTML page, for verification."""
    try:
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(html, "lxml")
        parts = []
        if soup.title:
            parts.append(soup.title.get_text(" ", strip=True))
        for sel in ("meta[property='og:title']", "meta[name='title']"):
            tag = soup.select_one(sel)
            if tag and tag.get("content"):
                parts.append(tag["content"])
        for h in soup.find_all(["h1", "h2"])[:10]:
            parts.append(h.get_text(" ", strip=True))
        for t in soup(["script", "style", "noscript"]):
            t.decompose()
        parts.append(soup.get_text(" ", strip=True)[:limit])
        return "\n".join(parts)
    except Exception:
        return re.sub(r"<[^>]+>", " ", html)[:limit]


def pdf_title_sample(pdf_bytes: bytes, pages: int = 3) -> tuple[str, int]:
    """PDF metadata title + text of the first pages; returns (sample, page_count)."""
    import pymupdf
    with pymupdf.open(stream=pdf_bytes, filetype="pdf") as doc:
        parts = [doc.metadata.get("title") or "", doc.metadata.get("subject") or ""]
        texts = [doc[i].get_text() for i in range(min(pages, doc.page_count))]
        if sum(len(t.strip()) for t in texts) < 100 and doc.page_count:
            # Scanned PDF: OCR the first page so the title can still be checked.
            import shutil
            if shutil.which("tesseract"):
                try:
                    tp = doc[0].get_textpage_ocr(language="eng", dpi=200, full=True)
                    texts.append(doc[0].get_text(textpage=tp))
                except Exception:  # noqa: BLE001 — OCR is best effort here
                    pass
        return "\n".join(parts + texts), doc.page_count
