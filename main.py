#!/usr/bin/env python3
"""
Payments Knowledge Base Builder — PRD v1.0
==========================================
Entry point: main.py

Downloads payment-system reference documents and converts them into a
structured Markdown knowledge base following the canonical 16-group taxonomy.

Usage:
    python main.py --group G01
    python main.py --group G01 --convert-only
    python main.py --group G01 --download-only
    python main.py --group ALL
    python main.py --group G01 --incremental
    python main.py --group G01 --group-yaml url-lists/group01.yaml

Config:
    Edit config.yaml in the script directory to set kb_root, download settings, etc.

Requirements:
    pip install -r requirements.txt
"""

import argparse
import io
import logging
import os
import re
import sys
import time
import urllib.robotparser
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
import yaml
from tqdm import tqdm

# Auto-discovery module (optional — only needed for --auto-discover)
try:
    from discover import run_discovery
    HAS_DISCOVER = True
except ImportError:
    HAS_DISCOVER = False

# ---------------------------------------------------------------------------
# Optional library imports with graceful degradation
# ---------------------------------------------------------------------------

try:
    from pdfminer.high_level import extract_pages, extract_text
    from pdfminer.layout import (
        LTTextBox, LTTextLine, LTChar, LTFigure, LTAnon,
        LTLayoutContainer, LTPage
    )
    HAS_PDFMINER = True
except ImportError:
    HAS_PDFMINER = False

try:
    import fitz  # PyMuPDF
    HAS_PYMUPDF = True
except ImportError:
    HAS_PYMUPDF = False

try:
    import camelot
    HAS_CAMELOT = True
except ImportError:
    HAS_CAMELOT = False

try:
    from bs4 import BeautifulSoup
    import html2text as html2text_lib
    HAS_BS4 = True
except ImportError:
    HAS_BS4 = False

try:
    from tabulate import tabulate as _tabulate
    HAS_TABULATE = True
except ImportError:
    HAS_TABULATE = False


SCRIPT_DIR = Path(__file__).parent

# ---------------------------------------------------------------------------
# Canonical 16-group taxonomy — v5 (6 layers)
# Layer 1 — Payment rails & instruments  (G01–G06)
# Layer 2 — Standards, digital & open banking (G07–G09)
# Layer 3 — Governance, risk & economics (G10–G12)
# Layer 4 — Technology & operations (G13–G14)
# Layer 5 — User experience & channels (G15)
# Layer 6 — Data, analytics & reporting (G16)
# ---------------------------------------------------------------------------

GROUPS = [
    {"id": "G01", "layer": 1, "folder": "G01-retail-low-value",
     "title": "Retail Low-Value Payments",
     "schemes": "ACH, BACS, SEPA SCT/SDD, NACHA, BECS, NACH, GIRO, mandate lifecycle, PAIN.003"},
    {"id": "G02", "layer": 1, "folder": "G02-faster-rtp",
     "title": "Faster & Real-Time Payments",
     "schemes": "UPI, FedNow, Pix, FPS, SEPA Instant, PayNow, FAWRAN, R2P, pain.013/014"},
    {"id": "G03", "layer": 1, "folder": "G03-wholesale-lvps",
     "title": "Wholesale & Large-Value Payment Systems (LVPS)",
     "schemes": "RTGS, Fedwire, CHAPS, TARGET2/T2, CHIPS, MEPS+, SARIE, intraday liquidity, LSM"},
    {"id": "G04", "layer": 1, "folder": "G04-card-payments",
     "title": "Card Payments",
     "schemes": "Visa, Mastercard, Amex, RuPay, EMV, PCI DSS, 3DS, ISO 8583, network tokenization"},
    {"id": "G05", "layer": 1, "folder": "G05-cross-border",
     "title": "Cross-Border Payments",
     "schemes": "SWIFT gpi, CLS, Nexus, mBridge, G20 roadmap, CBPR+, PvP, correspondent banking"},
    {"id": "G06", "layer": 1, "folder": "G06-trade-finance",
     "title": "Trade Finance Payments",
     "schemes": "LC, UCP 600, URDG 758, MT700/760/767/798, SCF, collections, bank guarantees"},
    {"id": "G07", "layer": 2, "folder": "G07-messaging-standards",
     "title": "Payment Messaging Standards",
     "schemes": "ISO 20022 pain/pacs/camt, SWIFT MT Cat 1-9, ISO 8583, CBPR+, HVPS+, CGI-MP, UETR"},
    {"id": "G08", "layer": 2, "folder": "G08-digital-emerging",
     "title": "Digital & Emerging Payments",
     "schemes": "CBDC, stablecoins, mobile wallets, BNPL, QR, A2A, embedded finance, mBridge"},
    {"id": "G09", "layer": 2, "folder": "G09-open-banking-apis",
     "title": "Open Banking & APIs",
     "schemes": "PSD2/PSD3, UK Open Banking, OBIE, VRP, Berlin Group, Account Aggregator, CDR"},
    {"id": "G10", "layer": 3, "folder": "G10-risk-fraud-compliance",
     "title": "Payment Risk, Fraud, Screening & Compliance",
     "schemes": "FATF R16, OFAC, Wolfsberg, PCI DSS, AML/CFT, sanctions screening, APP fraud"},
    {"id": "G11", "layer": 3, "folder": "G11-fmi-governance",
     "title": "FMI Governance & Regulation",
     "schemes": "PFMI 24 principles, BIS CPMI, IOSCO, central bank oversight, systemic importance"},
    {"id": "G12", "layer": 3, "folder": "G12-payment-economics",
     "title": "Payment Economics & Business Models",
     "schemes": "interchange, acquiring P&L, scheme fees, network effects, billing framework"},
    {"id": "G13", "layer": 4, "folder": "G13-technology-stack",
     "title": "Payment Technology Stack",
     "schemes": "payment hubs, HSM, tokenization, cloud, microservices, STP, routing, translation engine"},
    {"id": "G14", "layer": 4, "folder": "G14-payment-operations",
     "title": "Payment Operations",
     "schemes": "STP, SWIFT gpi, UETR, recalls/returns, investigations, nostro recon, cutoffs"},
    {"id": "G15", "layer": 5, "folder": "G15-ux-channels",
     "title": "Payment User Experience & Channels",
     "schemes": "internet banking, corporate portals, ERP H2H, POS, PSP gateway, cutoffs"},
    {"id": "G16", "layer": 6, "folder": "G16-data-analytics",
     "title": "Payments Data Platform, Analytics & Reporting",
     "schemes": "PDP, MI reports, regulatory data, data warehouse, reconciliation, inquiry API, BI dashboards"},
]

GROUP_BY_ID = {g["id"]: g for g in GROUPS}

# ---------------------------------------------------------------------------
# Default configuration
# ---------------------------------------------------------------------------

DEFAULT_CONFIG = {
    "kb_root": str(Path.home() / "Documents" / "payments-kb"),
    "url_list_dir": str(SCRIPT_DIR / "url-lists"),
    "download": {
        "retry_count": 3,
        "retry_backoff_seconds": [5, 15, 45],
        "timeout_seconds": 30,
        "rate_limit_wait_seconds": 60,
        "user_agent": "PaymentsKB-Builder/1.0 (research; contact: payments-kb@example.com)",
        "respect_robots_txt": True,
    },
    "conversion": {
        "chunk_size_pages": 80,
        "pdf_engine": "pdfminer",
        "html_engine": "beautifulsoup",
        "preserve_tables": True,
        "describe_visuals": True,
        "strip_repeated_headers": True,
    },
    "run_mode": {
        "download_only": False,
        "convert_only": False,
        "incremental": False,
        "groups": ["G01"],
    },
    "logging": {
        "log_dir": "_logs",
        "log_level": "INFO",
        "print_summary": True,
    },
}

# ---------------------------------------------------------------------------
# Metadata extraction patterns
# ---------------------------------------------------------------------------

_VERSION_PATTERNS = [
    r"[Vv]ersion\s+([\d]+\.[\d]+(?:\.[\d]+)?)",
    r"\bv([\d]+\.[\d]+(?:\.[\d]+)?)\b",
    r"[Vv]ersion\s+([\d]+)",
    r"(?:Rulebook|Guide|Rules|Report|Edition)\s+([\d]+\.[\d]+)",
    r"(?:Edition|Issue|Release)\s+([\d]+)",
]

_DATE_PATTERNS = [
    r"(\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+20\d\d)",
    r"((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+20\d\d)",
    r"((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+20\d\d)",
    r"(20\d\d[-/]\d{2}[-/]\d{2})",
    r"\b(20\d\d)\b",
]

