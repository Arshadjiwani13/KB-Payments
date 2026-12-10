#!/usr/bin/env python3
"""
Payments Knowledge Base Builder
================================
Downloads payment-system reference documents and converts them into a
structured Markdown knowledge base on your local filesystem.

Usage:
    python build_payments_kb.py --output ~/Documents/payments-kb

Requirements:
    pip install -r requirements.txt
"""

import argparse
import json
import re
import sys
import time
import textwrap
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

import requests
from tqdm import tqdm

try:
    import pdfplumber
    HAS_PDFPLUMBER = True
except ImportError:
    HAS_PDFPLUMBER = False
    print("[WARN] pdfplumber not installed — PDF text extraction will be skipped.")
    print("       Run: pip install pdfplumber")

try:
    from bs4 import BeautifulSoup
    import html2text
    HAS_BS4 = True
except ImportError:
    HAS_BS4 = False
    print("[WARN] beautifulsoup4/html2text not installed — HTML extraction will be skipped.")
    print("       Run: pip install beautifulsoup4 html2text")


SCRIPT_DIR = Path(__file__).parent


# ---------------------------------------------------------------------------
# Folder structure for all 16 groups
# ---------------------------------------------------------------------------

FOLDER_STRUCTURE = {
    "01-instruments": {
        "_readme": "Payment instruments — classification by transaction type and speed.",
        "rtp": "Real-Time / Instant Payments (individual transaction, immediate finality)",
        "ach-batch": {
            "_readme": "ACH / Batch clearing systems — deferred net settlement, bulk files.",
            "global": "Global cross-country ACH concept documents",
            "us": "United States — NACHA / FedACH / EPN",
            "eu": "Europe — SEPA CT / SDD",
            "uk": "United Kingdom — Bacs Direct Credit / Direct Debit",
            "ca": "Canada — AFT / ACSS",
            "au": "Australia — BECS / Direct Entry",
            "in": "India — NACH / ECS",
            "sg": "Singapore — GIRO / IBG / eGIRO",
            "sa": "Saudi Arabia — ACH / SADAD",
            "ae": "UAE — UAEDDS",
            "latam": "Latin America — CCA (Chile), TED/DOC (Brazil), others",
        },
        "swift-wire": "SWIFT / High-value wire transfers (RTGS, correspondent banking)",
        "cards-iso8583": "Card networks — ISO 8583, Visa/Mastercard rails, acquiring/issuing",
        "checks-paper": "Cheque / paper-based instruments, truncation (Check 21, Image Clearing)",
        "mobile-wallets": "Mobile wallets and overlay services (e2e settlement)",
    },
    "02-schemes": {
        "_readme": "Country and regional payment scheme rulebooks and operating procedures.",
        "global": "Cross-border and multi-country schemes (SWIFT CBPR+, ISO 20022 universal)",
        "eu": "Europe — SEPA CT, SEPA Inst, SDD Core, SDD B2B, TARGET2, TIPS",
        "uk": "United Kingdom — FPS, CHAPS, Bacs",
        "ae": "UAE — AFTS, IPI, AlTareq / UAEDDS",
        "qa": "Qatar — FAWRAN, QPAY",
        "sa": "Saudi Arabia — SARIE, SADAD, ACH",
        "bh": "Bahrain — EFTS, Fawri+",
        "sg": "Singapore — FAST, PayNow, MEPS+, GIRO/IBG",
        "in": "India — NEFT, RTGS, IMPS, UPI, NACH",
        "au": "Australia — NPP/Osko, BECS/Direct Entry, HVCS",
        "us": "United States — FedNow, RTP, ACH (FedACH/EPN), FedWire, CHIPS",
        "ca": "Canada — Lynx, AFT/ACSS, Interac e-Transfer",
    },
    "03-messaging-standards": {
        "_readme": "Payment messaging formats and protocol specifications.",
        "iso20022-mx": "ISO 20022 MX messages — pacs, pain, camt, reda namespaces",
        "mt-legacy": "SWIFT MT legacy message formats (MT 103, MT 202, MT 940, etc.)",
        "iso8583": "ISO 8583 — card transaction messaging standard",
        "nacha-ach": "NACHA ACH file format — PPDO, batch headers, addenda records",
        "ebics": "EBICS — Electronic Banking Internet Communication Standard",
    },
    "04-open-finance": {
        "_readme": "Open banking, open finance APIs and regulatory frameworks.",
        "psd2-psd3": "EU PSD2 / PSD3 — PIS, AIS, SCA, RTS on strong authentication",
        "uae-altareq": "UAE AlTareq open finance framework (CBUAE)",
        "sg-sgfin": "Singapore SGFinDex and MAS open finance initiatives",
        "uk-obie": "UK Open Banking (OBIE) — AISP, PISP, CBPII",
        "in-aa": "India Account Aggregator (AA) framework",
        "br-ofinance": "Brazil Open Finance (Banco Central do Brasil)",
        "us-1033": "US CFPB Rule 1033 — consumer financial data rights",
    },
    "05-compliance-aml": {
        "_readme": "AML, KYC, sanctions screening, fraud, and financial crime compliance.",
        "fatf": "FATF recommendations and guidance notes",
        "sanctions": "OFAC, UN, EU sanctions lists and screening",
        "kyc-cdd": "KYC, Customer Due Diligence, beneficial ownership",
        "travel-rule": "FATF Travel Rule (wire transfer information requirements)",
        "fraud-prevention": "Payment fraud typologies, prevention, and reporting",
        "pep": "Politically Exposed Persons (PEP) screening",
    },
    "06-fx-crossborder": {
        "_readme": "Foreign exchange, cross-border payment corridors, and remittances.",
        "swift-gpi": "SWIFT gpi — cross-border payment tracking and speed",
        "remittances": "Remittance corridors — World Bank, CPMI reports",
        "fx-settlement": "FX settlement — CLS, PvP, liquidity management",
        "correspondent-banking": "Correspondent banking network, derisking, nostro/vostro",
        "cbdc": "Central Bank Digital Currencies — wholesale and retail CBDC",
    },
    "07-architecture-tech": {
        "_readme": "Payment system architecture, infrastructure, and technology platforms.",
        "rtgs-infrastructure": "Real-Time Gross Settlement (RTGS) infrastructure and design",
        "iso20022-migration": "ISO 20022 migration programmes (SWIFT, TARGET2, Fedwire)",
        "api-design": "Payment API design patterns, REST/GraphQL, webhook standards",
        "settlement-models": "Settlement models — DNS, RTGS, hybrid, deferred net",
        "liquidity-management": "Intraday liquidity, daylight overdrafts, collateral",
        "security-auth": "Payment security — 3DS, SCA, tokenisation, HSM",
        "cloud-infra": "Cloud infrastructure for payment processing",
    },
    "08-regulatory": {
        "_readme": "Regulatory bodies, oversight frameworks, and policy documents.",
        "bis-cpmi": "BIS CPMI — Committee on Payments and Market Infrastructures",
        "mas": "Monetary Authority of Singapore (MAS)",
        "cbuae": "Central Bank of the UAE (CBUAE)",
        "sama": "Saudi Central Bank (SAMA)",
        "fatf": "Financial Action Task Force (FATF) — payments-specific guidance",
        "ecb": "European Central Bank (ECB) — payment oversight",
        "federal-reserve": "US Federal Reserve — payment policy and regulation",
        "bank-of-england": "Bank of England — UK payment oversight",
        "rbi": "Reserve Bank of India (RBI) — payment policy",
        "worldbank": "World Bank — global payment policy and financial inclusion",
    },
    "09-vendor-platforms": {
        "_readme": "Third-party payment platforms, processors, and infrastructure vendors.",
        "swift": "SWIFT — network, products, ISO 20022 migration",
        "visa-mastercard": "Visa / Mastercard — network rules, processing specs",
        "stripe-adyen": "Stripe, Adyen, Worldpay — payment processor APIs",
        "jpmorgan-citi": "JP Morgan, Citi, HSBC — treasury and correspondent banking",
        "bottomline-finastra": "Bottomline, Finastra, Temenos — payment software vendors",
        "cloud-providers": "AWS, Google Cloud, Azure — managed payment services",
    },
    "10-rtp-instant": {
        "_readme": "Real-time / instant payment systems — G2 equivalent documents.",
        "global": "Global overview of real-time payment systems",
        "eu": "Europe — SEPA Instant (SCT Inst), RT1, TIPS",
        "uk": "UK — Faster Payments Service (FPS)",
        "ae": "UAE — IPI (Immediate Payment Instruction)",
        "sg": "Singapore — FAST, PayNow",
        "in": "India — IMPS, UPI",
        "au": "Australia — NPP / Osko",
        "us": "US — FedNow, RTP (The Clearing House)",
        "br": "Brazil — PIX",
    },
    "11-high-value-rtgs": {
        "_readme": "High-value / wholesale payment systems and RTGS — G3 equivalent.",
        "global": "Global RTGS comparison (BIS, World Bank)",
        "eu": "TARGET2 / T2 (ECB)",
        "uk": "CHAPS (Bank of England)",
        "us": "Fedwire Funds Service, CHIPS",
        "sg": "MEPS+ (MAS)",
        "ae": "UAEFTS / RTGS (CBUAE)",
        "sa": "SARIE RTGS (SAMA)",
        "in": "RTGS India (RBI)",
    },
    "12-cards": {
        "_readme": "Card networks, schemes, and payment card industry standards — G4.",
        "pci-dss": "PCI DSS — Payment Card Industry Data Security Standard",
        "visa-rules": "Visa Operating Regulations and Core Rules",
        "mastercard-rules": "Mastercard Rules and Bylaws",
        "emv": "EMV — chip card standard, contactless",
        "3ds": "3-D Secure (3DS2) — online card authentication",
        "acquiring": "Merchant acquiring — interchange, MDR, settlement",
        "issuing": "Card issuing — bin sponsorship, prepaid, virtual cards",
    },
    "13-cbdc": {
        "_readme": "Central Bank Digital Currencies — design, pilots, and policy.",
        "retail-cbdc": "Retail CBDC — design models, distribution, wallets",
        "wholesale-cbdc": "Wholesale CBDC — interbank settlement, DLT-based",
        "projects": "CBDC pilots — Project Dunbar, mBridge, e-CNY, Digital Euro, others",
        "policy": "CBDC policy papers — BIS, IMF, World Bank",
    },
    "14-financial-inclusion": {
        "_readme": "Financial inclusion, payment access, and emerging market infrastructure.",
        "mobile-money": "Mobile money — M-Pesa, bKash, MTN Mobile Money",
        "agent-banking": "Agent banking networks",
        "remittances-inclusion": "Remittances for financial inclusion",
        "policy-inclusion": "World Bank / BIS financial inclusion policy",
    },
    "15-schemes-emerging": {
        "_readme": "Emerging market payment schemes not covered in other groups.",
        "africa": "Africa — NIP/NEFT Nigeria, SAMOS South Africa, GhIPSS Ghana, Kenya RTGS",
        "latam": "Latin America — PIX Brazil, CCA Chile, SPEI Mexico",
        "mena": "MENA — Fawri+ Bahrain, OmanNet, Egypt RTGS",
        "sea": "Southeast Asia — PromptPay Thailand, DuitNow Malaysia, GCash Philippines",
    },
    "16-iso20022-adoption": {
        "_readme": "ISO 20022 adoption timelines, migration guides, and implementation specs.",
        "global-timeline": "Global ISO 20022 adoption timeline (SWIFT, central banks)",
        "swift-migration": "SWIFT cross-border ISO 20022 migration programme",
        "pacs-messages": "pacs namespace — payment clearing and settlement messages",
        "pain-messages": "pain namespace — payment initiation messages",
        "camt-messages": "camt namespace — cash management messages",
        "cbpr-plus": "CBPR+ — Cross-Border Payments and Reporting Plus (SWIFT)",
        "country-programmes": "Country-level ISO 20022 migration programmes",
    },
}

