# G19 — Merchant Acquiring, Checkout Performance & Payment Orchestration

**Scope:** authorization rates, decline codes, network tokens, payment orchestration, payouts, refunds, disputes

**Sub-topics:** authorization vs checkout conversion · decline reason codes & retries · issuer/BIN segmentation · smart routing & orchestration · network tokenization uplift · account updater · merchant onboarding & underwriting · reserves & payout deductions · settlement & payout timing · refunds & reversals · chargeback/dispute rules · fraud vs false declines · processor SLAs · idempotent payment APIs & safe retries · payment status models

Documents: **35** · available **0** · stale **0** · restricted (link only) **0** · missing **35**  
Source list: [`url-lists/group19.yaml`](../../url-lists/group19.yaml) · last reviewed 2026-12-10

| ID | Document | Publisher | Juris. | Type | Tier | Status | Date | Library | Original |
|---|---|---|---|---|---|---|---|---|---|
| `g19-001` | Visa — Updates to Rules for Declined Transaction Resubmission and Use of Authorization Response Codes (AI10325, 2020; effective Apr 2021) | Visa Inc. | GLOBAL | rulebook | 1A | in-force | 2021-04-17 | ⏳ |  |
| `g19-002` | PayPal Business Resource Center — How to avoid excessive retries penalties (Visa and Mastercard retry programs) | PayPal | GLOBAL | guideline | 1B | reference |  | ⏳ |  |
| `g19-003` | Braintree (PayPal) — Merchant Advice Codes reference (Mastercard MAC 01–30, Visa retry advice) | PayPal Braintree | GLOBAL | specification | 1B | reference |  | ⏳ |  |
| `g19-004` | Mastercard — Transaction Processing Rules (incl. authorization reattempt and MAC rules) | Mastercard | GLOBAL | rulebook | 1A | in-force |  | ⏳ |  |
| `g19-005` | Mastercard — Security Rules and Procedures: Merchant Edition (Feb 2025) | Mastercard | GLOBAL | rulebook | 1A | in-force | 2025-02-11 | ⏳ |  |
| `g19-006` | Visa — Visa Acceptance Risk Standards / Visa Ecosystem Risk Programs Guide (Oct 2024) | Visa Inc. | GLOBAL | standard | 1A | in-force | 2024-10 | ⏳ |  |
| `g19-007` | Visa — Visa Integrity Risk Program (VIRP) guide (Apr 2023) | Visa Inc. | GLOBAL | guideline | 1A | in-force | 2023-04-06 | ⏳ |  |
| `g19-008` | Visa — Visa Acquirer Monitoring Program (VAMP) overview fact sheet (2025) | Visa Inc. | GLOBAL | overview | 1A | in-force | 2025-04 | ⏳ |  |
| `g19-010` | RBI — Tokenisation – Card Transactions: Permitting Card-on-File Tokenisation (CoFT) Services (Sep 2021) | Reserve Bank of India | IN | regulation | 1C | in-force | 2021-09-07 | ⏳ |  |
| `g19-011` | Visa — Visa Token Service (VTS) product page | Visa Inc. | GLOBAL | overview | 1B | reference |  | ⏳ |  |
| `g19-012` | Visa Developer — Visa Account Updater (VAU) documentation | Visa Inc. | GLOBAL | specification | 1B | reference |  | ⏳ |  |
| `g19-013` | Adyen Docs — Network tokenization | Adyen | GLOBAL | specification | 1B | reference |  | ⏳ |  |
| `g19-014` | Stripe — Understanding the benefits of network tokens (guide) | Stripe | GLOBAL | overview | 2 | reference |  | ⏳ |  |
| `g19-015` | Stripe Docs — Declines (issuer, blocked and invalid declines; retry guidance) | Stripe | GLOBAL | guideline | 1B | reference |  | ⏳ |  |
| `g19-016` | Stripe Docs — Stripe decline codes | Stripe | GLOBAL | specification | 1B | reference |  | ⏳ |  |
| `g19-017` | Adyen Docs — Refusal reasons | Adyen | GLOBAL | specification | 1B | reference |  | ⏳ |  |
| `g19-018` | Checkout.com Docs — API response codes | Checkout.com | GLOBAL | specification | 1B | reference |  | ⏳ |  |
| `g19-019` | Stripe — Optimizing authorization rates: how to reduce network declines (guide) | Stripe | GLOBAL | guideline | 2 | reference |  | ⏳ |  |
| `g19-020` | Checkout.com Docs — Boost acceptance rates | Checkout.com | GLOBAL | guideline | 1B | reference |  | ⏳ |  |
| `g19-021` | Adyen Docs — Adyen Uplift (Protect, Tokenize, Authenticate, Optimize, Personalize) | Adyen | GLOBAL | overview | 1B | reference | 2026 | ⏳ |  |
| `g19-022` | Stripe Docs — Orchestration (multi-processor routing and retries) | Stripe | GLOBAL | specification | 1B | reference | 2025 | ⏳ |  |
| `g19-023` | IETF HTTPAPI WG — The Idempotency-Key HTTP Header Field (draft-ietf-httpapi-idempotency-key-header-09) | Internet Engineering Task Force | GLOBAL | specification | 1A | consultation |  | ⏳ |  |
| `g19-024` | Stripe API Reference — Idempotent requests | Stripe | GLOBAL | specification | 1B | reference |  | ⏳ |  |
| `g19-025` | Adyen Docs — API idempotency | Adyen | GLOBAL | specification | 1B | reference |  | ⏳ |  |
| `g19-026` | Stripe Docs — How PaymentIntents and SetupIntents work (payment status lifecycle) | Stripe | GLOBAL | specification | 1B | reference |  | ⏳ |  |
| `g19-027` | Adyen Docs — Result codes | Adyen | GLOBAL | specification | 1B | reference |  | ⏳ |  |
| `g19-028` | Stripe Docs — Refund and cancel payments | Stripe | GLOBAL | guideline | 1B | reference |  | ⏳ |  |
| `g19-029` | Adyen Docs — Reversal (cancel or refund) | Adyen | GLOBAL | guideline | 1B | reference |  | ⏳ |  |
| `g19-030` | Stripe Docs — Disputes (merchant dispute lifecycle and evidence) | Stripe | GLOBAL | guideline | 1B | reference |  | ⏳ |  |
| `g19-031` | Stripe Docs — 3D Secure authentication (frictionless vs challenge, liability shift) | Stripe | GLOBAL | guideline | 1B | reference |  | ⏳ |  |
| `g19-032` | Stripe Docs — Required verification information (Connect KYC/KYB by country) | Stripe | GLOBAL | guideline | 1B | reference |  | ⏳ |  |
| `g19-033` | Stripe Docs — Set reserves on your connected accounts | Stripe | GLOBAL | guideline | 1B | reference |  | ⏳ |  |
| `g19-034` | Stripe Docs — Receive payouts (payout schedules and timing) | Stripe | GLOBAL | guideline | 1B | reference |  | ⏳ |  |
| `g19-035` | Visa Acceptance Solutions & MRC — 2026 Global eCommerce Payments & Fraud Report | Visa Acceptance Solutions / Merchant Risk Council | GLOBAL | report | 2 | reference | 2026 | ⏳ |  |
| `g19-036` | Visa Consulting & Analytics — Helping to maximize merchant success through authorization and fraud prevention | Visa Inc. | GLOBAL | report | 2 | reference |  | ⏳ |  |

