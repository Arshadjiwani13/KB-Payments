# KB-Payments — Payments Knowledge Library Builder

A curated, **verified** library of payments reference documents (scheme rulebooks, regulations,
standards, central-bank and BIS/CPMI publications) organised into a 21-group domain taxonomy,
**downloaded and stored in this GitHub repository** under [`knowledge-base/`](knowledge-base/).

- Every source is listed in a reviewed manifest in [`url-lists/`](url-lists/).
- A GitHub Action downloads each document, **checks it is the document the manifest claims**,
  converts it to Markdown (headings, tables and page numbers kept), stores the original PDF next to it,
  and commits the result. It re-runs weekly and only rewrites documents that changed.
- Output is browsable on GitHub and ready for search/RAG tools (chunked JSONL with full metadata).

## Repository layout

```
taxonomy.yaml            21-group taxonomy (single source of truth)
url-lists/groupNN.yaml   curated source list per group
config.yaml              builder settings
main.py                  command-line entry point
kb_builder/              the builder (fetch · verify · convert · chunk · index)
discover.py              optional web-search helper that proposes candidate sources
knowledge-base/          the library (generated, committed)
  README.md              library overview and status
  GNN-<name>/README.md   group index — one row per document
  GNN-<name>/docs/       one Markdown file per document (YAML front-matter)
  GNN-<name>/originals/  original PDFs
  _export/chunks/*.jsonl retrieval chunks (~900 tokens, heading-aware, with metadata)
  _export/catalog.csv    every document with retrieval status
  _reports/              build report (what needs attention)
  _manual/               drop files here that sites block from automated download
  _state/state.json      change-tracking state (ETag, hash, dates)
.github/workflows/       build-knowledge-base.yml (library) · ci.yml (tests)
reports/                 one-off review reports
legacy/                  superseded first-generation builder (kept for reference)
```

## The 21 groups

| ID | Group | Layer |
|---|---|---|
| G01 | Retail Low-Value Payments (ACH, SEPA SCT/SDD, Bacs, BECS, NACH, GIRO) | 1 · Rails & instruments |
| G02 | Faster & Real-Time Payments (UPI, FedNow, Pix, FPS, SCT Inst, PayNow, FAWRAN, Aani) | 1 |
| G03 | Wholesale & Large-Value Payment Systems (RTGS, Fedwire, CHAPS, T2, MEPS+, UAEFTS, SARIE) | 1 |
| G04 | Card Payments (EMV, 3DS, tokenisation, PCI DSS, schemes) | 1 |
| G05 | Cross-Border Payments (G20 roadmap, correspondent banking, Nexus, mBridge, CLS) | 1 |
| G06 | Trade Finance Payments (LCs, ICC rules, digital trade, TBML) | 1 |
| G07 | Payment Messaging Standards (ISO 20022, CBPR+, HVPS+, ISO 8583) | 2 · Standards, digital & open banking |
| G08 | Digital & Emerging Payments (CBDC, stablecoins, tokenisation, wallets, QR) | 2 |
| G09 | Open Banking & APIs (PSD2/PSD3, UK OB, Berlin Group, AA, CDR, UAE/SA open finance) | 2 |
| G10 | Payment Risk, Fraud, Screening & Compliance (FATF, sanctions, APP fraud) | 3 · Governance, risk & economics |
| G11 | FMI Governance & Regulation (PFMI, oversight, recovery) | 3 |
| G12 | Payment Economics & Business Models (interchange, pricing, remittance costs) | 3 |
| G13 | Payment Technology Stack (hubs, HSM, cloud, cyber, resilience) | 4 · Technology & operations |
| G14 | Payment Operations (STP, exceptions, returns, reconciliation, cut-offs) | 4 |
| G15 | Payment User Experience & Channels (SCA, corporate channels, consumer protection) | 5 · UX & channels |
| G16 | Payments Data, Analytics & Reporting (statistics, BCBS 239, regulatory data) | 6 · Data & reporting |
| G17 | Licensing, Safeguarding, Conduct & Consumer Protection (MAS PSA, CBUAE RPSCS/SVF, PSD3/PSR, UK PSRs/EMRs, RBI PA, Reg E, data protection) | 3 |
| G18 | Operational Resilience, Technology & Third-Party Risk (DORA, MAS TRM/BCM, outsourcing, incident reporting) | 4 |
| G19 | Merchant Acquiring, Checkout Performance & Orchestration (auth rates, declines, retries, routing, payouts, idempotency) | 5 |
| G20 | AI in Payments & Agentic Commerce (AP2, ACP, Visa/Mastercard agentic, MAS/EU AI rules) | 2 |
| G21 | Payments Strategy, Market Intelligence & Product Craft (industry & annual reports, statistics, product references) | 7 · Strategy & market intelligence |

