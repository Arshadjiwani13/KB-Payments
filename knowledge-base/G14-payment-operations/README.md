# G14 — Payment Operations

**Scope:** STP, SWIFT gpi, UETR, investigations, nostro recon, mandate ops

**Sub-topics:** STP · enrichment · repair · prioritisation · SWIFT gpi · UETR lifecycle · recalls/returns · investigations · camt.110/111 · nostro/VAM recon · statement recon · mandate ops · future-dated queue · payment activity tracking · inquiry service · copy archive service · account posting · bank internal/interim/final cutoffs

Documents: **12** · available **0** · stale **0** · restricted (link only) **0** · missing **12**  
Source list: [`url-lists/group14.yaml`](../../url-lists/group14.yaml) · last reviewed 2026-12-10

| ID | Document | Publisher | Juris. | Type | Tier | Status | Date | Library | Original |
|---|---|---|---|---|---|---|---|---|---|
| `g14-001` | Wikipedia — Straight-through processing | Wikipedia | GLOBAL | overview | 0 | reference |  | ⏳ |  |
| `g14-003` | Swift — ISO 20022 exceptions and investigations FAQ (Case Orchestrator, camt.110/111, Stop and Recall) | Society for Worldwide Interbank Financial Telecommunication (Swift) | GLOBAL | guideline | 1A | in-force | 2026-11 | ⏳ |  |
| `g14-007` | Federal Reserve Banks — Operating Circular 8: Funds Transfers through the FedNow Service (effective Jan 2027) | Federal Reserve Banks | US | rulebook | 1A | in-force | 2027-01-04 | ⏳ |  |
| `g14-011` | EPC — Guidance on reason codes for SCT Inst R-transactions (EPC059-18 v7.1, 2026) | European Payments Council | EU | guideline | 1A | in-force | 2026-09-30 | ⏳ |  |
| `g14-016` | CPMI — Developments in retail fast payments and implications for RTGS systems (2021) | Bank for International Settlements — CPMI | GLOBAL | report | 1B | reference | 2021-12 | ⏳ |  |
| `g14-018` | CPMI — Correspondent banking chartpack (May 2023 data update) | Bank for International Settlements — CPMI | GLOBAL | statistics | 2 | reference | 2023-05 | ⏳ |  |
| `g14-019` | FSB — Correspondent Banking Data Report: Update (November 2018) | Financial Stability Board | GLOBAL | statistics | 2 | reference | 2018-11-16 | ⏳ |  |
| `g14-020` | MAS — Circular on Financial Institution Incident Reporting (MAS/TCRS/2025/08) | Monetary Authority of Singapore | SG | guideline | 1C | in-force | 2026-02-01 | ⏳ |  |
| `g14-021` | MAS — Instructions on Financial Institutions Incident Notification and Reporting to MAS | Monetary Authority of Singapore | SG | guideline | 1C | in-force |  | ⏳ |  |
| `g14-022` | ESAs — Final report on RTS and ITS on major ICT-related incident reporting under DORA (JC 2024 33) | European Supervisory Authorities (EBA, EIOPA, ESMA) — Joint Committee | EU | standard | 1C | in-force | 2024-07-17 | ⏳ |  |
| `g14-023` | ESAs — 2025 Report on major ICT-related incidents (JC 2026 16) | European Supervisory Authorities (EBA, EIOPA, ESMA) — Joint Committee | EU | statistics | 2 | reference | 2026-06-03 | ⏳ |  |
| `g14-024` | RBI — Harmonisation of Turn Around Time and customer compensation for failed transactions (2019) | Reserve Bank of India | IN | regulation | 1C | in-force | 2019-10-15 | ⏳ |  |

## Also relevant — stored in other groups

Each document is stored once; these live in another group but cover this group's topics.