_DIAGRAM_SIGNALS = [
    r"(?i)\bflow(?:chart|diagram|chart)?\b",
    r"(?i)\bsequence\s+diagram\b",
    r"(?i)\bprocess\s+flow\b",
    r"(?i)\bpayment\s+(?:flow|lifecycle|process)\b",
    r"(?i)\b(?:step|phase)\s+\d+\b",
    r"(?i)\bfigure\s+\d+\b",
    r"(?i)\bdiagram\b",
    r"(?i)\barchitecture\s+(?:diagram|overview)\b",
]

_ARCH_SIGNALS = [
    r"(?i)\bsystem\s+(?:architecture|components?|overview)\b",
    r"(?i)\binfrastructure\b",
    r"(?i)\bcomponent[sd]?\b",
    r"(?i)\bmodule[sd]?\b",
    r"(?i)\bnetwork\s+(?:diagram|topology|overview)\b",
    r"(?i)\bparticipant[sd]?\b",
    r"(?i)\bsettlement\s+(?:agent|model|system)\b",
    r"(?i)\bclearing\s+(?:house|agent|system)\b",
]

_KNOWN_ACTORS = [
    "Originator", "Beneficiary", "ODFI", "RDFI", "ACH Operator",
    "Clearing House", "Central Bank", "Settlement Agent",
    "Originating Bank", "Receiving Bank", "Correspondent Bank",
    "Payment Service Provider", "PSP", "Debtor", "Creditor",
    "Debtor Bank", "Creditor Bank", "Instructing Agent", "Instructed Agent",
    "CSM", "Clearing and Settlement Mechanism",
    "EBA Clearing", "STEP2", "EQUENS", "TIPS", "RT1",
    "Federal Reserve", "FedACH", "EPN",
    "Payments Canada", "ACSS",
    "NPCI", "RBI", "NACH",
    "MAS", "SCHA", "ABS",
    "SAMA", "SARIE",
    "AusPayNet", "RBA", "RITS", "BECS",
    "EPC", "SEPA",
]

# ---------------------------------------------------------------------------
# Config helpers
# ---------------------------------------------------------------------------

def load_config(config_path: Path = None) -> dict:
    """Load config.yaml, merging with defaults."""
    cfg = _deep_merge({}, DEFAULT_CONFIG)
    if config_path is None:
        config_path = SCRIPT_DIR / "config.yaml"
    if config_path.exists():
        with open(config_path, encoding="utf-8") as fh:
            user_cfg = yaml.safe_load(fh) or {}
        cfg = _deep_merge(cfg, user_cfg)
    return cfg


def _deep_merge(base: dict, override: dict) -> dict:
    """Recursively merge override into base, returning new dict."""
    result = dict(base)
    for k, v in override.items():
        if k in result and isinstance(result[k], dict) and isinstance(v, dict):
            result[k] = _deep_merge(result[k], v)
        else:
            result[k] = v
    return result


def save_default_config(target_path: Path) -> None:
    """Write the default config.yaml to target_path if it doesn't exist."""
    if target_path.exists():
        return
    with open(target_path, "w", encoding="utf-8") as fh:
        yaml.dump(DEFAULT_CONFIG, fh, default_flow_style=False, allow_unicode=True, sort_keys=False)
    print(f"  Created default config.yaml at {target_path}")

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------

_run_log_path: Path = None
_run_log_lines: list = []


def setup_run_log(kb_root: Path, cfg: dict) -> Path:
    """Create a timestamped run log file and return its path."""
    global _run_log_path
    log_dir = kb_root / cfg["logging"]["log_dir"]
    log_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    _run_log_path = log_dir / f"run-{ts}.log"
    _run_log_path.write_text(
        f"# Payments KB Builder — Run Log\n"
        f"# Started: {datetime.now().isoformat()}\n"
        f"# ============================================================\n\n",
        encoding="utf-8"
    )
    return _run_log_path


def log_entry(line: str) -> None:
    """Append a line to the run log."""
    _run_log_lines.append(line)
    if _run_log_path:
        with open(_run_log_path, "a", encoding="utf-8") as fh:
            fh.write(line + "\n")


def flush_log() -> None:
    """Write a footer to the run log."""
    log_entry(f"\n# Finished: {datetime.now().isoformat()}")

# ---------------------------------------------------------------------------
# Folder scaffold (PRD Section 3.3)
# ---------------------------------------------------------------------------

def scaffold_folders(kb_root: Path) -> None:
    """Create the full /payments-kb/ folder tree for all 16 groups."""
    print(f"\n[scaffold] Creating 16-group folder structure under {kb_root}")
    kb_root.mkdir(parents=True, exist_ok=True)
    for group in GROUPS:
        group_dir = kb_root / group["folder"]
        (group_dir / "raw").mkdir(parents=True, exist_ok=True)
        (group_dir / "md").mkdir(parents=True, exist_ok=True)
    (kb_root / "_logs").mkdir(parents=True, exist_ok=True)
    (kb_root / "_index").mkdir(parents=True, exist_ok=True)
    print("  Done — 16 group directories + _logs/ + _index/ created.")

# ---------------------------------------------------------------------------
# URL manifest loading (PRD Section 4.1)
# ---------------------------------------------------------------------------

