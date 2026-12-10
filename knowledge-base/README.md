# Payments Knowledge Library

Curated, verified reference documents on payments — rails, standards, regulation, risk, operations and data — organised by the 16-group taxonomy in [`taxonomy.yaml`](../taxonomy.yaml). Built automatically from the source lists in [`url-lists/`](../url-lists/).

**510** catalogued documents · **30** available in full · **0** stale · **2** restricted (link only) · **478** missing · **1,408** retrieval chunks  
Last build: 2026-12-10 12:47 UTC

| Group | Title | Docs | Available | Missing |
|---|---|---|---|---|
| G01 | [Retail Low-Value Payments](G01-retail-low-value/README.md) | 35 | 30 | 3 |
| G02 | [Faster & Real-Time Payments](G02-faster-rtp/README.md) | 40 | 0 | 40 |
| G03 | [Wholesale & Large-Value Payment Systems (LVPS)](G03-wholesale-lvps/README.md) | 35 | 0 | 35 |
| G04 | [Card Payments](G04-card-payments/README.md) | 34 | 0 | 34 |
| G05 | [Cross-Border Payments](G05-cross-border/README.md) | 32 | 0 | 32 |
| G06 | [Trade Finance Payments](G06-trade-finance/README.md) | 34 | 0 | 34 |
| G07 | [Payment Messaging Standards](G07-messaging-standards/README.md) | 30 | 0 | 30 |
| G08 | [Digital & Emerging Payments](G08-digital-emerging/README.md) | 33 | 0 | 33 |
| G09 | [Open Banking & APIs](G09-open-banking-apis/README.md) | 30 | 0 | 30 |
| G10 | [Payment Risk, Fraud, Screening & Compliance](G10-risk-fraud-compliance/README.md) | 34 | 0 | 34 |
| G11 | [FMI Governance & Regulation](G11-fmi-governance/README.md) | 27 | 0 | 27 |
| G12 | [Payment Economics & Business Models](G12-payment-economics/README.md) | 29 | 0 | 29 |
| G13 | [Payment Technology Stack](G13-technology-stack/README.md) | 33 | 0 | 33 |
| G14 | [Payment Operations](G14-payment-operations/README.md) | 24 | 0 | 24 |
| G15 | [Payment User Experience & Channels](G15-ux-channels/README.md) | 31 | 0 | 31 |
| G16 | [Payments Data Platform, Analytics & Reporting](G16-data-analytics/README.md) | 29 | 0 | 29 |

## How to use

- **Browse:** open a group folder; each document is a Markdown file in `docs/` with its original PDF in `originals/`.
- **Search / RAG:** `_export/chunks/<GROUP>.jsonl` holds heading-aware chunks (~900 tokens) with full metadata (jurisdiction, regulator, tier, status, page numbers, source URL). Embed `context + "\n\n" + text` (document title and heading path, then the chunk).
- **Catalogue:** `_export/catalog.csv` / `catalog.json` list every document and its retrieval status.
- **Problems:** [`_reports/build-report.md`](_reports/build-report.md) lists documents that need attention.
- **Add a blocked document by hand:** save it as `_manual/<document-id>.pdf` (or `.html`) and push; the next build converts it.

Content belongs to the respective publishers and is reproduced for reference with attribution; licensed/paywalled sources are catalogued as links only.
