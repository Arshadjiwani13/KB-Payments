---
document_id: g19-026
title: Stripe Docs — How PaymentIntents and SetupIntents work (payment status lifecycle)
group: G19
group_title: Merchant Acquiring, Checkout Performance & Payment Orchestration
also_in:
- G13
- G14
source: Stripe
regulator: INDUSTRY
jurisdiction: GLOBAL
doc_type: specification
tier: 1B
status: reference
licence: public
source_url: https://docs.stripe.com/payments/paymentintents/lifecycle
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 760f56affba0449189af652560aa3c62a2c95834db5f9ca217b8d914c6875917
converter: trafilatura/2.0
tags:
- g19
- global
- industry
- specification
---

# Stripe Docs — How PaymentIntents and SetupIntents work (payment status lifecycle)

> **Publisher:** Stripe · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1B · **Status:** reference  
> **Source:** <https://docs.stripe.com/payments/paymentintents/lifecycle>  
> **Retrieved:** 2026-12-10  
> State machine requires_payment_method → requires_action → processing → requires_capture → succeeded/canceled — canonical payment status model

---

# How Payment Intents and Setup Intents work

## Learn about the lifecycle of Payment and Setup Intents.

You use the [Payment Intents](https://docs.stripe.com/api/payment_intents) API to immediately charge a customer and collect payment, and the [Setup Intents](https://docs.stripe.com/api/setup_intents) API to collect and save payment method details for future use without creating a charge. Payment Intents create charges and process transactions to collect funds. Setup Intents set up payment credentials but don’t process payments.

## Authentication

Payment Intents use [3D Secure](https://docs.stripe.com/payments/3d-secure) (3DS) to authenticate the customer for the applicable transaction.

Setup Intents use 3DS to authenticate a payment method without charging it, then create a mandate or agreement for future charges.

## Lifecycle

Both Payment Intents and Setup Intents go through the same set of states. To understand the mapping between payment statuses in the Dashboard and the PaymentIntent `status`, see [Payment status mapping](https://docs.stripe.com/payments/payment-intents/verifying-status#payment-status-mapping).

| State | Payment Intent | Setup Intent |
|---|---|---|
| Requires payment method | After you create the PaymentIntent, its [status](https://docs.stripe.com/api/payment_intents/object#payment_intent_object-status) is `requires_payment_method` until you attach a [payment method](https://docs.stripe.com/payments/payment-methods/overview). Create the PaymentIntent as soon as you know the amount to charge so Stripe can record all attempted payments. | After you create the SetupIntent, it has a [status](https://docs.stripe.com/api/setup_intents/object#setup_intent_object-status) of `requires_payment_method` until you attach a payment method. |
| Requires confirmation | After your customer provides payment information, the PaymentIntent enters the `requires_confirmation` status and is ready to confirm. Most integrations skip this state because they submit payment method information when the payment is confirmed. | After your customer provides payment information, the SetupIntent enters the `requires_confirmation` status and is ready to confirm. Most integrations skip this state because they submit payment method information when the SetupIntent is confirmed. |
| Requires action API changes Versions of the API before [2019-02-11](https://docs.stripe.com/changelog/2019-02-11/renames-several-statuses-payment-intents) show `requires_source` instead of `requires_payment_method` and `requires_source_action` instead of `requires_action`. | If the payment requires additional actions, such as authenticating with [3D Secure](https://docs.stripe.com/payments/3d-secure), the PaymentIntent has a status of `requires_action`. | If the setup requires additional actions, such as authenticating with 3D Secure, the SetupIntent has a status of `requires_action`. |
| Processing | Occurs after required actions are handled and the payment uses an asynchronous payment method, such as bank debits. These types of payment methods can take up to a few days to process. If you’re separately [authorizing and capturing funds](https://docs.stripe.com/payments/place-a-hold-on-a-payment-method), your PaymentIntent can instead move to `requires_capture`. In that case, attempting to capture the funds moves it to `processing` or `succeeded` depending on the payment method. | Occurs after required actions are handled. Some payment methods (for example, cards) can process quickly while other payment methods can take up to several days to process. |
| Succeeded | A PaymentIntent with a `succeeded` status means that the corresponding payment flow is complete. The funds are now in your account and you can confidently fulfill the order. If you need to refund the customer, you can use the [Refunds](https://docs.stripe.com/api/refunds) API. If the payment attempt fails (for example, due to a decline), the PaymentIntent’s status returns to `requires_payment_method` so that the payment can be retried. | A SetupIntent with a `succeeded` status means that the setup is successful. You can now attach this payment method to a Customer object and use the payment method for future payments. If the setup fails, the SetupIntent’s status returns to `requires_payment_method`. |
| Canceled | You can cancel a PaymentIntent before it reaches a `processing` or `succeeded` state. Cancellation invalidates the PaymentIntent for future payment attempts, releases any held funds, and can’t be undone. You can also cancel a PaymentIntent in the `processing` state when the payment method is [ACH](https://docs.stripe.com/payments/ach-direct-debit), [ACSS](https://docs.stripe.com/payments/acss-debit), [AU BECS](https://docs.stripe.com/payments/au-becs-debit), [BACS](https://docs.stripe.com/payments/bacs-debit), [NZ BECS](https://docs.stripe.com/payments/nz-bank-account), or [SEPA](https://docs.stripe.com/payments/sepa-debit). However, cancellation might fail due to a limited and varying cancellation time window. PaymentIntents might also automatically transition to `canceled` if they’re [confirmed](https://docs.stripe.com/api/payment_intents/confirm) too many times. | You can cancel a SetupIntent before it reaches a `processing` or `succeeded` state. Cancellation invalidates the SetupIntent for future setup attempts, and can’t be undone. |