def load_yaml_manifest(yaml_path: Path) -> dict:
    """Load and validate a group YAML URL manifest."""
    if not yaml_path.exists():
        print(f"[ERROR] Manifest not found: {yaml_path}", file=sys.stderr)
        sys.exit(1)
    with open(yaml_path, encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    _validate_manifest(data, yaml_path)
    return data


def _validate_manifest(data: dict, path: Path) -> None:
    required = ["group", "group_title", "folder", "documents"]
    for field in required:
        if field not in data:
            print(f"[ERROR] Manifest {path} missing required field: {field}", file=sys.stderr)
            sys.exit(1)
    for i, doc in enumerate(data.get("documents", [])):
        for f in ["id", "label", "url", "type"]:
            if f not in doc:
                print(f"[ERROR] Document #{i} in {path} missing field: {f}", file=sys.stderr)
                sys.exit(1)

# ---------------------------------------------------------------------------
# Robots.txt cache
# ---------------------------------------------------------------------------

_robots_cache: dict = {}


def _is_allowed_by_robots(url: str, user_agent: str) -> bool:
    """Check robots.txt for the given URL. Returns True if allowed."""
    parsed = urlparse(url)
    base = f"{parsed.scheme}://{parsed.netloc}"
    if base not in _robots_cache:
        rp = urllib.robotparser.RobotFileParser()
        rp.set_url(f"{base}/robots.txt")
        try:
            rp.read()
        except Exception:
            rp = None
        _robots_cache[base] = rp
    rp = _robots_cache[base]
    if rp is None:
        return True
    return rp.can_fetch(user_agent, url)

# ---------------------------------------------------------------------------
# Download engine (PRD Section 4.2)
# ---------------------------------------------------------------------------

def _make_session(cfg: dict) -> requests.Session:
    session = requests.Session()
    session.headers.update({"User-Agent": cfg["download"]["user_agent"]})
    session.max_redirects = 5
    return session


def download_document(doc: dict, raw_dir: Path, cfg: dict, incremental: bool = False) -> dict:
    """
    Download a single document to raw_dir.

    Returns a result dict with keys: id, label, url, status, file_path,
    file_size, error, resolved_url, content_type.
    """
    doc_id = doc["id"]
    label = doc.get("label", doc_id)
    url = doc["url"]
    doc_type = doc.get("type", "html").lower()

    slug = _make_slug(doc.get("label", doc_id))
    dl_cfg = cfg["download"]
    timeout = dl_cfg["timeout_seconds"]
    ua = dl_cfg["user_agent"]

    result = {
        "id": doc_id,
        "label": label,
        "url": url,
        "resolved_url": url,
        "status": None,
        "file_path": None,
        "file_size": 0,
        "content_type": "",
        "error": None,
        "http_status": None,
    }

    # robots.txt check
    if dl_cfg.get("respect_robots_txt", True):
        if not _is_allowed_by_robots(url, ua):
            result["status"] = "SKIPPED_ROBOTS"
            result["error"] = "Blocked by robots.txt"
            log_entry(f"ROBOTS_BLOCKED | {doc_id} | {url}")
            return result

    # Determine target filename
    if doc_type in ("pdf",):
        raw_filename = f"{doc_id}-{slug}.pdf"
    else:
        raw_filename = f"{doc_id}-{slug}.html"

    target_path = raw_dir / raw_filename

    # Incremental: skip if already downloaded
    if incremental and target_path.exists() and target_path.stat().st_size > 0:
        result["status"] = "SKIPPED_EXISTS"
        result["file_path"] = target_path
        result["file_size"] = target_path.stat().st_size
        log_entry(f"SKIPPED_EXISTS | {doc_id} | {url} | {target_path}")
        return result

    session = _make_session(cfg)
    backoff = dl_cfg.get("retry_backoff_seconds", [5, 15, 45])
    max_retries = dl_cfg.get("retry_count", 3)

    last_error = None
    last_status = None

    for attempt in range(max_retries + 1):
        try:
            resp = session.get(url, timeout=timeout, allow_redirects=True)
            result["resolved_url"] = resp.url
            result["http_status"] = resp.status_code
            last_status = resp.status_code

            # Auth/paywall — do not retry
            if resp.status_code in (401, 403):
                result["status"] = "SKIPPED_AUTH"
                result["error"] = f"HTTP {resp.status_code} — auth/paywall required"
                log_entry(f"SKIPPED_AUTH | {doc_id} | {url} | HTTP {resp.status_code}")
                return result

            # Rate limit — wait and retry
            if resp.status_code == 429:
                wait = dl_cfg.get("rate_limit_wait_seconds", 60)
                print(f"    [429] Rate limited. Waiting {wait}s…")
                time.sleep(wait)
                continue

            resp.raise_for_status()

            content_type = resp.headers.get("Content-Type", "")
            result["content_type"] = content_type

            # Determine actual file type from response
            is_pdf = "application/pdf" in content_type or resp.content[:4] == b"%PDF"
            is_html = "text/html" in content_type

            if is_pdf:
                raw_filename = f"{doc_id}-{slug}.pdf"
                target_path = raw_dir / raw_filename
                target_path.write_bytes(resp.content)
                result["file_path"] = target_path
                result["file_size"] = len(resp.content)
                # Verify magic bytes
                if not resp.content[:4] == b"%PDF":
                    result["status"] = "FAILED_VERIFY"
                    result["error"] = "File does not start with %PDF magic bytes"
                    log_entry(f"FAILED_VERIFY | {doc_id} | {url} | Not a valid PDF")
                    return result
                result["status"] = "OK"

            elif is_html or doc_type in ("html", "redirect-page"):
                raw_filename = f"{doc_id}-{slug}.html"
                target_path = raw_dir / raw_filename
                # Save full raw HTML
                raw_html_path = raw_dir / f"{doc_id}-{slug}-raw.html"
                raw_html_path.write_bytes(resp.content)
                # Extract and save cleaned HTML
                if HAS_BS4:
                    cleaned_html = _clean_html(resp.content)
                    target_path.write_text(cleaned_html, encoding="utf-8")
                    # Verify <body> exists
                    if "<body" not in cleaned_html.lower() and "<html" not in cleaned_html.lower():
                        result["status"] = "FAILED_VERIFY"
                        result["error"] = "HTML response has no <body> tag"
                        log_entry(f"FAILED_VERIFY | {doc_id} | {url} | No body tag")
                        return result
                else:
                    target_path.write_bytes(resp.content)
                result["file_path"] = target_path
                result["file_size"] = target_path.stat().st_size
                result["status"] = "OK"

            else:
                # Unknown type — save as-is
                raw_filename = f"{doc_id}-{slug}.bin"
                target_path = raw_dir / raw_filename
                target_path.write_bytes(resp.content)
                result["file_path"] = target_path
                result["file_size"] = len(resp.content)
                result["status"] = "OK_UNKNOWN_TYPE"

            if result["file_size"] == 0:
                result["status"] = "FAILED_VERIFY"
                result["error"] = "Downloaded file is empty (0 bytes)"
                log_entry(f"FAILED_EMPTY | {doc_id} | {url}")
                return result

            log_entry(
                f"OK | {doc_id} | {url} | resolved={result['resolved_url']} | "
                f"size={result['file_size']} | path={target_path}"
            )
            return result

        except requests.exceptions.Timeout:
            last_error = "Connection timeout"
            log_entry(f"TIMEOUT | {doc_id} | {url} | attempt {attempt + 1}")
        except requests.exceptions.ConnectionError as e:
            last_error = f"Connection error: {e}"
            log_entry(f"CONN_ERROR | {doc_id} | {url} | attempt {attempt + 1} | {e}")
        except requests.exceptions.HTTPError as e:
            last_error = f"HTTP error: {e}"
            log_entry(f"HTTP_ERROR | {doc_id} | {url} | attempt {attempt + 1} | {e}")
        except Exception as e:
            last_error = f"Unexpected error: {e}"
            log_entry(f"ERROR | {doc_id} | {url} | attempt {attempt + 1} | {e}")

        if attempt < max_retries:
            wait = backoff[min(attempt, len(backoff) - 1)]
            time.sleep(wait)

    result["status"] = "DOWNLOAD_FAILED"
    result["error"] = last_error or "All retries exhausted"
    log_entry(f"FAILED | {doc_id} | {url} | {result['error']}")
    return result


def _clean_html(raw_bytes: bytes) -> str:
    """Strip nav, footer, ads from HTML and return cleaned string."""
    if not HAS_BS4:
        return raw_bytes.decode("utf-8", errors="replace")
    soup = BeautifulSoup(raw_bytes, "lxml")
    # Remove boilerplate elements
    for tag in soup.find_all(["nav", "footer", "header", "script", "style",
                               "aside", "advertisement", "noscript", "iframe"]):
        tag.decompose()
    for tag in soup.find_all(attrs={"class": re.compile(
            r"nav|footer|header|sidebar|menu|cookie|banner|ad-|advert|social",
            re.IGNORECASE)}):
        tag.decompose()
    return str(soup)

# ---------------------------------------------------------------------------
# Stub .md creation (PRD Section 4.2.2)
# ---------------------------------------------------------------------------

def create_stub_md(doc: dict, md_dir: Path, result: dict,
                   group_meta: dict, download_date: str) -> Path:
    """Create a stub .md file for a failed download."""
    slug = _make_slug(doc.get("label", doc["id"]))
    stub_filename = f"{doc['id']}-{slug}-converted.md"
    stub_path = md_dir / stub_filename

    tags = _auto_tags(doc, group_meta)
    fm = _build_frontmatter(
        document_id=doc["id"],
        title=doc.get("label", doc["id"]),
        source=doc.get("source", ""),
        source_url=doc.get("url", ""),
        version="N/A",
        effective_date="N/A",
        download_date=download_date,
        group=f"{group_meta['id']} — {group_meta['title']}",
        tier=doc.get("tier", ""),
        page_count=0,
        chunk=None,
        total_chunks=None,
        status=result["status"],
        tags=tags,
    )

    body = (
        f"\n> **STUB DOCUMENT** — Status: `{result['status']}`\n\n"
        f"**Error:** {result.get('error', 'Unknown error')}\n\n"
        f"**URL:** {doc.get('url', 'N/A')}\n\n"
        f"**Notes:** {doc.get('notes', '')}\n\n"
        f"This document could not be downloaded automatically. "
        f"Please retrieve it manually from the source URL above and convert it.\n"
    )

    stub_path.write_text(fm + body, encoding="utf-8")
    return stub_path

# ---------------------------------------------------------------------------
# Metadata helpers
# ---------------------------------------------------------------------------

def extract_version(text: str) -> str:
    """Try to extract a version string from document text."""
    for pattern in _VERSION_PATTERNS:
        m = re.search(pattern, text[:8000])
        if m:
            return m.group(1)
    return "Not specified"


def extract_date(text: str) -> str:
    """Try to extract a publication/effective date from document text."""
    for pattern in _DATE_PATTERNS:
        m = re.search(pattern, text[:8000])
        if m:
            return m.group(1)
    return "Not specified"


def _make_slug(label: str) -> str:
    """Convert a label to a URL-safe slug."""
    slug = label.lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"[\s_]+", "-", slug)
    slug = re.sub(r"-+", "-", slug)
    slug = slug.strip("-")
    return slug[:80]


def _auto_tags(doc: dict, group_meta: dict) -> list:
    """Generate tags from doc metadata and label."""
    tags = set()
    label = doc.get("label", "")
    source = doc.get("source", "")
    group_id = group_meta.get("id", "")
    schemes = group_meta.get("schemes", "")

    # From group
    tags.add(group_id.lower())

    # From source
    for kw in re.split(r"[\s/,]+", source):
        if len(kw) >= 2:
            tags.add(kw.lower())

    # Known keywords from label
    kw_map = {
        "SEPA": "SEPA", "SCT": "SCT", "SDD": "SDD", "EPC": "EPC",
        "NACHA": "NACHA", "ACH": "ACH", "BACS": "BACS", "BECS": "BECS",
        "NACH": "NACH", "GIRO": "GIRO", "IBG": "IBG",
        "BIS": "BIS", "CPMI": "CPMI",
        "World Bank": "world-bank", "Federal Reserve": "fed",
        "Bundesbank": "bundesbank", "NPCI": "NPCI", "SAMA": "SAMA",
        "AusPayNet": "auspaynet", "ISO 20022": "iso20022",
        "Rulebook": "rulebook", "Regulation": "regulation",
        "Clearing": "clearing", "Settlement": "settlement",
    }
    for term, tag in kw_map.items():
        if term.lower() in label.lower():
            tags.add(tag)

    return sorted(tags)