## Also relevant — stored in other groups

Each document is stored once; these live in another group but cover this group's topics.

| ID | Document | Stored in | Juris. | Type | Library |
|---|---|---|---|---|---|
| `g04-006` | [EMVCo — EMV 3-D Secure specifications overview](../G04-card-payments/docs/g04-006-emvco-emv-3-d-secure-specifications-overview.md) | G04 | GLOBAL | specification | ✅ |
| `g04-007` | [EMVCo — EMV 3-D Secure Whitepaper v2](../G04-card-payments/docs/g04-007-emvco-emv-3-d-secure-whitepaper-v2.md) | G04 | GLOBAL | guideline | ✅ |
| `g04-008` | [EMVCo — EMV Payment Tokenisation overview](../G04-card-payments/docs/g04-008-emvco-emv-payment-tokenisation-overview.md) | G04 | GLOBAL | specification | ✅ |
| `g04-014` | [Visa — Dispute Management Guide for Merchants](../G04-card-payments/docs/g04-014-visa-dispute-management-guide-for-merchants.md) | G04 | GLOBAL | guideline | ✅ |
| `g04-016` | [Mastercard — Chargeback Guide](../G04-card-payments/docs/g04-016-mastercard-chargeback-guide.md) | G04 | GLOBAL | rulebook | 🔗 source link |
| `g04-027` | [MAS — Written reply on credit card fraud liability and dispute resolution (Feb 2026)](../G04-card-payments/docs/g04-027-mas-written-reply-on-credit-card-fraud-liability-and-dispute.md) | G04 | SG | overview | ✅ |
| `g17-026` | [RBI — Master Direction on Regulation of Payment Aggregators (Sep 2025, updated 11 Nov 2026)](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12896) | G17 | IN | regulation | 🔗 source link |
| `g21-005` | [Adyen — 2025 Annual Report & Consolidated Financial Statements (Mar 2026)](https://brand.adyen.com/api/asset/eyJjbGllbnRJZCI6bnVsbCwiaWQiOjEyMjMwOCwidGltZXN0YW1wIjoxNzc1NTY0MjQ0LCJ2ZXJzaW9uIjoxNzcyNjkwMjA3fQ:adyen:DEcCEo4XPo3eDfzj-fjMZ366g2pQkuoZMPARCHC5BoE/download) | G21 | EU | report | 🔗 source link |
| `g21-006` | [Adyen — H1 2026 Shareholder letter](https://brand.adyen.com/api/asset/eyJjbGllbnRJZCI6bnVsbCwiaWQiOjEzNjc2OSwidGltZXN0YW1wIjoxNzg2NjAzNzE2LCJ2ZXJzaW9uIjoxNzg2NjAzNzExfQ:adyen:XGlhBkieVPoOb5QUYl1kHKT87C66iBYXjr2Pk52kHIE/download) | G21 | EU | report | 🔗 source link |
| `g21-007` | [Stripe — 2025 annual letter (Feb 2026)](https://stripe.com/annual-updates/2025) | G21 | GLOBAL | report | 🔗 source link |
| `g21-011` | [PayPal — 2025 Annual Report and 2026 Proxy Statement (incl. Form 10-K)](https://pdf.dfcfw.com/pdf/H2_AN202604081821052155_1.pdf) | G21 | US | report | 🔗 source link |
| `g21-014` | [Network International — Annual Report and Accounts 2023 (last public annual report)](https://investors.networkinternational.ae/media/1552/net-ar23-270324-2200.pdf) | G21 | AE | report | 🔗 source link |

_Generated 2026-12-10 13:53 UTC by `python main.py build`._