GROUP1_TIERS = {
    "tier0": "Global / Generic ACH Concept (Cross-Country)",
    "tier1a": "SEPA Scheme Rulebooks (Europe)",
    "tier1b": "SEPA Clearing Operational Procedures (Germany / Bundesbank)",
    "tier1c": "Country-Specific ACH Official Documents",
    "tier2": "Regulatory Handbooks & Policy References",
}


# ---------------------------------------------------------------------------
# HTTP helpers
# ---------------------------------------------------------------------------

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}


def fetch_url(url: str, timeout: int = 30) -> tuple:
    """Fetch a URL. Returns (content_bytes, content_type) or (None, '')."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
        resp.raise_for_status()
        ct = resp.headers.get("Content-Type", "")
        return resp.content, ct
    except requests.RequestException as e:
        print(f"  [FAIL] {url} — {e}")
        return None, ""


# ---------------------------------------------------------------------------
# Folder scaffold
# ---------------------------------------------------------------------------

def scaffold_folders(base: Path) -> None:
    """Create the full /payments-kb/ folder tree with README placeholders."""
    print(f"\n[1/5] Scaffolding folder structure under {base}")

    def _write_readme(path: Path, text: str, title: str) -> None:
        readme = path / "README.md"
        if not readme.exists():
            readme.write_text(f"# {title}\n\n{text}\n", encoding="utf-8")

    def _recurse(node, current_path: Path, depth: int = 0) -> None:
        for key, val in node.items():
            if key == "_readme":
                continue
            child = current_path / key
            child.mkdir(parents=True, exist_ok=True)
            if isinstance(val, dict):
                desc = val.get("_readme", f"{key} sub-folder")
                _write_readme(child, desc, key)
                _recurse(val, child, depth + 1)
            else:
                _write_readme(child, val, key)

    base.mkdir(parents=True, exist_ok=True)
    _recurse(FOLDER_STRUCTURE, base)
    print("  Done — folder tree created.")


# ---------------------------------------------------------------------------
# Metadata extraction helpers
# ---------------------------------------------------------------------------

# Common version patterns across payment documents
_VERSION_PATTERNS = [
    r"[Vv]ersion\s+([\d]+\.[\d]+(?:\.[\d]+)?)",
    r"\bv([\d]+\.[\d]+(?:\.[\d]+)?)\b",
    r"[Vv]ersion\s+([\d]+)",
    r"(?:Rulebook|Guide|Rules|Report)\s+([\d]+\.[\d]+)",
    r"(?:Edition|Issue)\s+([\d]+)",
]

# Common date patterns
_DATE_PATTERNS = [
    r"(\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+20\d\d)",
    r"((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+20\d\d)",
    r"((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+20\d\d)",
    r"(20\d\d[-/]\d{2}[-/]\d{2})",
    r"\b(20\d\d)\b",
]

# Diagram/flowchart signal words
_DIAGRAM_SIGNALS = [
    r"(?i)\bflow(?:chart|diagram|chart)?\b",
    r"(?i)\bsequence\s+diagram\b",
    r"(?i)\bprocess\s+flow\b",
    r"(?i)\bpayment\s+(?:flow|lifecycle|process)\b",
    r"(?i)\b(?:step|phase)\s+\d+\b",
    r"(?i)\bactor\b",
    r"(?i)\bfigure\s+\d+\b",
    r"(?i)\bdiagram\b",
    r"(?i)\barchitecture\s+(?:diagram|overview)\b",
]

# Architecture / system component signal words
_ARCH_SIGNALS = [
    r"(?i)\bsystem\s+(?:architecture|components?|overview)\b",
    r"(?i)\binfrastructure\b",
    r"(?i)\binterface[sd]?\b",
    r"(?i)\bcomponent[sd]?\b",
    r"(?i)\bmodule[sd]?\b",
    r"(?i)\bplatform\b",
    r"(?i)\bnetwork\s+(?:diagram|topology|overview)\b",
    r"(?i)\bparticipant[sd]?\b",
    r"(?i)\boperator\b",
    r"(?i)\bsettlement\s+(?:agent|model|system)\b",
    r"(?i)\bclearing\s+(?:house|agent|system)\b",
]

# Known payment system actors (used to extract architecture entities)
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


def extract_version(text: str) -> str:
    """Try to extract a version string from document text."""
    for pattern in _VERSION_PATTERNS:
        m = re.search(pattern, text[:5000])
        if m:
            return m.group(1)
    return "Not specified"


def extract_date(text: str) -> str:
    """Try to extract a publication/effective date from document text."""
    for pattern in _DATE_PATTERNS:
        m = re.search(pattern, text[:5000])
        if m:
            return m.group(1)
    return "Not specified"


def detect_diagram_sections(text: str) -> list:
    """Return paragraphs/sentences that appear to describe diagrams or flowcharts."""
    found = []
    paragraphs = [p.strip() for p in re.split(r"\n{2,}", text) if p.strip()]
    for para in paragraphs:
        for sig in _DIAGRAM_SIGNALS:
            if re.search(sig, para):
                found.append(para)
                break
    return found


def detect_arch_components(text: str) -> list:
    """Extract sentences that describe system components or architecture."""
    found = []
    sentences = re.split(r"(?<=[.!?])\s+", text)
    for sent in sentences:
        for sig in _ARCH_SIGNALS:
            if re.search(sig, sent):
                found.append(sent.strip())
                break
    # Also capture lines mentioning known actors with a role description
    for actor in _KNOWN_ACTORS:
        pattern = rf"\b{re.escape(actor)}\b[^.]*(?:is|are|acts?|processes?|handles?|receives?|sends?|routes?|settles?|clears?)[^.]*\."
        for m in re.finditer(pattern, text, re.IGNORECASE):
            snippet = m.group(0).strip()
            if snippet not in found:
                found.append(snippet)
    return found[:30]  # cap at 30 to avoid bloat


def build_diagram_section(diagram_paras: list) -> str:
    """Render diagram paragraphs as numbered step sequences."""
    if not diagram_paras:
        return (
            "*No explicit diagram or flowchart text was detected in this document. "
            "If the source PDF contains embedded vector diagrams, refer to the raw PDF file "
            "and describe each flow manually following the format below:*\n\n"
            "**Format for manual diagram capture:**\n\n"
            "1. **[Actor/System]** — [action taken]\n"
            "2. **[Actor/System]** → **[Next Actor/System]** — [message or data passed]\n"
            "   - Decision point: if [condition] → go to step N\n"
            "3. [Continue for each step...]\n"
        )

    lines = []
    step = 1
    for para in diagram_paras:
        # Identify actors mentioned in this paragraph
        actors_found = [a for a in _KNOWN_ACTORS if re.search(rf"\b{re.escape(a)}\b", para, re.IGNORECASE)]
        actor_label = " / ".join(actors_found[:3]) if actors_found else "System"

        # Try to split into sub-steps if semicolons or numbered items exist
        sub_steps = re.split(r";\s*|\n+|\s{2,}", para)
        sub_steps = [s.strip() for s in sub_steps if len(s.strip()) > 15]

        if len(sub_steps) > 1:
            for sub in sub_steps:
                lines.append(f"{step}. **{actor_label}** — {sub}")
                step += 1
        else:
            lines.append(f"{step}. **{actor_label}** — {para}")
            step += 1

    return "\n".join(lines)


def build_arch_section(arch_sentences: list) -> str:
    """Render architecture component descriptions as a structured list."""
    if not arch_sentences:
        return (
            "*No explicit system architecture text was automatically detected. "
            "If the source PDF contains architecture diagrams, refer to the raw PDF file "
            "and populate the following structure manually:*\n\n"
            "| Component | Role | Interfaces With |\n"
            "|-----------|------|-----------------|\n"
            "| [Name]    | [Description of what it does] | [Other components it connects to] |\n"
        )

    lines = [
        "| Component | Description |",
        "|-----------|-------------|",
    ]
    seen = set()
    for sent in arch_sentences:
        key = sent[:60]
        if key in seen:
            continue
        seen.add(key)
        # Try to extract a component name from the sentence
        actor_match = None
        for actor in _KNOWN_ACTORS:
            if re.search(rf"\b{re.escape(actor)}\b", sent, re.IGNORECASE):
                actor_match = actor
                break
        component = actor_match or "System Component"
        desc = sent.replace("|", "/").strip()
        lines.append(f"| {component} | {desc} |")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# PDF markdown builder
# ---------------------------------------------------------------------------

def extract_pdf_text(pdf_bytes: bytes) -> list:
    """Extract pages from a PDF as {page_num, text, tables, char_data}."""
    if not HAS_PDFPLUMBER:
        return []
    import io
    pages = []
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            text = page.extract_text() or ""
            tables = page.extract_tables() or []
            # Try to get character-level data for font-size heading detection
            try:
                chars = page.chars
            except Exception:
                chars = []
            pages.append({"page_num": i, "text": text, "tables": tables, "chars": chars})
    return pages


def tables_from_pdf_pages(pages: list) -> list:
    tables = []
    for p in pages:
        tables.extend(p.get("tables", []))
    return tables


def _detect_headings_from_chars(chars: list) -> set:
    """
    Return a set of text strings that appear to be headings based on font size.
    A line is a heading if its average font size is >= 1.2x the document body size.
    """
    if not chars:
        return set()

    sizes = [c.get("size", 0) for c in chars if c.get("size", 0) > 0]
    if not sizes:
        return set()

    body_size = sorted(sizes)[len(sizes) // 2]  # median as body size proxy
    threshold = body_size * 1.2

    # Group chars into lines by y-coordinate (within 2pt tolerance)
    lines: dict = {}
    for c in chars:
        y = round(c.get("top", 0) / 2) * 2
        lines.setdefault(y, []).append(c)

    heading_texts = set()
    for y, line_chars in lines.items():
        avg_size = sum(c.get("size", 0) for c in line_chars) / len(line_chars)
        if avg_size >= threshold:
            text = "".join(c.get("text", "") for c in sorted(line_chars, key=lambda x: x.get("x0", 0)))
            text = text.strip()
            if text and len(text) > 2:
                heading_texts.add(text)

    return heading_texts


def pdf_pages_to_markdown(pages: list, title: str, source: str, doc_url: str) -> str:
    full_text = "\n".join(p["text"] for p in pages)
    all_tables = tables_from_pdf_pages(pages)

    # Collect all char data for heading detection
    all_chars = []
    for p in pages:
        all_chars.extend(p.get("chars", []))
    font_headings = _detect_headings_from_chars(all_chars)

    version = extract_version(full_text)
    pub_date = extract_date(full_text)
    diagram_paras = detect_diagram_sections(full_text)
    arch_sentences = detect_arch_components(full_text)

    lines = []
    lines.append(f"# {title}\n")
    lines.append(f"**Source:** {source}  ")
    lines.append(f"**URL:** {doc_url}  ")
    lines.append(f"**Version:** {version}  ")
    lines.append(f"**Date:** {pub_date}  ")
    lines.append(f"**Extracted:** {datetime.now().strftime('%Y-%m-%d')}  ")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Body text with heading detection
    lines.append("## Document Content\n")
    for raw_line in full_text.split("\n"):
        stripped = raw_line.strip()
        if not stripped:
            lines.append("")
            continue

        # Use font-size heading data if available
        if stripped in font_headings:
            lines.append(f"### {stripped}\n")
            continue

        # Fallback heuristics: ALL-CAPS short lines, numbered section headers
        if re.match(r"^\d+(\.\d+)*\s+[A-Z]", stripped) and len(stripped) < 100:
            lines.append(f"### {stripped}\n")
        elif re.match(r"^[A-Z][A-Z0-9 \-/&,:]{3,60}$", stripped):
            lines.append(f"### {stripped}\n")
        else:
            lines.append(stripped)

    # Tables
    if all_tables:
        lines.append("\n## Extracted Tables\n")
        for t_idx, table in enumerate(all_tables, start=1):
            if not table or not table[0]:
                continue
            lines.append(f"### Table {t_idx}\n")
            header = [str(c or "").strip() for c in table[0]]
            if not any(header):
                continue
            lines.append("| " + " | ".join(header) + " |")
            lines.append("| " + " | ".join(["---"] * len(header)) + " |")
            for row in table[1:]:
                cells = [str(c or "").strip().replace("\n", " ") for c in row]
                while len(cells) < len(header):
                    cells.append("")
                lines.append("| " + " | ".join(cells[:len(header)]) + " |")
            lines.append("")

    # Diagrams and flowcharts
    lines.append("\n## Diagrams and Flowcharts\n")
    lines.append(
        "> The following section captures process flows, sequence diagrams, and flowchart "
        "logic extracted or inferred from the document text. Each flow is rendered as a "
        "numbered sequence of steps, with actors and decision points labelled.\n"
    )
    lines.append(build_diagram_section(diagram_paras))

    # Architecture components
    lines.append("\n## System Architecture Components\n")
    lines.append(
        "> Components, systems, and actors identified in this document with their roles "
        "and interactions.\n"
    )
    lines.append(build_arch_section(arch_sentences))

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# HTML markdown builder
# ---------------------------------------------------------------------------

def html_to_markdown(html_bytes: bytes, title: str, source: str, doc_url: str) -> str:
    if not HAS_BS4:
        return (
            f"# {title}\n\n"
            f"**Source:** {source}  \n"
            f"**URL:** {doc_url}  \n"
            f"**Version:** Not specified  \n"
            f"**Date:** Not specified  \n"
            f"**Extracted:** {datetime.now().strftime('%Y-%m-%d')}  \n\n"
            "*HTML extraction not available — install beautifulsoup4*\n"
        )

    soup = BeautifulSoup(html_bytes, "lxml")

    for tag in soup(["script", "style", "nav", "footer", "header", "aside", "noscript", "form"]):
        tag.decompose()

    # Extract all visible text for metadata detection
    raw_text = soup.get_text(separator="\n", strip=True)
    version = extract_version(raw_text)
    pub_date = extract_date(raw_text)
    diagram_paras = detect_diagram_sections(raw_text)
    arch_sentences = detect_arch_components(raw_text)

    h = html2text.HTML2Text()
    h.ignore_links = False
    h.ignore_images = True
    h.body_width = 0
    h.ul_item_mark = "-"
    h.heading_style = "ATX"

    # Prefer main content area
    main = (
        soup.find("main")
        or soup.find("article")
        or soup.find("div", {"id": "content"})
        or soup.find("div", {"class": re.compile(r"content|main|body", re.I)})
        or soup.body
        or soup
    )

    md_body = h.handle(str(main))

    # Diagram section
    diag_section = (
        "\n## Diagrams and Flowcharts\n\n"
        "> Process flows and sequence diagrams extracted from page content.\n\n"
        + build_diagram_section(diagram_paras)
    )

    # Architecture section
    arch_section = (
        "\n## System Architecture Components\n\n"
        "> Components and actors identified in this document with their roles.\n\n"
        + build_arch_section(arch_sentences)
    )

    output = "\n".join([
        f"# {title}\n",
        f"**Source:** {source}  ",
        f"**URL:** {doc_url}  ",
        f"**Version:** {version}  ",
        f"**Date:** {pub_date}  ",
        f"**Extracted:** {datetime.now().strftime('%Y-%m-%d')}  ",
        "",
        "---",
        "",
        "## Document Content\n",
        md_body,
        diag_section,
        arch_section,
    ])
    return output


# ---------------------------------------------------------------------------
# Downloader + converter
# ---------------------------------------------------------------------------

def process_document(doc: dict, base: Path) -> dict:
    """Download and convert a single document. Returns a status dict."""
    folder = base / doc["folder"]
    folder.mkdir(parents=True, exist_ok=True)

    raw_ext = ".pdf" if doc["type"] == "pdf" else ".html"
    raw_file = folder / f"{doc['filename']}{raw_ext}"
    md_file = folder / f"{doc['filename']}.md"

    result = {"id": doc["id"], "label": doc["label"], "status": "ok", "md_file": str(md_file)}

    if raw_file.exists() and md_file.exists():
        result["status"] = "skipped (already exists)"
        return result

    content, ct = fetch_url(doc["url"])
    if content is None:
        result["status"] = "failed (download)"
        return result

    raw_file.write_bytes(content)

    source = _source_from_url(doc["url"])

    if doc["type"] == "pdf":
        pages = extract_pdf_text(content)
        if pages:
            md = pdf_pages_to_markdown(pages, doc["label"], source, doc["url"])
        else:
            md = (
                f"# {doc['label']}\n\n"
                f"**Source:** {source}  \n"
                f"**URL:** {doc['url']}  \n"
                f"**Version:** Not specified  \n"
                f"**Date:** Not specified  \n"
                f"**Downloaded:** {datetime.now().strftime('%Y-%m-%d')}  \n\n"
                f"*PDF text extraction unavailable — raw file saved at `{raw_file.name}`*\n\n"
                f"## Diagrams and Flowcharts\n\n"
                f"*Refer to the raw PDF file for embedded diagrams.*\n\n"
                f"## System Architecture Components\n\n"
                f"*Refer to the raw PDF file for architecture diagrams.*\n"
            )
    else:
        md = html_to_markdown(content, doc["label"], source, doc["url"])

    md_file.write_text(md, encoding="utf-8")
    return result


def _source_from_url(url: str) -> str:
    parsed = urlparse(url)
    return parsed.netloc.lstrip("www.")


# ---------------------------------------------------------------------------
# Manifest validation
# ---------------------------------------------------------------------------

MANIFEST_REQUIRED_KEYS = {"group", "title", "documents"}
DOC_REQUIRED_KEYS = {"id", "label", "tier", "folder", "type", "url", "filename"}
DOC_VALID_TYPES = {"pdf", "html"}


def validate_manifest(manifest: dict, manifest_path: str) -> None:
    """Validate a group URL manifest. Raises ValueError with a clear message on failure."""
    missing_top = MANIFEST_REQUIRED_KEYS - set(manifest.keys())
    if missing_top:
        raise ValueError(
            f"Manifest '{manifest_path}' is missing top-level keys: {sorted(missing_top)}"
        )

    if not isinstance(manifest["documents"], list) or len(manifest["documents"]) == 0:
        raise ValueError(
            f"Manifest '{manifest_path}': 'documents' must be a non-empty list"
        )

    errors = []
    for i, doc in enumerate(manifest["documents"]):
        missing = DOC_REQUIRED_KEYS - set(doc.keys())
        if missing:
            errors.append(f"  doc[{i}] id={doc.get('id', '?')}: missing keys {sorted(missing)}")
        if doc.get("type") not in DOC_VALID_TYPES:
            errors.append(
                f"  doc[{i}] id={doc.get('id', '?')}: 'type' must be one of {DOC_VALID_TYPES}, got {doc.get('type')!r}"
            )
        if doc.get("url") and not doc["url"].startswith("http"):
            errors.append(
                f"  doc[{i}] id={doc.get('id', '?')}: 'url' must start with http/https"
            )

    if errors:
        raise ValueError(
            f"Manifest '{manifest_path}' has {len(errors)} invalid document entries:\n"
            + "\n".join(errors)
        )


# ---------------------------------------------------------------------------
# Generalised group index writer
# ---------------------------------------------------------------------------

def write_group_index(base: Path, manifest: dict, results: list) -> None:
    """
    Write a GROUP-INDEX.md for any group manifest.
    The index is placed at the first folder referenced by the manifest's documents,
    or at the base root if no folder can be inferred.
    """
    docs = manifest["documents"]
    group_id = manifest.get("group", "?")
    group_title = manifest.get("title", "Unknown Group")
    status_map = {r["id"]: r["status"] for r in results}

    # Determine index output folder: use the most common top-level folder prefix
    from collections import Counter
    top_folders = [doc["folder"].split("/")[0] for doc in docs]
    most_common_folder = Counter(top_folders).most_common(1)[0][0] if top_folders else ""
    idx_dir = base / most_common_folder if most_common_folder else base
    idx_dir.mkdir(parents=True, exist_ok=True)
    idx_path = idx_dir / f"GROUP{group_id}-INDEX.md"

    lines = [
        f"# Group {group_id} — {group_title}: Document Index\n",
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d')}  ",
        f"**Total documents:** {len(docs)}  ",
        "",
        "---",
        "",
        f"This index covers all reference documents for Group {group_id} of the Payments Knowledge Graph.",
        "Documents are stored in the relevant scheme/instrument sub-folders.",
        "",
    ]

    # Group by tier if present, otherwise list flat
    tier_groups: dict = {}
    for doc in docs:
        tier = doc.get("tier", "general")
        tier_groups.setdefault(tier, []).append(doc)

    for tier, tier_docs in sorted(tier_groups.items()):
        # Use GROUP1_TIERS labels if available, otherwise use the raw tier name
        tier_label = GROUP1_TIERS.get(tier, tier.replace("-", " ").title())
        lines.append(f"## {tier_label}\n")
        for doc in tier_docs:
            st = status_map.get(doc["id"], "unknown")
            icon = "✅" if ("ok" in st or "skipped" in st) else "❌"
            lines.append(f"- {icon} **{doc['id']}** — [{doc['label']}]({doc['url']})")
            lines.append(f"  - Folder: `{doc['folder']}/`")
            lines.append(f"  - File: `{doc['filename']}.md`")
            lines.append(f"  - Status: {st}")
        lines.append("")

    idx_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  Group {group_id} index written → {idx_path}")


# ---------------------------------------------------------------------------
# Root README
# ---------------------------------------------------------------------------

ROOT_README = """\
# Payments Knowledge Base

