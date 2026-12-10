"""Configuration loading and path resolution."""

from __future__ import annotations

import copy
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent

DEFAULTS: dict = {
    "kb_root": "knowledge-base",
    "url_list_dir": "url-lists",
    "taxonomy_file": "taxonomy.yaml",
    "download": {
        "user_agent": "Mozilla/5.0 (compatible; KB-Payments-Builder/2.0; "
                      "+https://github.com/Arshadjiwani13/KB-Payments)",
        "timeout_seconds": 60,
        "retries": 3,
        "backoff_factor": 2,
        "workers": 6,
        "per_host_delay_seconds": 1.0,
        "respect_robots_txt": True,
        "max_file_mb": 80,
        "follow_pdf_from_landing_page": True,
    },
    "verification": {"min_title_overlap": 0.75},
    "storage": {"keep_original_pdfs": True, "max_original_mb": 40},
    "conversion": {"workers": 4, "layout_max_pages": 400,
                   "ocr": {"enabled": True, "max_pages": 300, "dpi": 200, "language": "eng"}},
    "chunking": {"target_tokens": 900, "max_tokens": 1400, "overlap_tokens": 120},
}


def _merge(base: dict, override: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (override or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = v
    return out


def resolve(path_value: str | Path) -> Path:
    """Resolve a config path: ~ expanded, relative paths anchored at the repo root."""
    p = Path(path_value).expanduser()
    return p if p.is_absolute() else (REPO_ROOT / p)


def load_config(path: str | Path | None = None) -> dict:
    cfg_path = resolve(path) if path else REPO_ROOT / "config.yaml"
    user = {}
    if cfg_path.exists():
        with open(cfg_path, encoding="utf-8") as fh:
            user = yaml.safe_load(fh) or {}
    elif path:
        raise FileNotFoundError(f"Config file not found: {cfg_path}")
    cfg = _merge(DEFAULTS, user)
    cfg["_paths"] = {
        "kb_root": resolve(cfg["kb_root"]),
        "url_list_dir": resolve(cfg["url_list_dir"]),
        "taxonomy_file": resolve(cfg["taxonomy_file"]),
    }
    return cfg
