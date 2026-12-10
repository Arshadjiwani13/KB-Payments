"""Persistent build state (committed as knowledge-base/_state/state.json).

Lets every run do a cheap conditional GET and skip documents that have not
changed, so the weekly GitHub Action only commits real changes.
"""

from __future__ import annotations

import json
import threading
from pathlib import Path


class State:
    def __init__(self, path: Path):
        self.path = path
        self._lock = threading.Lock()
        self.data: dict[str, dict] = {}
        if path.exists():
            try:
                self.data = json.loads(path.read_text(encoding="utf-8")).get("documents", {})
            except (json.JSONDecodeError, OSError):
                self.data = {}

    def get(self, doc_id: str) -> dict:
        return dict(self.data.get(doc_id, {}))

    def put(self, doc_id: str, entry: dict) -> None:
        with self._lock:
            self.data[doc_id] = entry

    def prune(self, keep_ids: set[str]) -> None:
        with self._lock:
            for k in list(self.data):
                if k not in keep_ids:
                    del self.data[k]

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"documents": dict(sorted(self.data.items()))}
        self.path.write_text(json.dumps(payload, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