# ---------------------------------------------------------------------------
# YAML front-matter builder (PRD Section 5.2.1)
# ---------------------------------------------------------------------------

def _build_frontmatter(
    document_id: str, title: str, source: str, source_url: str,
    version: str, effective_date: str, download_date: str,
    group: str, tier: str, page_count: int,
    chunk, total_chunks, status: str, tags: list,
) -> str:
    lines = ["---"]
    lines.append(f"document_id: {document_id}")
    lines.append(f'title: "{title}"')
    lines.append(f'source: "{source}"')
    lines.append(f'source_url: "{source_url}"')
    lines.append(f'version: "{version}"')
    lines.append(f'effective_date: "{effective_date}"')
    lines.append(f'download_date: "{download_date}"')
    lines.append(f'group: "{group}"')
    lines.append(f'tier: "{tier}"')
    lines.append(f"page_count: {page_count}")
    if chunk is not None:
        lines.append(f"chunk: {chunk}")
        lines.append(f"total_chunks: {total_chunks}")
    lines.append(f"status: \"{status}\"")
    tag_str = "[" + ", ".join(str(t) for t in tags) + "]"
    lines.append(f"tags: {tag_str}")
    lines.append("---\n")
    return "\n".join(lines)

# ---------------------------------------------------------------------------
# PDF conversion engine (PRD Sections 5.1, 5.2, 5.3)
# ---------------------------------------------------------------------------

def get_pdf_page_count(pdf_bytes: bytes) -> int:
    """Return the page count of a PDF, trying PyMuPDF first then pdfminer."""
    if HAS_PYMUPDF:
        try:
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")
            count = len(doc)
            doc.close()
            return count
        except Exception:
            pass
    if HAS_PDFMINER:
        try:
            pages = list(extract_pages(io.BytesIO(pdf_bytes)))
            return len(pages)
        except Exception:
            pass
    return 0


def extract_pdf_text_pdfminer(pdf_bytes: bytes, start_page: int = 0, end_page: int = None) -> str:
    """Extract text from PDF using pdfminer.six with page range support."""
    if not HAS_PDFMINER:
        return ""
    try:
        return extract_text(
            io.BytesIO(pdf_bytes),
            page_numbers=list(range(start_page, end_page)) if end_page else None,
        )
    except Exception as e:
        return f"[pdfminer extraction error: {e}]"


def extract_pdf_text_pymupdf(pdf_bytes: bytes, start_page: int = 0, end_page: int = None) -> str:
    """Extract text from PDF using PyMuPDF with page range support."""
    if not HAS_PYMUPDF:
        return ""
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        total = len(doc)
        end = min(end_page, total) if end_page else total
        text_parts = []
        for i in range(start_page, end):
            page = doc.load_page(i)
            text_parts.append(page.get_text("text"))
        doc.close()
        return "\n".join(text_parts)
    except Exception as e:
        return f"[PyMuPDF extraction error: {e}]"


def has_text_layer_pymupdf(pdf_bytes: bytes) -> bool:
    """Check if a PDF has any extractable text layer."""
    if not HAS_PYMUPDF:
        return True  # assume it does
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        for page in doc:
            if page.get_text("text").strip():
                doc.close()
                return True
        doc.close()
        return False
    except Exception:
        return True


def extract_pdf_tables_camelot(pdf_path: Path) -> list:
    """
    Extract tables from a PDF file using camelot.
    Returns list of lists of rows.
    """
    if not HAS_CAMELOT:
        return []
    tables_data = []
    try:
        tbls = camelot.read_pdf(str(pdf_path), pages="all", flavor="lattice")
        for tbl in tbls:
            rows = tbl.df.values.tolist()
            if rows:
                tables_data.append(rows)
    except Exception:
        pass
    if not tables_data:
        try:
            tbls = camelot.read_pdf(str(pdf_path), pages="all", flavor="stream")
            for tbl in tbls:
                rows = tbl.df.values.tolist()
                if rows:
                    tables_data.append(rows)
        except Exception:
            pass
    return tables_data


def _rows_to_md_table(rows: list) -> str:
    """Convert a list of rows to a GFM markdown table."""
    if not rows:
        return ""
    if len(rows) == 1:
        headers = rows[0]
        data = []
    else:
        headers = rows[0]
        data = rows[1:]

    # Sanitise cells
    def clean(cell):
        return str(cell).replace("|", "/").replace("\n", " ").strip()

    header_cells = [clean(h) for h in headers]
    sep = ["---"] * len(header_cells)

    lines = []
    lines.append("| " + " | ".join(header_cells) + " |")
    lines.append("| " + " | ".join(sep) + " |")
    for row in data:
        # Pad row if needed
        while len(row) < len(headers):
            row.append("")
        cells = [clean(c) for c in row[:len(headers)]]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def _strip_repeated_lines(text: str) -> str:
    """Remove lines that appear ≥3 times (page headers/footers)."""
    from collections import Counter
    lines = text.split("\n")
    stripped_lines = [l.strip() for l in lines]
    counts = Counter(sl for sl in stripped_lines if len(sl) > 5)
    repeated = {line for line, count in counts.items() if count >= 3}
    result = []
    for original, stripped in zip(lines, stripped_lines):
        if stripped in repeated:
            continue
        result.append(original)
    return "\n".join(result)


def _apply_heading_md(text: str) -> str:
    """
    Heuristically map heading patterns to Markdown headings.
    Handles numbered sections like '1. Title', '1.1 Title', etc.
    """
    lines = text.split("\n")
    result = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            result.append(line)
            continue

        # Section number patterns → headings
        m = re.match(r"^(\d+)\.\s+([A-Z][^\n]{3,60})$", stripped)
        if m:
            result.append(f"# {stripped}")
            continue
        m = re.match(r"^(\d+\.\d+)\s+([A-Z][^\n]{3,60})$", stripped)
        if m:
            result.append(f"## {stripped}")
            continue
        m = re.match(r"^(\d+\.\d+\.\d+)\s+([A-Z][^\n]{3,60})$", stripped)
        if m:
            result.append(f"### {stripped}")
            continue
        m = re.match(r"^(\d+\.\d+\.\d+\.\d+)\s+([A-Z][^\n]{3,60})$", stripped)
        if m:
            result.append(f"#### {stripped}")
            continue

        result.append(line)
    return "\n".join(result)


def _extract_footnotes(text: str) -> tuple:
    """
    Identify footnote patterns and convert to blockquote format.
    Returns (cleaned_text, footnotes_section).
    """
    fn_pattern = re.compile(r"^\s*\d+\s+[A-Z].{20,}", re.MULTILINE)
    footnote_blocks = fn_pattern.findall(text)
    if not footnote_blocks:
        return text, ""
    fn_md = "\n".join(f"> footnote: {fn.strip()}" for fn in footnote_blocks[:20])
    return text, fn_md


