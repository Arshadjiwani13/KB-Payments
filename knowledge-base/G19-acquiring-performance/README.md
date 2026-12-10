# G19 — Merchant Acquiring, Checkout Performance & Payment Orchestration

**Scope:** authorization rates, decline codes, network tokens, payment orchestration, payouts, refunds, disputes

**Sub-topics:** authorization vs checkout conversion · decline reason codes & retries · issuer/BIN segmentation · smart routing & orchestration · network tokenization uplift · account updater · merchant onboarding & underwriting · reserves & payout deductions · settlement & payout timing · refunds & reversals · chargeback/dispute rules · fraud vs false declines · processor SLAs · idempotent payment APIs & safe retries · payment status models

Documents: **35** · available **32** · stale **0** · restricted (link only) **0** · missing **3**  
Source list: [`url-lists/group19.yaml`](../../url-lists/group19.yaml) · last reviewed 2026-12-10

| ID | Document | Publisher | Juris. | Type | Tier | Status | Date | Library | Original |
|---|---|---|---|---|---|---|---|---|---|
| `g19-001` | [Visa — Updates to Rules for Declined Transaction Resubmission and Use of Authorization Response Codes (AI10325, 2020; effective Apr 2021)](docs/g19-001-visa-updates-to-rules-for-declined-transaction-resubmission.md) | Visa Inc. | GLOBAL | rulebook | 1A | in-force | 2021-04-17 | ✅ | [PDF](originals/g19-001-visa-updates-to-rules-for-declined-transaction-resubmission.pdf) |
| `g19-002` | [PayPal Business Resource Center — How to avoid excessive retries penalties (Visa and Mastercard retry programs)](docs/g19-002-paypal-business-resource-center-how-to-avoid-excessive-retri.md) | PayPal | GLOBAL | guideline | 1B | reference |  | ✅ |  |
| `g19-003` | [Braintree (PayPal) — Merchant Advice Codes reference (Mastercard MAC 01–30, Visa retry advice)](docs/g19-003-braintree-paypal-merchant-advice-codes-reference-mastercard.md) | PayPal Braintree | GLOBAL | specification | 1B | reference |  | ✅ |  |
| `g19-004` | [Mastercard — Transaction Processing Rules (incl. authorization reattempt and MAC rules)](docs/g19-004-mastercard-transaction-processing-rules-incl-authorization-r.md) | Mastercard | GLOBAL | rulebook | 1A | in-force |  | ❌ BLOCKED |  |
| `g19-005` | [Mastercard — Security Rules and Procedures: Merchant Edition (Feb 2025)](docs/g19-005-mastercard-security-rules-and-procedures-merchant-edition-fe.md) | Mastercard | GLOBAL | rulebook | 1A | in-force | 2025-02-11 | ❌ BLOCKED |  |
| `g19-006` | [Visa — Visa Acceptance Risk Standards / Visa Ecosystem Risk Programs Guide (Oct 2024)](docs/g19-006-visa-visa-acceptance-risk-standards-visa-ecosystem-risk-prog.md) | Visa Inc. | GLOBAL | standard | 1A | in-force | 2024-10 | ✅ | [PDF](originals/g19-006-visa-visa-acceptance-risk-standards-visa-ecosystem-risk-prog.pdf) |
| `g19-007` | [Visa — Visa Integrity Risk Program (VIRP) guide (Apr 2023)](docs/g19-007-visa-visa-integrity-risk-program-virp-guide-apr-2023.md) | Visa Inc. | GLOBAL | guideline | 1A | in-force | 2023-04-06 | ✅ | [PDF](originals/g19-007-visa-visa-integrity-risk-program-virp-guide-apr-2023.pdf) |
| `g19-008` | [Visa — Visa Acquirer Monitoring Program (VAMP) overview fact sheet (2025)](docs/g19-008-visa-visa-acquirer-monitoring-program-vamp-overview-fact-she.md) | Visa Inc. | GLOBAL | overview | 1A | in-force | 2025-04 | ✅ | [PDF](originals/g19-008-visa-visa-acquirer-monitoring-program-vamp-overview-fact-she.pdf) |
| `g19-010` | [RBI — Tokenisation – Card Transactions: Permitting Card-on-File Tokenisation (CoFT) Services (Sep 2021)](docs/g19-010-rbi-tokenisation-card-transactions-permitting-card-on-file-t.md) | Reserve Bank of India | IN | regulation | 1C | in-force | 2021-09-07 | ❌ BLOCKED |  |
| `g19-011` | [Visa — Visa Token Service (VTS) product page](docs/g19-011-visa-visa-token-service-vts-product-page.md) | Visa Inc. | GLOBAL | overview | 1B | reference |  | ✅ |  |
| `g19-012` | [Visa Developer — Visa Account Updater (VAU) documentation](docs/g19-012-visa-developer-visa-account-updater-vau-documentation.md) | Visa Inc. | GLOBAL | specification | 1B | reference |  | ✅ |  |
| `g19-013` | [Adyen Docs — Network tokenization](docs/g19-013-adyen-docs-network-tokenization.md) | Adyen | GLOBAL | specification | 1B | reference |  | ✅ |  |
| `g19-014` | [Stripe — Understanding the benefits of network tokens (guide)](docs/g19-014-stripe-understanding-the-benefits-of-network-tokens-guide.md) | Stripe | GLOBAL | overview | 2 | reference |  | ✅ |  |
| `g19-015` | [Stripe Docs — Declines (issuer, blocked and invalid declines; retry guidance)](docs/g19-015-stripe-docs-declines-issuer-blocked-and-invalid-declines-ret.md) | Stripe | GLOBAL | guideline | 1B | reference |  | ✅ |  |
| `g19-016` | [Stripe Docs — Stripe decline codes](docs/g19-016-stripe-docs-stripe-decline-codes.md) | Stripe | GLOBAL | specification | 1B | reference |  | ✅ |  |
| `g19-017` | [Adyen Docs — Refusal reasons](docs/g19-017-adyen-docs-refusal-reasons.md) | Adyen | GLOBAL | specification | 1B | reference |  | ✅ |  |
| `g19-018` | [Checkout.com Docs — API response codes](docs/g19-018-checkoutcom-docs-api-response-codes.md) | Checkout.com | GLOBAL | specification | 1B | reference |  | ✅ |  |
| `g19-019` | [Stripe — Optimizing authorization rates: how to reduce network declines (guide)](docs/g19-019-stripe-optimizing-authorization-rates-how-to-reduce-network.md) | Stripe | GLOBAL | guideline | 2 | reference |  | ✅ |  |
| `g19-020` | [Checkout.com Docs — Boost acceptance rates](docs/g19-020-checkoutcom-docs-boost-acceptance-rates.md) | Checkout.com | GLOBAL | guideline | 1B | reference |  | ✅ |  |
| `g19-021` | [Adyen Docs — Adyen Uplift (Protect, Tokenize, Authenticate, Optimize, Personalize)](docs/g19-021-adyen-docs-adyen-uplift-protect-tokenize-authenticate-optimi.md) | Adyen | GLOBAL | overview | 1B | reference | 2026 | ✅ |  |
| `g19-022` | [Stripe Docs — Orchestration (multi-processor routing and retries)](docs/g19-022-stripe-docs-orchestration-multi-processor-routing-and-retrie.md) | Stripe | GLOBAL | specification | 1B | reference | 2025 | ✅ |  |
| `g19-023` | [IETF HTTPAPI WG — The Idempotency-Key HTTP Header Field (draft-ietf-httpapi-idempotency-key-header-09)](docs/g19-023-ietf-httpapi-wg-the-idempotency-key-http-header-field-draft.md) | Internet Engineering Task Force | GLOBAL | specification | 1A | consultation |  | ✅ |  |
| `g19-024` | [Stripe API Reference — Idempotent requests](docs/g19-024-stripe-api-reference-idempotent-requests.md) | Stripe | GLOBAL | specification | 1B | reference |  | ✅ |  |
| `g19-025` | [Adyen Docs — API idempotency](docs/g19-025-adyen-docs-api-idempotency.md) | Adyen | GLOBAL | specification | 1B | reference |  | ✅ |  |
| `g19-026` | [Stripe Docs — How PaymentIntents and SetupIntents work (payment status lifecycle)](docs/g19-026-stripe-docs-how-paymentintents-and-setupintents-work-payment.md) | Stripe | GLOBAL | specification | 1B | reference |  | ✅ |  |
| `g19-027` | [Adyen Docs — Result codes](docs/g19-027-adyen-docs-result-codes.md) | Adyen | GLOBAL | specification | 1B | reference |  | ✅ |  |
| `g19-028` | [Stripe Docs — Refund and cancel payments](docs/g19-028-stripe-docs-refund-and-cancel-payments.md) | Stripe | GLOBAL | guideline | 1B | reference |  | ✅ |  |
| `g19-029` | [Adyen Docs — Reversal (cancel or refund)](docs/g19-029-adyen-docs-reversal-cancel-or-refund.md) | Adyen | GLOBAL | guideline | 1B | reference |  | ✅ |  |
| `g19-030` | [Stripe Docs — Disputes (merchant dispute lifecycle and evidence)](docs/g19-030-stripe-docs-disputes-merchant-dispute-lifecycle-and-evidence.md) | Stripe | GLOBAL | guideline | 1B | reference |  | ✅ |  |
| `g19-031` | [Stripe Docs — 3D Secure authentication (frictionless vs challenge, liability shift)](docs/g19-031-stripe-docs-3d-secure-authentication-frictionless-vs-challen.md) | Stripe | GLOBAL | guideline | 1B | reference |  | ✅ |  |
| `g19-032` | [Stripe Docs — Required verification information (Connect KYC/KYB by country)](docs/g19-032-stripe-docs-required-verification-information-connect-kyckyb.md) | Stripe | GLOBAL | guideline | 1B | reference |  | ✅ |  |
| `g19-033` | [Stripe Docs — Set reserves on your connected accounts](docs/g19-033-stripe-docs-set-reserves-on-your-connected-accounts.md) | Stripe | GLOBAL | guideline | 1B | reference |  | ✅ |  |
| `g19-034` | [Stripe Docs — Receive payouts (payout schedules and timing)](docs/g19-034-stripe-docs-receive-payouts-payout-schedules-and-timing.md) | Stripe | GLOBAL | guideline | 1B | reference |  | ✅ |  |
| `g19-035` | [Visa Acceptance Solutions & MRC — 2026 Global eCommerce Payments & Fraud Report](docs/g19-035-visa-acceptance-solutions-mrc-2026-global-ecommerce-payments.md) | Visa Acceptance Solutions / Merchant Risk Council | GLOBAL | report | 2 | reference | 2026 | ✅ | [PDF](originals/g19-035-visa-acceptance-solutions-mrc-2026-global-ecommerce-payments.pdf) |
| `g19-036` | [Visa Consulting & Analytics — Helping to maximize merchant success through authorization and fraud prevention](docs/g19-036-visa-consulting-analytics-helping-to-maximize-merchant-succe.md) | Visa Inc. | GLOBAL | report | 2 | reference |  | ✅ | [PDF](originals/g19-036-visa-consulting-analytics-helping-to-maximize-merchant-succe.pdf) |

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
| `g17-026` | [RBI — Master Direction on Regulation of Payment Aggregators (Sep 2025, updated 11 Nov 2026)](../G17-licensing-conduct/docs/g17-026-rbi-master-direction-on-regulation-of-payment-aggregators-se.md) | G17 | IN | regulation | ✅ |
| `g21-005` | [Adyen — 2025 Annual Report & Consolidated Financial Statements (Mar 2026)](../G21-strategy-market-intelligence/docs/g21-005-adyen-2025-annual-report-consolidated-financial-statements-m.md) | G21 | EU | report | 🔗 source link |
| `g21-006` | [Adyen — H1 2026 Shareholder letter](../G21-strategy-market-intelligence/docs/g21-006-adyen-h1-2026-shareholder-letter.md) | G21 | EU | report | 🔗 source link |
| `g21-007` | [Stripe — 2025 annual letter (Feb 2026)](../G21-strategy-market-intelligence/docs/g21-007-stripe-2025-annual-letter-feb-2026.md) | G21 | GLOBAL | report | ✅ |
| `g21-011` | [PayPal — 2025 Annual Report and 2026 Proxy Statement (incl. Form 10-K)](../G21-strategy-market-intelligence/docs/g21-011-paypal-2025-annual-report-and-2026-proxy-statement-incl-form.md) | G21 | US | report | ✅ |
| `g21-014` | [Network International — Annual Report and Accounts 2023 (last public annual report)](../G21-strategy-market-intelligence/docs/g21-014-network-international-annual-report-and-accounts-2023-last-p.md) | G21 | AE | report | ✅ |

_Generated 2026-12-10 14:18 UTC by `python main.py build`._