> A structured, machine-readable reference library for payment systems, schemes,
> regulations, and standards across global markets.

Generated by `build_payments_kb.py` · {date}

---

## Purpose

This knowledge base serves as a research corpus for:
- Deep-dive analysis of payment rails and scheme rules
- Product requirement development for payment products
- Regulatory research and compliance mapping
- Cross-country comparison of clearing and settlement models

---

## Structure

The repository is organised into 16 thematic groups, each sub-divided by
country/region and document tier.

| Folder | Group | Description |
|--------|-------|-------------|
| `01-instruments/` | G1 | Retail Low-Value Payments (ACH/batch) |
| `02-schemes/` | — | Country-level scheme rulebooks |
| `03-messaging-standards/` | — | ISO 20022, MT, ISO 8583 |
| `04-open-finance/` | — | PSD2/3, Open Banking APIs |
| `05-compliance-aml/` | — | AML, KYC, sanctions, FATF |
| `06-fx-crossborder/` | — | FX, SWIFT gpi, remittances |
| `07-architecture-tech/` | — | RTGS infrastructure, API design |
| `08-regulatory/` | — | BIS CPMI, MAS, CBUAE, SAMA, Fed |
| `09-vendor-platforms/` | — | SWIFT, Visa/MC, Stripe, processors |
| `10-rtp-instant/` | G2 | Faster / Real-Time Payments |
| `11-high-value-rtgs/` | G3 | High-Value / Wholesale Payments |
| `12-cards/` | G4 | Cards and ISO 8583 |
| `13-cbdc/` | — | Central Bank Digital Currencies |
| `14-financial-inclusion/` | — | Financial inclusion, mobile money |
| `15-schemes-emerging/` | — | Emerging market payment schemes |
| `16-iso20022-adoption/` | — | ISO 20022 adoption and migration |