Full scope and sub-topics: [`taxonomy.yaml`](taxonomy.yaml). G17–G21 were added to cover the topics in the
Harada maps (see [`docs/harada-coverage.md`](docs/harada-coverage.md)).

## How the library is built on GitHub

Workflow: [`.github/workflows/build-knowledge-base.yml`](.github/workflows/build-knowledge-base.yml)

| Trigger | What happens |
|---|---|
| Weekly (Mon 02:17 UTC) | Conditional re-check of every source; only changed documents are re-downloaded and committed |
| Push to `main` changing `url-lists/`, `kb_builder/`, `taxonomy.yaml`, `config.yaml` or `knowledge-base/_manual/` | Build runs and commits the result |
| **Actions → Build knowledge base → Run workflow** | On demand; choose groups (`G02 G05` or `ALL`) and optionally *force* a full rebuild |

The workflow needs **Settings → Actions → General → Workflow permissions → Read and write** so it can commit.

## Running locally

```bash
pip install -r requirements.txt
```

Optional but recommended: install Tesseract so scanned PDFs (image-only) are OCR'd into Markdown
(`sudo apt-get install tesseract-ocr` · `brew install tesseract`). The GitHub workflow installs it.

```bash
python main.py validate                     # check the source lists
```

```bash
python main.py build --group G02            # build one group (or omit --group for all)
```

Other commands: `build --dry-run`, `build --force`, `build --offline` (re-convert committed originals),
`check-links`, `export` (rebuild indexes/chunks), `discover --group G03` (web-search candidates into
`url-lists/candidates/` for review — never overwrites curated lists).

## Source list schema (`url-lists/groupNN.yaml`)

```yaml
group: G02
group_title: "Faster & Real-Time Payments"
folder: G02-faster-rtp
last_reviewed: "2026-12-10"
documents:
  - id: g02-001                  # unique, gNN-…
    label: "EPC — SEPA Instant Credit Transfer Rulebook 2025 v1.2"
    source: "European Payments Council"
    regulator: EPC
    jurisdiction: EU             # ISO country code, EU, GCC or GLOBAL
    doc_type: rulebook           # regulation | rulebook | guideline | standard | specification | framework | report | statistics | overview | glossary
    tier: "1A"                   # 0 context · 1A primary rules · 1B supporting · 1C country/regional · 2 research/statistics
    url: "https://…"             # direct PDF where possible
    alt_urls: []                 # optional mirrors tried in order if the main URL fails
    type: pdf                    # pdf | html
    expected_title: "SEPA Instant Credit Transfer"   # must appear in the document — guards against wrong/moved URLs
    effective_date: "2025-10"
    status: in-force             # in-force | superseded | consultation | reference
    licence: public              # public | restricted (paywalled/licensed: catalogued as a link only)
    access: open                 # open | blocked (site refuses bots; add file under knowledge-base/_manual/)
    also_in: [G05]               # other groups the document is relevant to (no duplicate entries)
    notes: "Why it matters"
```

## What the builder guarantees

- **Verified content** — a document whose text does not contain its `expected_title` is rejected as
  `TITLE_MISMATCH` instead of being filed under the wrong name.
- **Moved PDFs followed** — when a PDF URL now opens a landing page, the page's matching PDF link is fetched.
- **Polite and fast** — robots.txt honoured, one request per second per host, parallel across hosts,
  retries only for timeouts/429/5xx (404s fail immediately), `Retry-After` respected.
- **Incremental** — ETag/Last-Modified and SHA-256 tracking; unchanged documents cost one request and no commit.
- **Never loses content** — if a previously captured source later fails, the last good copy is kept and flagged *stale*.
- **Licensing** — `licence: restricted` sources (e.g. ICC rules, Nacha Operating Rules) are never downloaded;
  only their catalogue entry and link are stored. Publishers retain all rights in their documents.

## Requirements

Python 3.11+ · see [`requirements.txt`](requirements.txt). PyMuPDF / pymupdf4llm are AGPL-licensed.