| ID | Document | Stored in | Juris. | Type | Library |
|---|---|---|---|---|---|
| `g01-010` | [EPC — Guidance on Reason Codes for SCT R-transactions (EPC135-18 v6.1, 2026)](../G01-retail-low-value/docs/g01-010-epc-guidance-on-reason-codes-for-sct-r-transactions-epc135-1.md) | G01 | EU | guideline | ✅ |
| `g01-011` | [EPC — Guidance on Reason Codes for SDD R-transactions (EPC173-14 v8.1, 2026)](../G01-retail-low-value/docs/g01-011-epc-guidance-on-reason-codes-for-sdd-r-transactions-epc173-1.md) | G01 | EU | guideline | ✅ |
| `g01-018` | [AusPayNet — BECS Procedures v E072 (Direct Entry)](../G01-retail-low-value/docs/g01-018-auspaynet-becs-procedures-v-e072-direct-entry.md) | G01 | AU | rulebook | ✅ |
| `g01-023` | [Payments Canada — ISO 20022 AFT Usage Guidelines Part C: Payment Return](../G01-retail-low-value/docs/g01-023-payments-canada-iso-20022-aft-usage-guidelines-part-c-paymen.md) | G01 | CA | specification | ✅ |
| `g01-025` | [Bacs — AUDDIS (Automated Direct Debit Instruction Service) Service Guide (v1.1, 2021)](../G01-retail-low-value/docs/g01-025-bacs-auddis-automated-direct-debit-instruction-service-servi.md) | G01 | GB | guideline | ✅ |
| `g02-002` | [BIS CPMI — Fast payments: Enhancing the speed and availability of retail payments (Nov 2016)](https://www.bis.org/publications/fast-payments-enhancing-speed-and-availability-retail-payments_1.pdf) | G02 | GLOBAL | report | 🔗 source link |
| `g02-010` | [Federal Reserve — FedNow Service Operating Procedures v3.7 (Oct 2026)](https://www.frbservices.org/wp-content/uploads/101326-fednow-service-operating-procedures.pdf) | G02 | US | guideline | 🔗 source link |
| `g02-017` | [The Clearing House — RTP Prefunded Settlement Model and Reconciliation for Funding Participants (2020)](https://www.theclearinghouse.org/-/media/New/TCH/Documents/Payment-Systems/RTP_Settlement_Model_and_Reconciliation_for_Funding_Participants_November_2020.pdf) | G02 | US | guideline | 🔗 source link |
| `g02-030` | [NPCI — UPI operating circulars (index page)](https://www.npci.org.in/what-we-do/upi/circular) | G02 | IN | rulebook | 🔗 source link |
| `g03-005` | [BCBS — Monitoring tools for intraday liquidity management (bcbs248, 2013)](https://www.bis.org/publications/201304-standards-monitoring-tools-intraday-liquidity-management.pdf) | G03 | GLOBAL | standard | 🔗 source link |
| `g03-006` | [CPMI — Extending and aligning payment system operating hours for cross-border payments: final report (2022)](https://www.bis.org/publications/extending-and-aligning-payment-system-operating-hours-cross-border-payments-0.pdf) | G03 | GLOBAL | report | 🔗 source link |
| `g03-007` | [CPMI — Operational and technical considerations for extending RTGS operating hours: analytical framework (2023)](https://www.bis.org/publications/operational-and-technical-considerations-extending-and-aligning-payment-system-operating-hours-cross-border-payments.pdf) | G03 | GLOBAL | framework | 🔗 source link |
| `g03-011` | [Federal Reserve — Operating Circular 6: Funds Transfers through the Fedwire Funds Service (Jan 2026)](https://www.frbservices.org/wp-content/uploads/010526-operating-circular-6.pdf) | G03 | US | rulebook | 🔗 source link |
| `g04-013` | [Visa — Visa Core Rules and Visa Product and Service Rules (October 2026)](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf) | G04 | GLOBAL | rulebook | 🔗 source link |
| `g04-014` | [Visa — Dispute Management Guide for Merchants](https://usa.visa.com/dam/VCOM/global/support-legal/documents/merchants-dispute-management-guidelines.pdf) | G04 | GLOBAL | guideline | 🔗 source link |
| `g04-016` | [Mastercard — Chargeback Guide](https://www.mastercard.us/content/dam/public/mastercardcom/na/global-site/documents/chargeback-guide.pdf) | G04 | GLOBAL | rulebook | 🔗 source link |
| `g04-023` | [SAMA Rulebook — mada Operating Rules: update on refunds](https://rulebook.sama.gov.sa/en/node/8849) | G04 | SA | rulebook | 🔗 source link |
| `g05-011` | [CPMI — Correspondent banking: final report (2016)](https://www.bis.org/publications/correspondent-banking-final-report.pdf) | G05 | GLOBAL | report | 🔗 source link |
| `g05-016` | [Swift — Swift gpi (global payments innovation)](https://www.swift.com/our-solutions/swift-gpi) | G05 | GLOBAL | overview | 🔗 source link |
| `g07-003` | [ISO 20022 Registration Authority — ISO 20022 Message Definitions (catalogue: pain, pacs, camt, head)](https://www.iso20022.org/iso-20022-message-definitions) | G07 | GLOBAL | standard | 🔗 source link |
| `g07-004` | [BIS CPMI — Harmonised ISO 20022 data requirements for enhancing cross-border payments: updated report (Feb 2026)](https://www.bis.org/publications/harmonised-iso-20022-data-requirements-enhancing-cross-border-payments-updated-report.pdf) | G07 | GLOBAL | standard | 🔗 source link |
| `g11-018` | [Federal Reserve — Policy on Payment System Risk (as amended July 2023)](https://www.federalreserve.gov/paymentsystems/files/psr_policy.pdf) | G11 | US | framework | 🔗 source link |
| `g13-008` | [EU — Regulation (EU) 2022/2554 on digital operational resilience (DORA)](https://eur-lex.europa.eu/eli/reg/2022/2554/oj/eng) | G13 | EU | regulation | 🔗 source link |
| `g13-012` | [MAS — Notice FSM-N05 on Technology Risk Management (banks, 2024)](https://www.mas.gov.sg/-/media/mas-media-library/regulation/notices/trpd/notice-fsm-n05/mas-notice-fsm-n05.pdf) | G13 | SG | regulation | 🔗 source link |
| `g13-015` | [MAS — Guidelines on Business Continuity Management (June 2022)](https://www.mas.gov.sg/-/media/mas/regulations-and-financial-stability/regulatory-and-supervisory-framework/risk-management/bcm-guidelines/guidelines-on-bcm-june-2022.pdf) | G13 | SG | guideline | 🔗 source link |
| `g15-008` | [Swift / CGI-MP — Common Global Implementation Market Practice (ISO 20022 corporate-to-bank)](https://www.swift.com/standards/market-practice/common-global-implementation) | G15 | GLOBAL | specification | 🔗 source link |

_Generated 2026-12-10 12:56 UTC by `python main.py build`._