---

## Knowledge Graph Groups

| # | Group Title | Status |
|---|-------------|--------|
| G1 | Retail Low-Value Payments (ACH/Batch) | ✅ Downloaded |
| G2 | Faster / Real-Time Payments | ⏳ Pending PDF |
| G3 | High-Value / Wholesale (RTGS/HVPS) | ⏳ Pending PDF |
| G4 | Card Networks | ⏳ Pending PDF |
| G5 | ISO 20022 Messaging Standard | ⏳ Pending PDF |
| G6 | SWIFT and Correspondent Banking | ⏳ Pending PDF |
| G7 | Open Banking / PSD2 / Open Finance | ⏳ Pending PDF |
| G8 | Compliance: AML/KYC/Sanctions | ⏳ Pending PDF |
| G9 | Central Bank Digital Currencies (CBDC) | ⏳ Pending PDF |
| G10 | Cross-Border / FX Payments | ⏳ Pending PDF |
| G11 | Payment Architecture and Technology | ⏳ Pending PDF |
| G12 | Regulatory Frameworks | ⏳ Pending PDF |
| G13 | Financial Inclusion / Mobile Money | ⏳ Pending PDF |
| G14 | Emerging Market Schemes | ⏳ Pending PDF |
| G15 | Vendor Platforms and Processors | ⏳ Pending PDF |
| G16 | Product Requirements / Use Cases | ⏳ Pending PDF |

