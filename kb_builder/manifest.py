"""Loading and validating the curated source manifests (url-lists/groupNN.yaml)."""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .taxonomy import Group

TIERS = {"0", "1A", "1B", "1C", "2"}
TYPES = {"pdf", "html"}
STATUSES = {"in-force", "superseded", "consultation", "reference"}
LICENCES = {"public", "restricted"}
ACCESS = {"open", "blocked"}
DOC_TYPES = {
    "regulation", "rulebook", "guideline", "standard", "specification", "framework",
    "report", "statistics", "overview", "glossary",
}
_DATE_RE = re.compile(r"^(\d{4})(-\d{2}(-\d{2})?)?$")
_ID_RE = re.compile(r"^g\d{2}-[A-Za-z0-9][A-Za-z0-9._-]*$")


@dataclass
class Document:
    id: str
    label: str
    source: str
    tier: str
    url: str
    type: str
    group: str
    expected_title: str = ""
    alt_urls: list = field(default_factory=list)
    regulator: str = ""
    jurisdiction: str = ""
    doc_type: str = ""
    effective_date: str = ""
    status: str = "reference"
    licence: str = "public"
    access: str = "open"
    also_in: list = field(default_factory=list)
    notes: str = ""

    def meta(self) -> dict:
        return {k: getattr(self, k) for k in self.__dataclass_fields__}


@dataclass
class Manifest:
    group: Group
    path: Path
    documents: list[Document]
    last_reviewed: str = ""


class ManifestError(Exception):
    pass


def manifest_path(url_list_dir: Path, group_id: str) -> Path:
    return url_list_dir / f"group{int(group_id[1:]):02d}.yaml"


def _s(v) -> str:
    return "" if v is None else str(v).strip()


def load_manifest(path: Path, groups: dict[str, Group]) -> tuple[Manifest, list[str], list[str]]:
    """Return (manifest, errors, warnings). Errors make the manifest unusable."""
    errors: list[str] = []
    warnings: list[str] = []
    try:
        with open(path, encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
    except yaml.YAMLError as e:
        raise ManifestError(f"{path.name}: invalid YAML: {e}") from e

    gid = _s(data.get("group")).upper()
    if gid not in groups:
        raise ManifestError(f"{path.name}: unknown group '{gid}' (not in taxonomy.yaml)")
    group = groups[gid]
    if _s(data.get("folder")) and data["folder"] != group.folder:
        warnings.append(f"{path.name}: folder '{data['folder']}' differs from taxonomy "
                        f"'{group.folder}' — taxonomy wins")

    docs: list[Document] = []
    for i, raw in enumerate(data.get("documents") or [], 1):
        where = f"{path.name} #{i} ({raw.get('id', '?')})"
        missing = [k for k in ("id", "label", "url", "type") if not _s(raw.get(k))]
        if missing:
            errors.append(f"{where}: missing required field(s): {', '.join(missing)}")
            continue
        d = Document(
            id=_s(raw["id"]), label=_s(raw["label"]), source=_s(raw.get("source")),
            tier=_s(raw.get("tier")).upper(), url=_s(raw["url"]), type=_s(raw["type"]).lower(),
            group=gid, expected_title=_s(raw.get("expected_title")),
            alt_urls=[_s(u) for u in (raw.get("alt_urls") or []) if _s(u)],
            regulator=_s(raw.get("regulator")), jurisdiction=_s(raw.get("jurisdiction")).upper(),
            doc_type=_s(raw.get("doc_type")).lower(), effective_date=_s(raw.get("effective_date")),
            status=_s(raw.get("status")).lower() or "reference",
            licence=_s(raw.get("licence")).lower() or "public",
            access=_s(raw.get("access")).lower() or "open",
            also_in=[_s(x).upper() for x in (raw.get("also_in") or []) if _s(x)],
            notes=_s(raw.get("notes")),
        )
        if not _ID_RE.match(d.id) or not d.id.startswith(f"g{gid[1:]}-"):
            errors.append(f"{where}: id must look like g{gid[1:]}-NNN")
        if not d.url.startswith(("http://", "https://")):
            errors.append(f"{where}: url must be http(s)")
        if d.type not in TYPES:
            errors.append(f"{where}: type '{d.type}' not in {sorted(TYPES)}")
        if d.tier not in TIERS:
            errors.append(f"{where}: tier '{d.tier}' not in {sorted(TIERS)}")
        if d.status not in STATUSES:
            errors.append(f"{where}: status '{d.status}' not in {sorted(STATUSES)}")
        if d.licence not in LICENCES:
            errors.append(f"{where}: licence '{d.licence}' not in {sorted(LICENCES)}")
        if d.access not in ACCESS:
            errors.append(f"{where}: access '{d.access}' not in {sorted(ACCESS)}")
        if d.doc_type and d.doc_type not in DOC_TYPES:
            warnings.append(f"{where}: doc_type '{d.doc_type}' not in {sorted(DOC_TYPES)}")
        if d.effective_date and not _DATE_RE.match(d.effective_date):
            warnings.append(f"{where}: effective_date '{d.effective_date}' should be YYYY[-MM[-DD]]")
        for g in d.also_in:
            if g not in groups:
                errors.append(f"{where}: also_in '{g}' is not a taxonomy group")
        if not d.expected_title and d.licence == "public":
            warnings.append(f"{where}: no expected_title — content cannot be verified")
        if not d.source:
            warnings.append(f"{where}: no source")
        docs.append(d)

    return Manifest(group, path, docs, _s(data.get("last_reviewed"))), errors, warnings


def load_all(url_list_dir: Path, groups: dict[str, Group],
             only: list[str] | None = None) -> tuple[list[Manifest], list[str], list[str]]:
    """Load every manifest (or `only` those groups) and run cross-manifest checks."""
    manifests, errors, warnings = [], [], []
    for gid in groups:
        p = manifest_path(url_list_dir, gid)
        if not p.exists():
            if only is None or gid in only:
                warnings.append(f"{gid}: no manifest at {p.relative_to(url_list_dir.parent)}")
            continue
        try:
            m, e, w = load_manifest(p, groups)
        except ManifestError as ex:
            errors.append(str(ex))
            continue
        manifests.append(m)
        errors += e
        warnings += w

    ids, urls = defaultdict(list), defaultdict(list)
    for m in manifests:
        for d in m.documents:
            ids[d.id].append(m.path.name)
            urls[d.url].append(d.id)
    for i, where in ids.items():
        if len(where) > 1:
            errors.append(f"duplicate id '{i}' in {', '.join(where)}")
    for u, who in urls.items():
        if len(who) > 1:
            warnings.append(f"same URL listed {len(who)}x ({', '.join(who)}): {u} "
                            f"— keep one entry and use also_in")

    if only:
        manifests = [m for m in manifests if m.group.id in only]
    return manifests, errors, warnings
