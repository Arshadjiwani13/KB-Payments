from pathlib import Path

import pytest

from kb_builder.config import REPO_ROOT
from kb_builder.manifest import load_all, load_manifest
from kb_builder.taxonomy import load_taxonomy

GROUPS = load_taxonomy(REPO_ROOT / "taxonomy.yaml")


def _write(tmp_path: Path, body: str) -> Path:
    p = tmp_path / "group02.yaml"
    p.write_text(body, encoding="utf-8")
    return p


def test_taxonomy_has_21_groups():
    assert [g for g in GROUPS] == [f"G{i:02d}" for i in range(1, 22)]


def test_valid_entry(tmp_path):
    p = _write(tmp_path, """
group: G02
group_title: Faster & Real-Time Payments
folder: G02-faster-rtp
documents:
  - id: g02-001
    label: EPC — SCT Inst rulebook
    source: European Payments Council
    tier: "1A"
    url: https://example.org/a.pdf
    type: pdf
    expected_title: SEPA Instant Credit Transfer
    status: in-force
    licence: public
    access: open
    effective_date: "2025-10"
""")
    m, errors, warnings = load_manifest(p, GROUPS)
    assert errors == [] and len(m.documents) == 1
    assert m.documents[0].tier == "1A"


def test_invalid_values_are_errors(tmp_path):
    p = _write(tmp_path, """
group: G02
documents:
  - {id: x-1, label: L, url: ftp://x, type: doc, tier: "9", status: live}
""")
    _, errors, _ = load_manifest(p, GROUPS)
    text = " ".join(errors)
    for needle in ("id must look like", "url must be http", "type 'doc'", "tier '9'", "status 'live'"):
        assert needle in text


def test_repository_manifests_have_no_errors():
    manifests, errors, _ = load_all(REPO_ROOT / "url-lists", GROUPS)
    assert manifests, "no manifests found in url-lists/"
    assert errors == [], "\n".join(errors)


def test_repository_manifests_have_no_duplicate_urls():
    """Each document is stored once; other groups reference it through also_in."""
    _, _, warnings = load_all(REPO_ROOT / "url-lists", GROUPS)
    dupes = [w for w in warnings if "same URL" in w]
    assert dupes == [], "\n".join(dupes)
