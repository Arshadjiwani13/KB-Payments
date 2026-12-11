# Payments Knowledge Base Builder — PRD v1.0

A Python script that downloads payment-system reference documents and converts them into a structured Markdown knowledge base across a canonical 16-group taxonomy.

Designed as a RAG context store for Claude Cowork, Dify + Pinecone, and direct Claude API usage.

---

## Quick Start

### 1. Install dependencies

```bash
cd payments-kb-builder
pip install -r requirements.txt
```

> **macOS note for PDF table extraction (optional):**
> ```bash
> brew install ghostscript
> pip install camelot-py[cv]
> ```
> Then uncomment the `camelot-py` line in `requirements.txt`. The script runs without it — tables are extracted via pdfminer instead.

### 2. Set your output path

Edit `config.yaml` and set `kb_root` to wherever you want the knowledge base:

```yaml
kb_root: "~/Documents/payments-kb"
```

### 3. Run the builder

```bash
python main.py --group G01
```

That's it. On first run, all 16 group folders are scaffolded. Group 1 documents are downloaded and converted to `.md`.

---

## Command Reference

```
python main.py [OPTIONS]

Options:
  --group, -g          Group to process: G01, G02, …, G16, or ALL (default: G01)
  --output, -o         KB root output directory (overrides config.yaml kb_root)
  --config             Path to a custom config.yaml
  --group-yaml         Path to a specific group YAML manifest
  --download-only      Only download, skip conversion phase
  --convert-only       Only convert (uses existing raw/ files, no network)
  --incremental        Skip already-downloaded files
  --dry-run            Preview what would happen without downloading or writing
```

### Examples

```bash
# Download and convert Group 1
python main.py --group G01

# Download only (no conversion)
python main.py --group G01 --download-only

# Convert already-downloaded files without re-downloading
python main.py --group G01 --convert-only

# Process all groups (only processes groups with a manifest in url-lists/)
python main.py --group ALL

# Incremental — skip already-downloaded files, add new ones
python main.py --group G01 --incremental

# Use a specific output folder
python main.py --group G01 --output ~/Dropbox/payments-kb

# Use a custom manifest file
python main.py --group G02 --group-yaml url-lists/group02.yaml

# Dry run — see what would happen
python main.py --group G01 --dry-run
```

---

## Output Structure

```
payments-kb/
├── G01-retail-low-value/
│   ├── raw/                         ← downloaded source files (PDFs, HTML)
│   └── md/
│       ├── g01-G1-wikipedia-...-converted.md
│       ├── g01-D2-epc-sdd-core-...-converted.md
│       ├── g01-D9-bis-cpmi-...-part1.md   ← auto-chunked if >80 pages
│       ├── g01-D9-bis-cpmi-...-part2.md
│       └── group-index.md                 ← per-group navigation index
├── G02-faster-rtp/
│   ├── raw/
│   └── md/
├── G03-swift-wire-hvps/
│   ├── raw/
│   └── md/
│   ... (G04 through G15 follow identical pattern)
├── G16-financial-inclusion/
│   ├── raw/
│   └── md/
├── _logs/
│   └── run-YYYYMMDD-HHMMSS.log      ← timestamped run log per session
├── _index/
│   └── master-index.md              ← auto-updated master navigation index
└── config.yaml                      ← operator config (copied here on first run)
```

---

## Markdown File Format

Every `.md` file starts with a YAML front-matter block:

```yaml
---
document_id: g01-D2
title: "EPC SDD Core 2025 Rulebook v1.0"
source: "European Payments Council"
source_url: "https://..."
version: "1.0"
effective_date: "5 October 2025"
download_date: "2026-04-06"
group: "G01 — Retail Low-Value Payments (ACH/BACS/NACH/GIRO)"
tier: "1A"
page_count: 87
chunk: 1           # only present for chunked documents
total_chunks: 2    # only present for chunked documents
status: "CONVERTED_OK"
tags: [EPC, SEPA, SDD, rulebook, g01]
---
```

Followed by:

- **Document Content** — full extracted body text, headings preserved
- **Extracted Tables** — all tables as GitHub-Flavored Markdown
- **Diagrams and Flowcharts** — numbered step sequences
- **System Architecture Components** — component + connection descriptions
- **Footnotes** — preserved as `> footnote:` blockquotes

---

## Adding Groups 2–16

1. Create a YAML manifest file in `url-lists/`:
   ```bash
   cp url-lists/group01.yaml url-lists/group02.yaml
   # Edit group02.yaml: change group, group_title, folder, and all document entries
   ```

2. Run with the new group:
   ```bash
   python main.py --group G02
   ```

The folder for G02 already exists from the first run. Documents slot straight in.

---

## YAML Manifest Schema

Each `url-lists/groupNN.yaml` file follows this schema:

```yaml
group: G01
group_title: "Retail Low-Value Payments (ACH / BACS / NACH / GIRO)"
folder: G01-retail-low-value

documents:
  - id: g01-001              # Unique ID: gNN-XXX
    label: "Document Title"
    source: "Source Organisation"
    tier: "1A"               # 0, 1A, 1B, 1C, 2, etc.
    url: "https://..."
    type: pdf                # pdf | html | redirect-page
    notes: "Optional notes"
```

