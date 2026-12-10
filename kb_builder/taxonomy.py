"""The payments taxonomy, loaded from taxonomy.yaml (single source of truth)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass(frozen=True)
class Group:
    id: str
    layer: int
    folder: str
    title: str
    schemes: str = ""
    subtopics: str = ""


def load_taxonomy(path: Path) -> dict[str, Group]:
    with open(path, encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    groups = {}
    for g in data["groups"]:
        groups[g["id"]] = Group(
            id=g["id"], layer=int(g["layer"]), folder=g["folder"], title=g["title"],
            schemes=g.get("schemes", ""), subtopics=g.get("subtopics", ""),
        )
    return groups


def layers(path: Path) -> dict[int, str]:
    with open(path, encoding="utf-8") as fh:
        return {int(k): v for k, v in yaml.safe_load(fh).get("layers", {}).items()}