def convert_pdf_to_md_sections(
    pdf_bytes: bytes,
    pdf_path: Path,
    doc: dict,
    group_meta: dict,
    cfg: dict,
    chunk: int = None,
    total_chunks: int = None,
    start_page: int = 0,
    end_page: int = None,
) -> str:
    """
    Convert a PDF (or page range) to a .md file content string.
    Returns the full .md content including YAML front-matter.
    """
    download_date = datetime.now().strftime("%Y-%m-%d")
    conv_cfg = cfg["conversion"]
    pdf_engine = conv_cfg.get("pdf_engine", "pdfminer")

    # Check for text layer
    if HAS_PYMUPDF and not has_text_layer_pymupdf(pdf_bytes):
        stub_fm = _build_frontmatter(
            document_id=doc["id"],
            title=doc.get("label", doc["id"]),
            source=doc.get("source", ""),
            source_url=doc.get("url", ""),
            version="N/A",
            effective_date="N/A",
            download_date=download_date,
            group=f"{group_meta['id']} — {group_meta['title']}",
            tier=doc.get("tier", ""),
            page_count=0,
            chunk=chunk,
            total_chunks=total_chunks,
            status="CONVERSION_FAILED_OCR_REQUIRED",
            tags=_auto_tags(doc, group_meta),
        )
        return stub_fm + "\n> **CONVERSION FAILED** — This PDF appears to be image-only (no text layer). OCR is required but is out of scope. Please manually extract text from the source PDF.\n"

    # Extract text
    if pdf_engine == "pdfminer" and HAS_PDFMINER:
        raw_text = extract_pdf_text_pdfminer(pdf_bytes, start_page, end_page)
        if not raw_text.strip() and HAS_PYMUPDF:
            raw_text = extract_pdf_text_pymupdf(pdf_bytes, start_page, end_page)
    elif HAS_PYMUPDF:
        raw_text = extract_pdf_text_pymupdf(pdf_bytes, start_page, end_page)
        if not raw_text.strip() and HAS_PDFMINER:
            raw_text = extract_pdf_text_pdfminer(pdf_bytes, start_page, end_page)
    else:
        raw_text = "[PDF extraction failed — no PDF library available. Install pdfminer.six or PyMuPDF.]"

    # Strip repeated headers/footers
    if conv_cfg.get("strip_repeated_headers", True):
        raw_text = _strip_repeated_lines(raw_text)

    # Apply heading detection
    raw_text = _apply_heading_md(raw_text)

    # Extract metadata from first 8K chars
    text_head = raw_text[:8000]
    version = extract_version(text_head)
    effective_date = extract_date(text_head)
    page_count = get_pdf_page_count(pdf_bytes)

    tags = _auto_tags(doc, group_meta)

    # Build front-matter
    fm = _build_frontmatter(
        document_id=doc["id"],
        title=doc.get("label", doc["id"]),
        source=doc.get("source", ""),
        source_url=doc.get("url", ""),
        version=version,
        effective_date=effective_date,
        download_date=download_date,
        group=f"{group_meta['id']} — {group_meta['title']}",
        tier=doc.get("tier", ""),
        page_count=page_count,
        chunk=chunk,
        total_chunks=total_chunks,
        status="CONVERTED_OK",
        tags=tags,
    )

    # Chunk cross-reference banner (PRD Section 5.3)
    banner = ""
    if chunk is not None and chunk > 1 and total_chunks:
        slug = _make_slug(doc.get("label", doc["id"]))
        prev_name = f"{doc['id']}-{slug}-part{chunk - 1}.md"
        next_name = f"{doc['id']}-{slug}-part{chunk + 1}.md" if chunk < total_chunks else None
        continues_in = f" | Continues in: `{next_name}`" if next_name else ""
        banner = (
            f"> **Chunk {chunk} of {total_chunks}** "
            f"| Pages {start_page + 1}–{end_page} "
            f"| Continues from: `{prev_name}`"
            f"{continues_in}\n\n"
        )

    # Document body
    body_lines = [f"# {doc.get('label', doc['id'])}\n"]

    if chunk is None or chunk == 1:
        # Title section only in first chunk
        body_lines.append(
            f"**Source:** {doc.get('source', 'N/A')}  \n"
            f"**URL:** {doc.get('url', 'N/A')}  \n"
            f"**Version:** {version}  \n"
            f"**Effective Date:** {effective_date}  \n"
            f"**Downloaded:** {download_date}  \n"
        )
        if doc.get("notes"):
            body_lines.append(f"**Notes:** {doc['notes']}  \n")
        body_lines.append("\n---\n")

    body_lines.append("## Document Content\n")
    body_lines.append(raw_text.strip())

    # Tables section (from camelot if available)
    if conv_cfg.get("preserve_tables", True) and pdf_path and HAS_CAMELOT:
        tables_md = _extract_tables_md(pdf_path)
        if tables_md:
            body_lines.append("\n\n## Extracted Tables\n")
            body_lines.append(tables_md)

    # Diagrams section (PRD Rule 4)
    if conv_cfg.get("describe_visuals", True):
        diagram_paras = _detect_diagram_sections(raw_text)
        body_lines.append("\n\n## Diagrams and Flowcharts\n")
        body_lines.append(_build_diagram_section(diagram_paras, doc.get("label", doc["id"])))

    # Architecture section (PRD Rule 5)
    arch_items = _detect_arch_components(raw_text)
    if arch_items or conv_cfg.get("describe_visuals", True):
        body_lines.append("\n\n## System Architecture Components\n")
        body_lines.append(_build_arch_section(arch_items))

    # Footnotes
    _, fn_section = _extract_footnotes(raw_text)
    if fn_section:
        body_lines.append("\n\n## Footnotes\n")
        body_lines.append(fn_section)

    return fm + banner + "\n".join(body_lines)


def _extract_tables_md(pdf_path: Path) -> str:
    """Extract tables from PDF and return as GFM markdown."""
    tables = extract_pdf_tables_camelot(pdf_path)
    if not tables:
        return ""
    parts = []
    for i, rows in enumerate(tables, start=1):
        md = _rows_to_md_table(rows)
        if md:
            parts.append(f"### Table {i}\n\n{md}")
    return "\n\n".join(parts)

# ---------------------------------------------------------------------------
# HTML conversion engine
# ---------------------------------------------------------------------------

def convert_html_to_md_sections(
    html_path: Path,
    doc: dict,
    group_meta: dict,
    cfg: dict,
) -> str:
    """Convert a downloaded HTML file to a .md file content string."""
    download_date = datetime.now().strftime("%Y-%m-%d")

    if not HAS_BS4:
        return (
            f"---\ndocument_id: {doc['id']}\ntitle: \"{doc.get('label', doc['id'])}\"\n"
            f"status: \"CONVERSION_FAILED\"\n---\n\n"
            f"[CONVERSION FAILED] beautifulsoup4 is not installed.\n"
        )

    raw_bytes = html_path.read_bytes()
    soup = BeautifulSoup(raw_bytes, "lxml")

    # Extract text via html2text
    h = html2text_lib.HTML2Text()
    h.ignore_links = False
    h.ignore_images = True
    h.body_width = 0
    h.protect_links = False
    h.wrap_links = False

    # Try to get main content element
    main = (
        soup.find("main") or
        soup.find("article") or
        soup.find(id="content") or
        soup.find(id="main-content") or
        soup.find(class_=re.compile(r"content|main|body", re.I)) or
        soup.find("body") or
        soup
    )
    md_text = h.handle(str(main))

    # Strip repeated lines
    if cfg["conversion"].get("strip_repeated_headers", True):
        md_text = _strip_repeated_lines(md_text)

    version = extract_version(md_text[:8000])
    effective_date = extract_date(md_text[:8000])
    tags = _auto_tags(doc, group_meta)

    fm = _build_frontmatter(
        document_id=doc["id"],
        title=doc.get("label", doc["id"]),
        source=doc.get("source", ""),
        source_url=doc.get("url", ""),
        version=version,
        effective_date=effective_date,
        download_date=download_date,
        group=f"{group_meta['id']} — {group_meta['title']}",
        tier=doc.get("tier", ""),
        page_count=0,
        chunk=None,
        total_chunks=None,
        status="CONVERTED_OK",
        tags=tags,
    )

    # Build body
    body_lines = [f"# {doc.get('label', doc['id'])}\n"]
    body_lines.append(
        f"**Source:** {doc.get('source', 'N/A')}  \n"
        f"**URL:** {doc.get('url', 'N/A')}  \n"
        f"**Version:** {version}  \n"
        f"**Effective Date:** {effective_date}  \n"
        f"**Downloaded:** {download_date}  \n"
    )
    if doc.get("notes"):
        body_lines.append(f"**Notes:** {doc['notes']}  \n")
    body_lines.append("\n---\n")
    body_lines.append("## Document Content\n")
    body_lines.append(md_text.strip())

    # Tables from HTML
    html_tables = soup.find_all("table")
    if html_tables and cfg["conversion"].get("preserve_tables", True):
        body_lines.append("\n\n## Extracted Tables\n")
        for i, table in enumerate(html_tables, start=1):
            rows = _parse_html_table(table)
            if rows:
                body_lines.append(f"### Table {i}\n\n{_rows_to_md_table(rows)}")

    # Diagrams section
    if cfg["conversion"].get("describe_visuals", True):
        diagram_paras = _detect_diagram_sections(md_text)
        body_lines.append("\n\n## Diagrams and Flowcharts\n")
        body_lines.append(_build_diagram_section(diagram_paras, doc.get("label", doc["id"])))

    # Architecture section
    arch_items = _detect_arch_components(md_text)
    body_lines.append("\n\n## System Architecture Components\n")
    body_lines.append(_build_arch_section(arch_items))

    return fm + "\n".join(body_lines)


def _parse_html_table(table) -> list:
    """Parse an HTML table element into a list of rows (list of strings)."""
    rows = []
    for tr in table.find_all("tr"):
        cells = tr.find_all(["th", "td"])
        row = []
        for cell in cells:
            rowspan = int(cell.get("rowspan", 1))
            colspan = int(cell.get("colspan", 1))
            text = cell.get_text(separator=" ", strip=True)
            suffix = " (merged)" if (rowspan > 1 or colspan > 1) else ""
            row.append(text + suffix)
        if row:
            rows.append(row)
    return rows