---

## Document Markdown Format

Each `.md` file follows this structure:

```markdown
# [Document Title]

**Source:** [organisation/domain]
**URL:** [original URL]
**Version:** [extracted version or "Not specified"]
**Date:** [publication date or "Not specified"]
**Extracted:** [extraction date]

---

## Document Content
[Body text with original heading structure preserved]

## Extracted Tables
[All tables converted to markdown table format, all column headers and
row values preserved exactly]

## Diagrams and Flowcharts
[Each diagram rendered as a numbered sequence of steps.
Each actor/system labelled. Every decision point and its conditions captured.]

## System Architecture Components
[All components listed with their roles and what they interface with]
```

---

## Adding More Groups

When you receive a new group PDF:

1. Add the group's URL list as `groupN_urls.json` (same format as `group1_urls.json`)
2. Run the builder with the new manifest:
   ```bash
   python build_payments_kb.py --output ~/Documents/payments-kb --group-json groupN_urls.json
   ```
3. The script will download, convert, and index the new group's documents.

---

## Running the Builder

```bash
# First time
python build_payments_kb.py --output ~/Documents/payments-kb

# Re-run (skips already-downloaded files)
python build_payments_kb.py --output ~/Documents/payments-kb

# Force re-download all
python build_payments_kb.py --output ~/Documents/payments-kb --force

# Dry run (show what would be downloaded)
python build_payments_kb.py --output ~/Documents/payments-kb --dry-run
```

