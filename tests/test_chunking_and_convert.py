from kb_builder.chunking import chunk_markdown
from kb_builder.convert import front_matter, parse_front_matter


def test_front_matter_round_trip_with_awkward_title():
    meta = {"document_id": "g01-001", "title": 'EPC "SDD Core": Rulebook — 2025 v1.2', "tags": ["sepa"]}
    fm, body = parse_front_matter(front_matter(meta) + "# Body\n")
    assert fm["title"] == meta["title"] and body.startswith("# Body")


def test_chunks_respect_size_pages_and_headings():
    para = ("Settlement finality applies to every instant payment. " * 40).strip()
    body = "\n\n".join([
        "<!-- page 1 -->", "# 1. Scope", para, para,
        "<!-- page 2 -->", "## 1.1 Participants", para, para, para,
        "<!-- page 3 -->", "# 2. Rules", "| a | b |\n|---|---|\n| 1 | 2 |", para,
    ])
    chunks = chunk_markdown(body, target=600, max_tokens=900, overlap=80)
    assert len(chunks) >= 3
    assert all(c["tokens"] <= 1000 for c in chunks)
    assert chunks[0]["page_start"] == 1 and chunks[-1]["page_end"] == 3
    assert any(c["heading_path"][:1] == ["2. Rules"] for c in chunks)
    assert any("| 1 | 2 |" in c["text"] for c in chunks)   # tables kept intact