# ---------------------------------------------------------------------------
# Diagram and architecture extraction
# ---------------------------------------------------------------------------

def _detect_diagram_sections(text: str) -> list:
    """Return paragraphs that appear to describe diagrams or flowcharts."""
    found = []
    paragraphs = [p.strip() for p in re.split(r"\n{2,}", text) if p.strip()]
    for para in paragraphs:
        for sig in _DIAGRAM_SIGNALS:
            if re.search(sig, para):
                found.append(para)
                break
    return found[:20]


def _detect_arch_components(text: str) -> list:
    """Extract sentences that describe system components or architecture."""
    found = []
    sentences = re.split(r"(?<=[.!?])\s+", text)
    for sent in sentences:
        for sig in _ARCH_SIGNALS:
            if re.search(sig, sent):
                if len(sent.strip()) > 20:
                    found.append(sent.strip())
                break
    for actor in _KNOWN_ACTORS:
        pattern = (
            rf"\b{re.escape(actor)}\b[^.]*"
            r"(?:is|are|acts?|processes?|handles?|receives?|sends?|routes?|settles?|clears?)"
            r"[^.]*\."
        )
        for m in re.finditer(pattern, text, re.IGNORECASE):
            snippet = m.group(0).strip()
            if snippet not in found and len(snippet) > 20:
                found.append(snippet)
    return found[:30]


def _build_diagram_section(diagram_paras: list, doc_label: str = "") -> str:
    """Render diagram paragraphs as numbered step sequences (PRD Rule 4)."""
    if not diagram_paras:
        return (
            f"*No explicit diagram or flowchart text was detected in this document. "
            f"If the source PDF contains embedded vector diagrams, refer to the raw PDF "
            f"and describe each flow manually following the format below:*\n\n"
            f"**Format for manual diagram capture:**\n\n"
            f"## Diagram: {doc_label} Flow\n\n"
            f"**Actors/Systems involved:** [list actors]\n\n"
            f"**Flow:**\n"
            f"1. **[Actor/System]** — [action taken]\n"
            f"2. **[Actor/System]** → **[Next Actor/System]** — [message or data passed]\n"
            f"   - Decision point: if [condition] → go to step N\n"
            f"3. [Continue for each step...]\n"
        )

    lines = []
    step = 1
    for para in diagram_paras:
        actors_found = [
            a for a in _KNOWN_ACTORS
            if re.search(rf"\b{re.escape(a)}\b", para, re.IGNORECASE)
        ]
        actor_label = " / ".join(actors_found[:3]) if actors_found else "System"

        sub_steps = re.split(r";\s*|\n+", para)
        sub_steps = [s.strip() for s in sub_steps if len(s.strip()) > 15]

        if len(sub_steps) > 1:
            for sub in sub_steps:
                lines.append(f"{step}. **{actor_label}** — {sub}")
                step += 1
        else:
            lines.append(f"{step}. **{actor_label}** — {para}")
            step += 1

    return "\n".join(lines)


def _build_arch_section(arch_sentences: list) -> str:
    """Render architecture component descriptions (PRD Rule 5)."""
    if not arch_sentences:
        return (
            "*No explicit system architecture text was automatically detected. "
            "If the source PDF contains architecture diagrams, populate manually:*\n\n"
            "**Components:**\n"
            "- [Component Name]: [Role description]\n\n"
            "**Connections:**\n"
            "- [Component A] → [Component B]: [Protocol/message type]\n"
        )

    lines = ["**Components:**\n"]
    seen = set()
    for sent in arch_sentences:
        key = sent[:60]
        if key in seen:
            continue
        seen.add(key)
        actor_match = None
        for actor in _KNOWN_ACTORS:
            if re.search(rf"\b{re.escape(actor)}\b", sent, re.IGNORECASE):
                actor_match = actor
                break
        component = actor_match or "System Component"
        desc = sent.replace("|", "/").strip()
        lines.append(f"- **{component}**: {desc}")

    return "\n".join(lines)

# ---------------------------------------------------------------------------
# 80-page chunking (PRD Section 5.3)
# ---------------------------------------------------------------------------

def chunk_and_convert_pdf(
    pdf_bytes: bytes,
    pdf_path: Path,
    doc: dict,
    group_meta: dict,
    md_dir: Path,
    cfg: dict,
) -> list:
    """
    If PDF > chunk_size_pages, split into chunks and produce multiple .md files.
    Returns list of output .md paths.
    """
    chunk_size = cfg["conversion"].get("chunk_size_pages", 80)
    page_count = get_pdf_page_count(pdf_bytes)
    slug = _make_slug(doc.get("label", doc["id"]))

    if page_count == 0 or page_count <= chunk_size:
        # Single file
        md_path = md_dir / f"{doc['id']}-{slug}-converted.md"
        md_content = convert_pdf_to_md_sections(
            pdf_bytes, pdf_path, doc, group_meta, cfg
        )
        md_path.write_text(md_content, encoding="utf-8")
        return [md_path]

    # Multiple chunks
    total_chunks = (page_count + chunk_size - 1) // chunk_size
    out_paths = []
    for chunk_num in range(1, total_chunks + 1):
        start = (chunk_num - 1) * chunk_size
        end = min(start + chunk_size, page_count)
        md_filename = f"{doc['id']}-{slug}-part{chunk_num}.md"
        md_path = md_dir / md_filename
        md_content = convert_pdf_to_md_sections(
            pdf_bytes, pdf_path, doc, group_meta, cfg,
            chunk=chunk_num,
            total_chunks=total_chunks,
            start_page=start,
            end_page=end,
        )
        md_path.write_text(md_content, encoding="utf-8")
        out_paths.append(md_path)
    return out_paths

# ---------------------------------------------------------------------------
# Index generation (PRD Section 6)
# ---------------------------------------------------------------------------

def write_group_index(
    group_meta: dict,
    md_dir: Path,
    doc_results: list,
) -> Path:
    """
    Write/overwrite group-index.md in md_dir.
    doc_results: list of {id, label, source, tier, md_files, status}
    """
    lines = [
        f"# {group_meta['id']} — {group_meta['title']}",
        f"\n**Schemes / Content:** {group_meta.get('schemes', '')}",
        f"\n| ID | Title | Source | Tier | .md File | Status |",
        "|----|-------|--------|------|----------|--------|",
    ]
    for r in doc_results:
        md_files_str = "<br>".join(str(p.name) for p in r.get("md_files", []))
        if not md_files_str:
            md_files_str = "—"
        lines.append(
            f"| {r['id']} | {r['label']} | {r.get('source', '')} | "
            f"{r.get('tier', '')} | {md_files_str} | {r['status']} |"
        )
    content = "\n".join(lines) + "\n"
    idx_path = md_dir / "group-index.md"
    idx_path.write_text(content, encoding="utf-8")
    return idx_path


def write_master_index(kb_root: Path, all_group_results: list) -> Path:
    """
    Write/overwrite _index/master-index.md.
    all_group_results: list of {group_meta, doc_results}
    """
    now = datetime.now().strftime("%Y-%m-%d %H:%M IST")
    total_docs = sum(len(g["doc_results"]) for g in all_group_results)
    total_ok = sum(
        sum(1 for d in g["doc_results"] if d["status"] in ("OK", "CONVERTED_OK", "SKIPPED_EXISTS"))
        for g in all_group_results
    )
    total_pending = total_docs - total_ok
    populated = sum(1 for g in all_group_results if g["doc_results"])

    lines = [
        "# Payments Knowledge Base — Master Index",
        f"\nLast updated: {now}",
        "\n## Index Statistics",
        "\n| Metric | Value |",
        "|--------|-------|",
        f"| Total Groups | 16 |",
        f"| Groups Populated | {populated} |",
        f"| Total Documents | {total_docs} |",
        f"| Successfully Converted | {total_ok} |",
        f"| Pending / Failed | {total_pending} |",
        "",
    ]

    for g in all_group_results:
        gm = g["group_meta"]
        lines.append(f"\n## {gm['id']} — {gm['title']}")
        lines.append(f"\n| ID | Title | Source | Tier | .md File | Status |")
        lines.append("|----|-------|--------|------|----------|--------|")
        for r in g["doc_results"]:
            md_files_str = "<br>".join(p.name for p in r.get("md_files", []))
            if not md_files_str:
                md_files_str = "—"
            lines.append(
                f"| {r['id']} | {r['label']} | {r.get('source', '')} | "
                f"{r.get('tier', '')} | {md_files_str} | {r['status']} |"
            )

    content = "\n".join(lines) + "\n"
    idx_path = kb_root / "_index" / "master-index.md"
    idx_path.parent.mkdir(parents=True, exist_ok=True)
    idx_path.write_text(content, encoding="utf-8")
    return idx_path

