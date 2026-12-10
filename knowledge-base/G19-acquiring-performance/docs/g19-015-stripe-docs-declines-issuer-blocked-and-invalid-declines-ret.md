---
document_id: g19-015
title: Stripe Docs — Declines (issuer, blocked and invalid declines; retry guidance)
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
source_url: https://docs.stripe.com/declines
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 02032e8e065c10dac2b6dfa18b5a028f083df271a6409667e15b63eb669b7580
converter: trafilatura/2.0
tags:
- api
- g19
- global
- guideline
- industry
---

# Stripe Docs — Declines (issuer, blocked and invalid declines; retry guidance)

> **Publisher:** Stripe · **Jurisdiction:** GLOBAL · **Type:** guideline · **Tier:** 1B · **Status:** reference  
> **Source:** <https://docs.stripe.com/declines>  
> **Retrieved:** 2026-12-10  
> Taxonomy of issuer declines vs PSP risk blocks vs invalid API calls, soft vs hard declines and how to reduce them

---

# Declines

## Understand payment declines, find decline codes, and improve payment handling.

Payments can fail because of [issuer declines](https://docs.stripe.com/declines/how-declines-work#issuer-declines), [blocked payments](https://docs.stripe.com/declines/how-declines-work#blocked-payments), or [invalid API calls](https://docs.stripe.com/declines/how-declines-work#invalid-api-calls). Use these guides to understand the cause of a failed payment and decide what to do next.

## Understand declines

Each type of payment failure requires a different response. Learn how to distinguish issuer declines, blocked payments, and invalid API calls.

## Look up a code

Choose a reference based on the type of code you received. For network codes, use the payment method or card network to interpret the code in context.

## Improve payment handling

Use error handling guidance and test payments to check how your integration handles failures. Analyze payment acceptance data to identify recurring issues and decide what to investigate.