---

*Generated by Payments KB Builder — April 2026*
"""


def write_root_readme(base: Path) -> None:
    readme = base / "README.md"
    readme.write_text(ROOT_README.format(date=datetime.now().strftime("%Y-%m-%d")), encoding="utf-8")
    print(f"  Root README written → {readme}")


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def _download_with_retry(doc: dict, base: Path, retries: int = 2) -> dict:
    """Download and convert a document, retrying on failure."""
    for attempt in range(1, retries + 2):
        result = process_document(doc, base)
        if "failed" not in result["status"] or attempt > retries:
            return result
        wait = attempt * 2
        tqdm.write(f"     Retry {attempt}/{retries} in {wait}s...")
        time.sleep(wait)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Payments Knowledge Base Builder",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Examples:
              python build_payments_kb.py --output ~/Documents/payments-kb
              python build_payments_kb.py --output /tmp/payments-kb --dry-run
              python build_payments_kb.py --output ~/Documents/payments-kb --force
              python build_payments_kb.py --output ~/Documents/payments-kb --group-json group2_urls.json
              python build_payments_kb.py --output ~/Documents/payments-kb --retry 3
        """),
    )
    parser.add_argument(
        "--output", "-o",
        required=True,
        help="Target folder path on your local filesystem (will be created if it doesn't exist)",
    )
    parser.add_argument(
        "--force", "-f",
        action="store_true",
        help="Re-download and re-convert all files, even if they already exist",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be downloaded without actually downloading anything",
    )
    parser.add_argument(
        "--group-json",
        default=str(SCRIPT_DIR / "group1_urls.json"),
        help="Path to the group URL JSON manifest (default: group1_urls.json next to this script)",
    )
    parser.add_argument(
        "--retry",
        type=int,
        default=1,
        metavar="N",
        help="Number of retry attempts for failed downloads (default: 1)",
    )
    args = parser.parse_args()

    base = Path(args.output).expanduser().resolve()
    print(f"\n{'='*60}")
    print(f"  Payments Knowledge Base Builder")
    print(f"  Output: {base}")
    print(f"  Date:   {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"{'='*60}")

    # Step 1: Scaffold folders
    scaffold_folders(base)

    # Step 2: Write root README
    print("\n[2/5] Writing root README...")
    write_root_readme(base)

    # Step 3: Load and validate URL manifest
    print(f"\n[3/5] Loading document manifest from {args.group_json}...")
    manifest_path = Path(args.group_json)
    if not manifest_path.exists():
        print(f"  [ERROR] Manifest file not found: {manifest_path}")
        sys.exit(1)

    with open(manifest_path, encoding="utf-8") as f:
        try:
            manifest = json.load(f)
        except json.JSONDecodeError as e:
            print(f"  [ERROR] Invalid JSON in manifest: {e}")
            sys.exit(1)

    try:
        validate_manifest(manifest, args.group_json)
    except ValueError as e:
        print(f"  [ERROR] Manifest validation failed:\n{e}")
        sys.exit(1)

    docs = manifest["documents"]
    group_id = manifest.get("group", "?")
    group_title = manifest.get("title", "Unknown")
    print(f"  Found {len(docs)} documents in Group {group_id} — {group_title}")

    if args.dry_run:
        print("\n[DRY RUN] Documents that would be processed:\n")
        for doc in docs:
            target = base / doc["folder"] / f"{doc['filename']}.md"
            exists = "EXISTS" if target.exists() else "NEW"
            print(f"  [{exists}] {doc['id']:12s} {doc['label'][:55]}")
            print(f"             → {doc['folder']}/{doc['filename']}.md")
        print("\nDry run complete. No files were modified.")
        return

    if args.force:
        for doc in docs:
            for ext in [".pdf", ".html", ".md"]:
                fp = base / doc["folder"] / f"{doc['filename']}{ext}"
                if fp.exists():
                    fp.unlink()

    # Step 4: Download and convert (with retry)
    print(f"\n[4/5] Downloading and converting {len(docs)} documents")
    print(f"      (retry attempts per failed doc: {args.retry})\n")
    results = []
    for doc in tqdm(docs, desc="Documents", unit="doc"):
        tqdm.write(f"  → {doc['id']}: {doc['label'][:55]}")
        result = _download_with_retry(doc, base, retries=args.retry)
        tqdm.write(f"     Status: {result['status']}")
        results.append(result)
        time.sleep(0.3)

    # Step 5: Write group index (generalised — works for any group manifest)
    print(f"\n[5/5] Writing Group {group_id} index...")
    write_group_index(base, manifest, results)

    # Summary
    ok = sum(1 for r in results if "ok" in r["status"] or "skipped" in r["status"])
    failed = sum(1 for r in results if "failed" in r["status"])
    skipped = sum(1 for r in results if "skipped" in r["status"])

    print(f"\n{'='*60}")
    print(f"  Build complete!")
    print(f"  ✅ Success:  {ok - skipped} downloaded + converted")
    print(f"  ⏭  Skipped:  {skipped} already existed")
    print(f"  ❌ Failed:   {failed}")
    print(f"  📁 Output:   {base}")
    print(f"{'='*60}\n")

    if failed:
        print("Failed documents:")
        for r in results:
            if "failed" in r["status"]:
                print(f"  - {r['id']}: {r['label']}")
        print()


if __name__ == "__main__":
    main()