# ---------------------------------------------------------------------------
# Summary reports (PRD Sections 4.3, 5.4)
# ---------------------------------------------------------------------------

def print_download_summary(group_id: str, results: list, raw_dir: Path) -> None:
    total = len(results)
    ok = sum(1 for r in results if r["status"] == "OK")
    skipped_auth = sum(1 for r in results if r["status"] == "SKIPPED_AUTH")
    skipped_exists = sum(1 for r in results if r["status"] == "SKIPPED_EXISTS")
    failed = sum(1 for r in results if r["status"] in ("DOWNLOAD_FAILED", "FAILED_VERIFY", "FAILED_EMPTY"))
    other = total - ok - skipped_auth - skipped_exists - failed

    print(f"\n{'=' * 60}")
    print(f"  GROUP {group_id} DOWNLOAD SUMMARY")
    print(f"{'=' * 60}")
    print(f"  Total URLs in list      : {total}")
    print(f"  Successfully downloaded : {ok}")
    print(f"  Skipped (incremental)   : {skipped_exists}")
    print(f"  Skipped (auth/paywall)  : {skipped_auth}")
    print(f"  Failed after retries    : {failed}")
    if other:
        print(f"  Other status            : {other}")
    print(f"  Output directory        : {raw_dir}")
    if _run_log_path:
        print(f"  Log file                : {_run_log_path}")
    print(f"{'=' * 60}\n")

    # Log it too
    log_entry(f"\n# DOWNLOAD SUMMARY — {group_id}")
    log_entry(f"Total: {total} | OK: {ok} | SKIPPED_EXISTS: {skipped_exists} | "
              f"SKIPPED_AUTH: {skipped_auth} | FAILED: {failed}")


def print_conversion_summary(group_id: str, results: list, md_dir: Path) -> None:
    total_files = sum(len(r.get("md_files", [])) for r in results)
    converted_ok = sum(1 for r in results if r.get("convert_status") == "OK")
    chunked = sum(1 for r in results if r.get("chunked", False))
    failed = sum(1 for r in results if r.get("convert_status") == "FAILED")
    stubs = sum(1 for r in results if r.get("convert_status") == "STUB")

    print(f"\n{'=' * 60}")
    print(f"  GROUP {group_id} CONVERSION SUMMARY")
    print(f"{'=' * 60}")
    print(f"  Total files processed     : {len(results)}")
    print(f"  Successfully converted    : {converted_ok}")
    print(f"  Chunked (>80 pages)       : {chunked}  (produced {total_files} .md files total)")
    print(f"  Failed conversions        : {failed}")
    print(f"  Stub .md files created    : {stubs}  (for download failures)")
    print(f"  Output directory          : {md_dir}")
    print(f"{'=' * 60}\n")

    log_entry(f"\n# CONVERSION SUMMARY — {group_id}")
    log_entry(f"Files: {len(results)} | Converted: {converted_ok} | Chunked: {chunked} | "
              f"Failed: {failed} | Stubs: {stubs}")

# ---------------------------------------------------------------------------
# Main orchestration
# ---------------------------------------------------------------------------

def process_group(
    group_id: str,
    manifest_path: Path,
    kb_root: Path,
    cfg: dict,
    download_only: bool = False,
    convert_only: bool = False,
    incremental: bool = False,
) -> dict:
    """
    Process one group: download + convert (or one phase only).
    Returns {group_meta, doc_results}.
    """
    manifest = load_yaml_manifest(manifest_path)
    group_folder = manifest.get("folder", f"G{int(group_id.lstrip('G')):02d}-unknown")
    group_meta = GROUP_BY_ID.get(group_id) or {
        "id": group_id,
        "folder": group_folder,
        "title": manifest.get("group_title", group_id),
        "schemes": "",
    }

    raw_dir = kb_root / group_meta["folder"] / "raw"
    md_dir = kb_root / group_meta["folder"] / "md"
    raw_dir.mkdir(parents=True, exist_ok=True)
    md_dir.mkdir(parents=True, exist_ok=True)

    docs = manifest.get("documents", [])
    download_date = datetime.now().strftime("%Y-%m-%d")
    doc_results = []

    # --- PHASE 1: DOWNLOAD ---
    if not convert_only:
        print(f"\n[download] Downloading {len(docs)} documents for {group_id}…")
        dl_results = {}
        for doc in tqdm(docs, desc=f"  Downloading {group_id}", unit="doc"):
            result = download_document(doc, raw_dir, cfg, incremental)
            dl_results[doc["id"]] = result
            _status_char = {"OK": "✓", "SKIPPED_EXISTS": "↩", "SKIPPED_AUTH": "⚠",
                            "DOWNLOAD_FAILED": "✗", "SKIPPED_ROBOTS": "⛔"}.get(result["status"], "?")
            tqdm.write(f"    {_status_char} {doc['id']} [{result['status']}] — {doc.get('label', '')[:60]}")
        print_download_summary(group_id, list(dl_results.values()), raw_dir)
    else:
        # Build stub dl_results from what's in raw_dir
        dl_results = {}
        for doc in docs:
            slug = _make_slug(doc.get("label", doc["id"]))
            for ext in [".pdf", ".html"]:
                candidate = raw_dir / f"{doc['id']}-{slug}{ext}"
                if candidate.exists():
                    dl_results[doc["id"]] = {
                        "id": doc["id"], "label": doc.get("label", doc["id"]),
                        "status": "SKIPPED_EXISTS",
                        "file_path": candidate, "file_size": candidate.stat().st_size,
                        "error": None, "content_type": "",
                    }
                    break
            if doc["id"] not in dl_results:
                dl_results[doc["id"]] = {
                    "id": doc["id"], "label": doc.get("label", doc["id"]),
                    "status": "FILE_NOT_FOUND", "file_path": None,
                    "file_size": 0, "error": "Not found in raw/", "content_type": "",
                }

    if download_only:
        # Build minimal doc_results for index
        for doc in docs:
            dl = dl_results.get(doc["id"], {})
            doc_results.append({
                "id": doc["id"],
                "label": doc.get("label", doc["id"]),
                "source": doc.get("source", ""),
                "tier": doc.get("tier", ""),
                "status": dl.get("status", "UNKNOWN"),
                "md_files": [],
                "convert_status": "SKIPPED",
            })
        return {"group_meta": group_meta, "doc_results": doc_results}

    # --- PHASE 2: CONVERSION ---
    print(f"\n[convert] Converting documents for {group_id}…")
    for doc in tqdm(docs, desc=f"  Converting {group_id}", unit="doc"):
        dl = dl_results.get(doc["id"], {})
        dl_status = dl.get("status", "UNKNOWN")
        file_path = dl.get("file_path")

        dr = {
            "id": doc["id"],
            "label": doc.get("label", doc["id"]),
            "source": doc.get("source", ""),
            "tier": doc.get("tier", ""),
            "status": dl_status,
            "md_files": [],
            "convert_status": None,
            "chunked": False,
        }

        # Create stub for failed/skipped_auth downloads
        if dl_status in ("DOWNLOAD_FAILED", "SKIPPED_AUTH", "SKIPPED_ROBOTS",
                          "FAILED_VERIFY", "FAILED_EMPTY", "FILE_NOT_FOUND"):
            stub_path = create_stub_md(doc, md_dir, dl, group_meta, download_date)
            dr["md_files"] = [stub_path]
            dr["convert_status"] = "STUB"
            dr["status"] = dl_status
            tqdm.write(f"    [STUB] {doc['id']} — {dl_status}")
            doc_results.append(dr)
            continue

        if not file_path or not file_path.exists():
            stub_path = create_stub_md(doc, md_dir, {"status": "FILE_MISSING", "error": "Raw file not found"}, group_meta, download_date)
            dr["md_files"] = [stub_path]
            dr["convert_status"] = "STUB"
            doc_results.append(dr)
            continue

        try:
            if file_path.suffix.lower() == ".pdf":
                pdf_bytes = file_path.read_bytes()
                md_paths = chunk_and_convert_pdf(
                    pdf_bytes, file_path, doc, group_meta, md_dir, cfg
                )
                dr["md_files"] = md_paths
                dr["chunked"] = len(md_paths) > 1
                dr["convert_status"] = "OK"
                dr["status"] = "CONVERTED_OK"
                tqdm.write(
                    f"    ✓ {doc['id']} — PDF → {len(md_paths)} .md file(s)"
                )
            elif file_path.suffix.lower() in (".html", ".htm"):
                md_content = convert_html_to_md_sections(file_path, doc, group_meta, cfg)
                slug = _make_slug(doc.get("label", doc["id"]))
                md_path = md_dir / f"{doc['id']}-{slug}-converted.md"
                md_path.write_text(md_content, encoding="utf-8")
                dr["md_files"] = [md_path]
                dr["convert_status"] = "OK"
                dr["status"] = "CONVERTED_OK"
                tqdm.write(f"    ✓ {doc['id']} — HTML → .md")
            else:
                tqdm.write(f"    ? {doc['id']} — unknown file type: {file_path.suffix}")
                dr["convert_status"] = "SKIPPED_TYPE"

        except Exception as e:
            tqdm.write(f"    ✗ {doc['id']} — conversion error: {e}")
            stub_path = create_stub_md(
                doc, md_dir,
                {"status": "CONVERSION_FAILED", "error": str(e)},
                group_meta, download_date
            )
            dr["md_files"] = [stub_path]
            dr["convert_status"] = "FAILED"

        doc_results.append(dr)

    print_conversion_summary(group_id, doc_results, md_dir)

    # Write per-group index
    idx_path = write_group_index(group_meta, md_dir, doc_results)
    print(f"  [index] Group index written → {idx_path}")
    log_entry(f"GROUP_INDEX | {group_id} | {idx_path}")

    return {"group_meta": group_meta, "doc_results": doc_results}


