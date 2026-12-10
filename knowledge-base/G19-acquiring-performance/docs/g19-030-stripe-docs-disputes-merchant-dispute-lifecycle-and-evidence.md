---
document_id: g19-030
title: Stripe Docs — Disputes (merchant dispute lifecycle and evidence)
group: G19
group_title: Merchant Acquiring, Checkout Performance & Payment Orchestration
also_in:
- G04
source: Stripe
regulator: INDUSTRY
jurisdiction: GLOBAL
doc_type: guideline
tier: 1B
status: reference
licence: public
source_url: https://docs.stripe.com/disputes
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 7792fe588a334cea740027679772fd2332a1d40ba5c9684e886e5ecca70fbbcd
converter: trafilatura/2.0
tags:
- g19
- global
- guideline
- industry
---

# Stripe Docs — Disputes (merchant dispute lifecycle and evidence)

> **Publisher:** Stripe · **Jurisdiction:** GLOBAL · **Type:** guideline · **Tier:** 1B · **Status:** reference  
> **Source:** <https://docs.stripe.com/disputes>  
> **Retrieved:** 2026-12-10  
> Merchant-side view of chargebacks: inquiry vs dispute, evidence windows, fees, dispute-rate monitoring; complements scheme guides in G04

---

# Disputes

## Learn about disputes, how they work, and what you can do to prevent them.

A dispute (also known as a chargeback) occurs when a cardholder questions your payment with their card issuer.

To process a chargeback, the issuer creates a formal dispute on the card network, which immediately reverses the payment. This pulls the money for the payment—as well as one or more network dispute fees—from Stripe. After that, Stripe debits your balance for the payment amount and dispute fee.

To help you submit the best possible response for each dispute, Stripe guides you through the process in the [Dashboard](https://dashboard.stripe.com/test/disputes), where you can provide the appropriate text and images for the [dispute reason](https://docs.stripe.com/disputes/reason-codes-defense-requirements), and your counterargument. If you need help with a dispute, [contact support](https://support.stripe.com/contact).
