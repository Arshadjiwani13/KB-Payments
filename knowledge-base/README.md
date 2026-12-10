# Payments Knowledge Library

Curated, verified reference documents on payments — rails, standards, regulation, risk, operations and data — organised by the 21-group taxonomy in [`taxonomy.yaml`](../taxonomy.yaml). Built automatically from the source lists in [`url-lists/`](../url-lists/).

**620** catalogued documents · **395** available in full · **0** stale · **10** restricted (link only) · **215** missing · **13,083** retrieval chunks  
Last build: 2026-12-10 13:53 UTC

| Group | Title | Docs | Available | Missing |
|---|---|---|---|---|
| G01 | [Retail Low-Value Payments](G01-retail-low-value/README.md) | 34 | 29 | 3 |
| G02 | [Faster & Real-Time Payments](G02-faster-rtp/README.md) | 34 | 30 | 4 |
| G03 | [Wholesale & Large-Value Payment Systems (LVPS)](G03-wholesale-lvps/README.md) | 33 | 32 | 1 |
| G04 | [Card Payments](G04-card-payments/README.md) | 32 | 24 | 5 |
| G05 | [Cross-Border Payments](G05-cross-border/README.md) | 27 | 24 | 3 |
| G06 | [Trade Finance Payments](G06-trade-finance/README.md) | 34 | 28 | 2 |
| G07 | [Payment Messaging Standards](G07-messaging-standards/README.md) | 27 | 24 | 3 |
| G08 | [Digital & Emerging Payments](G08-digital-emerging/README.md) | 33 | 31 | 2 |
| G09 | [Open Banking & APIs](G09-open-banking-apis/README.md) | 30 | 30 | 0 |
| G10 | [Payment Risk, Fraud, Screening & Compliance](G10-risk-fraud-compliance/README.md) | 33 | 22 | 11 |
| G11 | [FMI Governance & Regulation](G11-fmi-governance/README.md) | 26 | 25 | 1 |
| G12 | [Payment Economics & Business Models](G12-payment-economics/README.md) | 28 | 25 | 3 |
| G13 | [Payment Technology Stack](G13-technology-stack/README.md) | 26 | 20 | 5 |
| G14 | [Payment Operations](G14-payment-operations/README.md) | 12 | 10 | 2 |
| G15 | [Payment User Experience & Channels](G15-ux-channels/README.md) | 23 | 18 | 5 |
| G16 | [Payments Data Platform, Analytics & Reporting](G16-data-analytics/README.md) | 25 | 23 | 2 |
| G17 | [Payments Licensing, Safeguarding, Conduct & Consumer Protection](G17-licensing-conduct/README.md) | 36 | 0 | 36 |
| G18 | [Operational Resilience, Technology & Third-Party Risk](G18-operational-resilience/README.md) | 32 | 0 | 32 |
| G19 | [Merchant Acquiring, Checkout Performance & Payment Orchestration](G19-acquiring-performance/README.md) | 35 | 0 | 35 |
| G20 | [AI in Payments & Agentic Commerce](G20-ai-agentic-payments/README.md) | 35 | 0 | 35 |
| G21 | [Payments Strategy, Market Intelligence & Product Craft](G21-strategy-market-intelligence/README.md) | 25 | 0 | 25 |

## How to use

- **Browse:** open a group folder; each document is a Markdown file in `docs/` with its original PDF in `originals/`.
- **Search / RAG:** `_export/chunks/<GROUP>.jsonl` holds heading-aware chunks (~900 tokens) with full metadata (jurisdiction, regulator, tier, status, page numbers, source URL). Embed `context + "\n\n" + text` (document title and heading path, then the chunk).
- **Catalogue:** `_export/catalog.csv` / `catalog.json` list every document and its retrieval status.
- **Problems:** [`_reports/build-report.md`](_reports/build-report.md) lists documents that need attention.
- **Add a blocked document by hand:** save it as `_manual/<document-id>.pdf` (or `.html`) and push; the next build converts it.

Content belongs to the respective publishers and is reproduced for reference with attribution; licensed/paywalled sources are catalogued as links only.
