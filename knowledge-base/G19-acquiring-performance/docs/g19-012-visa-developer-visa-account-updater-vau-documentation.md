---
document_id: g19-012
title: Visa Developer — Visa Account Updater (VAU) documentation
group: G19
group_title: Merchant Acquiring, Checkout Performance & Payment Orchestration
also_in:
- G04
source: Visa Inc.
regulator: VISA
jurisdiction: GLOBAL
doc_type: specification
tier: 1B
status: reference
licence: public
source_url: https://developer.visa.com/capabilities/vau
resolved_url: https://developer.visa.com/docs/vau
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 9ad05f1b1df5d10dd5b100650a221a2ea7aee243288be18e57daa819ade8dc7a
converter: trafilatura/2.0
tags:
- g19
- global
- instant-payments
- specification
- visa
---

# Visa Developer — Visa Account Updater (VAU) documentation

> **Publisher:** Visa Inc. · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1B · **Status:** reference  
> **Source:** <https://developer.visa.com/capabilities/vau> (retrieved from <https://developer.visa.com/docs/vau>)  
> **Retrieved:** 2026-12-10  
> Batch and real-time account updater for stored credentials (new PAN/expiry, closed account, contact cardholder) — reduces recurring-payment declines

---

Visa Account Updater

            # Getting started with Visa Account Updater

Available for use by:

                  Issuer banks
                  Acquirer banks

                  Issuer banks for small businesses

Visa Account Updater (VAU) is a service that enables issuers, acquirers, and qualified merchants to exchange updated account information for recurring payments, credential-on-file (COF) transactions, Visa Direct transactions, and purchase return transactions.

With VAU, issuers can retain a cardholder’s merchant-payment relationship after account information changes. Updated information includes primary account numbers (PANs), expiration dates, closed accounts, and cardholder advices.

VAU supports:

- Account renewal or replacement.
- Account upgrades or downgrades.
- Portfolio acquisitions.
- Mergers or account closures.
- Lost or stolen card replacement.
- Account closures.
- Conversions to Visa from Mastercard, American Express, or Discover.

**In LAC, VAU also supports conversions between Visa and non-Visa accounts.**
