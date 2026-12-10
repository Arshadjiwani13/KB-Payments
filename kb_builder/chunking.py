"""Heading-aware chunking of converted Markdown into retrieval-ready JSONL records."""

from __future__ import annotations

import re

_PAGE = re.compile(r"^<!-- page (\d+) -->$")
_HEAD = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")


def est_tokens(text: str) -> int:
    return max(1, len(text) // 4)


def _blocks(body: str):
    """Yield (kind, text, page, heading_path) blocks. Tables and lists stay whole."""
    page = None
    path: list[tuple[int, str]] = []
    buf: list[str] = []

    def flush():
        if buf:
            text = "\n".join(buf).strip()
            buf.clear()
            if text:
                return ("text", text, page, [h for _, h in path])
        return None

    for line in body.splitlines():
        s = line.strip()
        m = _PAGE.match(s)
        if m:
            b = flush()
            if b:
                yield b
            page = int(m.group(1))
            continue
        h = _HEAD.match(s)
        if h:
            b = flush()
            if b:
                yield b
            level = len(h.group(1))
            title = re.sub(r"<[^>]+>|[*_`]+", "", h.group(2)).strip()
            path = [p for p in path if p[0] < level] + [(level, title)]
            yield ("heading", title, page, [x for _, x in path])
            continue
        if not s:
            # paragraph break, but keep tables / lists contiguous
            if buf and not buf[-1].lstrip().startswith(("|", "-", "*", "1.")):
                b = flush()
                if b:
                    yield b
            else:
                buf.append("")
            continue
        buf.append(line)
    b = flush()
    if b:
        yield b


def chunk_markdown(body: str, target: int = 900, max_tokens: int = 1400, overlap: int = 120) -> list[dict]:
    chunks: list[dict] = []
    cur: list[str] = []
    cur_tokens = 0
    cur_pages: list[int] = []
    cur_path: list[str] = []

    def emit():
        nonlocal cur, cur_tokens, cur_pages
        text = "\n\n".join(cur).strip()
        if text:
            pages = [p for p in cur_pages if p]
            chunks.append({
                "text": text,
                "heading_path": cur_path[:],
                "page_start": min(pages) if pages else None,
                "page_end": max(pages) if pages else None,
                "tokens": est_tokens(text),
            })
        # overlap: carry trailing paragraphs worth ~overlap tokens
        carry, t = [], 0
        for para in reversed(cur):
            if t + est_tokens(para) > overlap:
                break
            carry.insert(0, para)
            t += est_tokens(para)
        cur, cur_tokens = carry, t
        cur_pages = cur_pages[-1:] if carry else []

    for kind, text, page, path in _blocks(body):
        if kind == "heading":
            # a new heading at level ≤2 starts a new chunk once the current one is substantial
            if cur_tokens >= target * 0.5 and len(path) <= 2:
                emit()
                cur, cur_tokens = [], 0
            cur_path = path
            cur.append("#" * min(len(path), 6) + " " + text)
            cur_tokens += est_tokens(text)
            cur_pages.append(page)
            continue
        cur_path = path or cur_path
        pieces = [text]
        if est_tokens(text) > max_tokens:          # split an oversized block by lines
            pieces, acc = [], []
            for ln in text.splitlines():
                acc.append(ln)
                if est_tokens("\n".join(acc)) >= target:
                    pieces.append("\n".join(acc))
                    acc = []
            if acc:
                pieces.append("\n".join(acc))
        for piece in pieces:
            if cur_tokens + est_tokens(piece) > max_tokens and cur:
                emit()
            cur.append(piece)
            cur_tokens += est_tokens(piece)
            cur_pages.append(page)
            if cur_tokens >= target:
                emit()
    if cur and any(not c.startswith("#") for c in cur):
        text_tokens = cur_tokens
        if text_tokens > overlap or not chunks:
            emit()
    return chunks
