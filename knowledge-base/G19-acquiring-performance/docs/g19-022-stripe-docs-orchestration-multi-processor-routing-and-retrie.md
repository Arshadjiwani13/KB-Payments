---
document_id: g19-022
title: Stripe Docs — Orchestration (multi-processor routing and retries)
group: G19
group_title: Merchant Acquiring, Checkout Performance & Payment Orchestration
also_in:
- G13
source: Stripe
regulator: INDUSTRY
jurisdiction: GLOBAL
doc_type: specification
tier: 1B
status: reference
effective_date: '2025'
licence: public
source_url: https://docs.stripe.com/payments/orchestration
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 740476c81c6eb720579ccc5182517ca388d7387ef828c7ea5f8150269d31c2cf
converter: trafilatura/2.0
tags:
- g19
- global
- industry
- specification
---

# Stripe Docs — Orchestration (multi-processor routing and retries)

> **Publisher:** Stripe · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1B · **Status:** reference · **Date:** 2025  
> **Source:** <https://docs.stripe.com/payments/orchestration>  
> **Retrieved:** 2026-12-10  
> Routing rules across Stripe and third-party processors, retries/failover, vaulted credentials forwarding — the PSP-hosted orchestration model

---

[Private preview](https://docs.stripe.com/release-phases)

# Orchestration[Private preview](https://docs.stripe.com/release-phases)

## Create rules to route payments across your payment processors.

#### Want access to Orchestration?

Orchestration is in private preview. [Share your email address to request access.](https://docs.stripe.com/payments/orchestration#orchestration_preview)

Use Orchestration to route payments to multiple processors and monitor your payments performance.

[Get started](https://docs.stripe.com/payments/orchestration/route-payments)

## Features

- **Process payments on multiple processors**: Update your [PaymentIntents integration](https://docs.stripe.com/payments/orchestration/route-payments) to route payments to any of the Stripe-supported processors, or automatically route payments created through Billing, Checkout, Payment Links, or the Dashboard.
- **Retry a payment on a different processor**: Configure rules to automatically [retry](https://docs.stripe.com/payments/orchestration/retries) failed payment transactions with alternative processors.
- **Monitor payments performance**: Analyze [payments performance](https://docs.stripe.com/payments/orchestration/route-payments#monitor-processor-performance) across each of your processors.
- **Handle post-transaction flows**: Use the [Dashboard](https://dashboard.stripe.com/payments) or the [Refunds](https://docs.stripe.com/api/refunds) API to create and manage refunds. For payments routed to third-party processors, those processors administer the refunds.
- **Test rules in a sandbox**: Use a [sandbox](https://docs.stripe.com/sandboxes) to test your rules before creating and activating them in your live account.

When using Orchestration, your third-party processor continues to act as the processor for payments routed to it. All related activity (including payment processing fees and liability for transaction losses) remain subject to the terms that you agreed to with that processor.

## Supported products

You can use Orchestration with:

Orchestration doesn’t support non-card payments, Link, Capital, Connect, Terminal, or Organizations. See [Orchestration feature support](https://docs.stripe.com/payments/orchestration/feature-support) for details. If you’re unsure whether a feature is supported, contact your Stripe representative. Orchestration also doesn’t support disputes or settlement-related activity. To manage these activities, access your third-party processor’s dashboard.