---

## 16-Group Taxonomy

Folder names and titles as defined in `main.py` (the source of truth for the builder).

| Group | Folder | Title |
|-------|--------|-------|
| G01 | G01-retail-low-value | Retail Low-Value Payments |
| G02 | G02-faster-rtp | Faster & Real-Time Payments |
| G03 | G03-wholesale-lvps | Wholesale & Large-Value Payment Systems (LVPS) |
| G04 | G04-card-payments | Card Payments |
| G05 | G05-cross-border | Cross-Border Payments |
| G06 | G06-trade-finance | Trade Finance Payments |
| G07 | G07-messaging-standards | Payment Messaging Standards |
| G08 | G08-digital-emerging | Digital & Emerging Payments |
| G09 | G09-open-banking-apis | Open Banking & APIs |
| G10 | G10-risk-fraud-compliance | Payment Risk, Fraud, Screening & Compliance |
| G11 | G11-fmi-governance | FMI Governance & Regulation |
| G12 | G12-payment-economics | Payment Economics & Business Models |
| G13 | G13-technology-stack | Payment Technology Stack |
| G14 | G14-payment-operations | Payment Operations |
| G15 | G15-ux-channels | Payment User Experience & Channels |
| G16 | G16-data-analytics | Payments Data Platform, Analytics & Reporting |

-------|--------|-------|
| G01 | G01-retail-low-value | Retail Low-Value Payments (ACH/BACS/NACH/GIRO) |
| G02 | G02-faster-rtp | Faster & Real-Time Payments (RTP) |
| G03 | G03-swift-wire-hvps | SWIFT / Wire / HVPS |
| G04 | G04-cards-iso8583 | Cards & ISO 8583 |
| G05 | G05-cross-border-fx | Cross-Border & FX |
| G06 | G06-open-banking-finance | Open Banking & Open Finance |
| G07 | G07-messaging-standards | Payment Messaging Standards |
| G08 | G08-compliance-aml | Compliance, AML & Sanctions |
| G09 | G09-regulatory-frameworks | Regulatory Frameworks & Oversight |
| G10 | G10-scheme-rules-ops | Scheme Rules & Operational Procedures |
| G11 | G11-clearing-settlement | Clearing & Settlement |
| G12 | G12-fraud-risk | Fraud, Risk & Dispute Management |
| G13 | G13-architecture-tech | Payments Architecture & Technology |
| G14 | G14-cbdc-digital-assets | CBDC & Digital Assets |
| G15 | G15-vendor-platforms | Vendor Platforms & Ecosystem |
| G16 | G16-financial-inclusion | Financial Inclusion & Development |

---

## Paywalled / Restricted Documents

| Document | Status | Script Action |
|----------|--------|---------------|
| NACHA Operating Rules (nacha.org/rules) | PAYWALLED ($65–$99) | Skipped — Dev Guide (free) used instead |
| BACS Direct Debit/Credit Guide (bacs.co.uk) | Registration required | Attempted; logs `SKIPPED_AUTH` + creates stub `.md` |

For any document logged as `SKIPPED_AUTH`, a stub `.md` file is created with front-matter and the error reason, so the master index remains complete.

---

## Config Reference

Key settings in `config.yaml`:

| Setting | Default | Description |
|---------|---------|-------------|
| `kb_root` | `~/Documents/payments-kb` | Output folder root |
| `url_list_dir` | `url-lists` | Folder containing group YAML files |
| `download.retry_count` | `3` | Max retries per document |
| `download.timeout_seconds` | `30` | Per-request timeout |
| `download.respect_robots_txt` | `true` | Honour robots.txt |
| `conversion.chunk_size_pages` | `80` | Pages per chunk for large PDFs |
| `conversion.pdf_engine` | `pdfminer` | `pdfminer` or `pymupdf` |
| `run_mode.incremental` | `false` | Skip existing downloads |
| `run_mode.download_only` | `false` | Skip conversion phase |
| `run_mode.convert_only` | `false` | Skip download phase |

---

## Requirements

- Python 3.11+
- See `requirements.txt` for all packages
- Optional: ghostscript (for PDF table extraction via camelot)

---

## Using the KB as a Claude skill

The built knowledge base lives in `kb/` (the `md/` folders, each `group-index.md` and
`_index/master-index.md`; downloaded `raw/` files and `_logs/` are not committed). The skill at
`skill/payments-kb/SKILL.md` tells Claude how to find documents through the indexes and how to
cite them.

To publish a new build:

```bash
python main.py --group ALL --output ./kb   # or copy ~/Documents/payments-kb into ./kb
git add kb skill && git commit -m "KB build YYYY-MM-DD" && git push
```

**Claude Code (any repo):** say "use payments KB". Claude clones this public repo sparsely (indexes
first, then only the groups it needs) and follows `skill/payments-kb/SKILL.md`.

**claude.ai chats:** run `skill/build-claude-ai-zip.sh` (SKILL.md plus indexes and tier 0/1A
documents; `--tiers` and `--max-mb` adjust the size) and upload `dist/payments-kb.zip` as a custom
skill in claude.ai settings. Rebuild and re-upload when the KB changes.

This repository is public: commit only conversions of public sources, never personal or
employer-confidential material.