def find_manifest_for_group(group_id: str, url_list_dir: Path) -> Path:
    """Find the YAML manifest file for a given group ID."""
    gnum = group_id.lstrip("G").lstrip("0") or "1"
    candidates = [
        url_list_dir / f"group{gnum.zfill(2)}.yaml",
        url_list_dir / f"group{gnum}.yaml",
        url_list_dir / f"{group_id.lower()}.yaml",
    ]
    for c in candidates:
        if c.exists():
            return c
    return None

# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Payments Knowledge Base Builder — PRD v1.0",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --group G01
  python main.py --group G01 --convert-only
  python main.py --group G01 --download-only
  python main.py --group ALL
  python main.py --group G01 --incremental
  python main.py --group G01 --group-yaml url-lists/group01.yaml
  python main.py --group G01 --output ~/Documents/my-kb
        """,
    )
    parser.add_argument("--group", "-g", default="G01",
                        help="Group to process: G01, G02, …, G16, or ALL (default: G01)")
    parser.add_argument("--output", "-o", default=None,
                        help="KB root output directory (overrides config.yaml kb_root)")
    parser.add_argument("--config", default=None,
                        help="Path to config.yaml (default: ./config.yaml)")
    parser.add_argument("--group-yaml", default=None,
                        help="Path to group YAML manifest file (overrides auto-discovery)")
    parser.add_argument("--download-only", action="store_true",
                        help="Only download, skip conversion")
    parser.add_argument("--convert-only", action="store_true",
                        help="Only convert (skip download, use existing raw/ files)")
    parser.add_argument("--incremental", action="store_true",
                        help="Skip already-downloaded files")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print what would be done without downloading or converting")
    parser.add_argument("--auto-discover", action="store_true",
                        help="Auto-discover documents via web search if no manifest exists for the group")
    parser.add_argument("--rediscover", action="store_true",
                        help="Re-run discovery even if a manifest already exists (overwrites after backup)")
    args = parser.parse_args()

    # Load config
    cfg_path = Path(args.config) if args.config else None
    cfg = load_config(cfg_path)

    # CLI overrides
    if args.output:
        cfg["kb_root"] = args.output
    if args.incremental:
        cfg["run_mode"]["incremental"] = True
    if args.download_only:
        cfg["run_mode"]["download_only"] = True
    if args.convert_only:
        cfg["run_mode"]["convert_only"] = True

    kb_root = Path(cfg["kb_root"]).expanduser().resolve()
    _raw_url_list = cfg.get("url_list_dir", "url-lists")
    _url_list_path = Path(_raw_url_list).expanduser()
    if not _url_list_path.is_absolute():
        _url_list_path = SCRIPT_DIR / _url_list_path
    url_list_dir = _url_list_path.resolve()

    # Print header
    print("=" * 60)
    print("  Payments Knowledge Base Builder — PRD v1.0")
    print(f"  KB Root   : {kb_root}")
    print(f"  URL Lists : {url_list_dir}")
    print(f"  Mode      : ", end="")
    modes = []
    if cfg["run_mode"]["download_only"]:
        modes.append("download-only")
    elif cfg["run_mode"]["convert_only"]:
        modes.append("convert-only")
    else:
        modes.append("download + convert")
    if cfg["run_mode"]["incremental"]:
        modes.append("incremental")
    if args.dry_run:
        modes.append("DRY RUN")
    if args.auto_discover:
        modes.append("auto-discover")
    if args.rediscover:
        modes.append("rediscover")
    print(", ".join(modes))
    print("=" * 60)

    if args.dry_run:
        print("\n[DRY RUN] Would scaffold folders and process groups. No files written.")
        return

    # Scaffold
    scaffold_folders(kb_root)

    # Save default config.yaml to KB root if not present
    save_default_config(kb_root / "config.yaml")

    # Setup run log
    setup_run_log(kb_root, cfg)
    log_entry(f"RUN_START | group={args.group} | kb_root={kb_root}")

    # Determine groups to process
    group_arg = args.group.upper()
    if group_arg == "ALL":
        groups_to_process = [g["id"] for g in GROUPS]
    else:
        groups_to_process = [group_arg]

    # Library warnings
    if not HAS_PDFMINER and not HAS_PYMUPDF:
        print("[WARN] Neither pdfminer.six nor PyMuPDF is installed — PDF conversion will fail.")
        print("       Run: pip install pdfminer.six PyMuPDF")
    if not HAS_BS4:
        print("[WARN] beautifulsoup4/html2text not installed — HTML conversion will fail.")
        print("       Run: pip install beautifulsoup4 html2text lxml")
    if not HAS_CAMELOT:
        print("[WARN] camelot-py not installed — PDF table extraction will be limited.")
        print("       Run: pip install camelot-py[cv]")

    # Process each group
    all_group_results = []
    for group_id in groups_to_process:
        # Find manifest
        if args.group_yaml and len(groups_to_process) == 1:
            manifest_path = Path(args.group_yaml).expanduser().resolve()
        else:
            manifest_path = find_manifest_for_group(group_id, url_list_dir)

        # ── Auto-discovery ────────────────────────────────────────────────
        should_discover = (
            (args.auto_discover and not manifest_path) or
            (args.rediscover)
        )
        if should_discover:
            if not HAS_DISCOVER:
                print(f"\n[ERROR] discover.py not found — cannot auto-discover.")
                print(f"        Make sure discover.py is in the same directory as main.py.")
                log_entry(f"DISCOVER_ERROR | {group_id} | discover.py missing")
            else:
                print(f"\n[discover] Starting auto-discovery for {group_id}…")
                discovered_path = run_discovery(
                    group_id=group_id,
                    output_dir=url_list_dir,
                    max_results_per_query=cfg.get("discovery", {}).get("max_results_per_query", 8),
                    min_score=cfg.get("discovery", {}).get("min_score", 1),
                )
                if discovered_path and discovered_path.exists():
                    manifest_path = discovered_path
                    log_entry(f"DISCOVER_OK | {group_id} | {manifest_path}")
                else:
                    log_entry(f"DISCOVER_SKIP | {group_id} | user declined or no results")

        if not manifest_path:
            print(f"\n[SKIP] No manifest found for {group_id} in {url_list_dir}")
            if not args.auto_discover:
                print(f"       Tip: run with --auto-discover to find documents automatically.")
            else:
                print(f"       Discovery returned no approved documents.")
            log_entry(f"SKIP | {group_id} | no manifest found")
            continue

        print(f"\n{'=' * 60}")
        print(f"  Processing {group_id} — manifest: {manifest_path.name}")
        print(f"{'=' * 60}")
        log_entry(f"GROUP_START | {group_id} | {manifest_path}")

        group_result = process_group(
            group_id=group_id,
            manifest_path=manifest_path,
            kb_root=kb_root,
            cfg=cfg,
            download_only=cfg["run_mode"]["download_only"],
            convert_only=cfg["run_mode"]["convert_only"],
            incremental=cfg["run_mode"]["incremental"],
        )
        all_group_results.append(group_result)
        log_entry(f"GROUP_END | {group_id} | docs={len(group_result['doc_results'])}")

    # Write master index
    if all_group_results:
        master_path = write_master_index(kb_root, all_group_results)
        print(f"\n[index] Master index written → {master_path}")
        log_entry(f"MASTER_INDEX | {master_path}")

    flush_log()

    print(f"\n{'=' * 60}")
    print("  Build complete!")
    print(f"  KB root    : {kb_root}")
    if _run_log_path:
        print(f"  Run log    : {_run_log_path}")
    print(f"{'=' * 60}\n")


if __name__ == "__main__":
    main()
