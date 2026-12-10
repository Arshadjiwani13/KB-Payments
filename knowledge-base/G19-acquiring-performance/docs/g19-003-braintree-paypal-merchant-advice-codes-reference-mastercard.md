---
document_id: g19-003
title: Braintree (PayPal) — Merchant Advice Codes reference (Mastercard MAC 01–30, Visa retry advice)
group: G19
group_title: Merchant Acquiring, Checkout Performance & Payment Orchestration
also_in:
- G04
source: PayPal Braintree
regulator: INDUSTRY
jurisdiction: GLOBAL
doc_type: specification
tier: 1B
status: reference
licence: public
source_url: https://developer.paypal.com/braintree/docs/reference/general/merchant-responses/merchant-advice-codes/
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 9a769dcfd06d505e94631b8395e06c493e5d85ae05194dde83f9832752b7e8c7
converter: trafilatura/2.0
tags:
- g19
- global
- industry
- specification
---

# Braintree (PayPal) — Merchant Advice Codes reference (Mastercard MAC 01–30, Visa retry advice)

> **Publisher:** PayPal Braintree · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1B · **Status:** reference  
> **Source:** <https://developer.paypal.com/braintree/docs/reference/general/merchant-responses/merchant-advice-codes/>  
> **Retrieved:** 2026-12-10  
> Mastercard Merchant Advice Codes (e.g. 01 updated info, 03 do not try again, 21 cancel recurring, 24–30 timed retry) and how gateways surface them for retry logic

---

# Merchant Advice Codes

Merchant Advice Codes (MACs) are introduced by Mastercard to clearly communicate to merchants the reason for declining transactions, and the course of action that merchants can take. If present, the MAC contains information about why the payment failed, whether it can be retried and in some cases, the recommended duration after which it should be retried. In the transaction response`merchant_advice_code` and its corresponding description
    `merchant_advice_code_text` will be returned. Following are the merchant advice codes and
    the corresponding text for these codes:
| Merchant Advice Code | Merchant Advice Code Text |
|---|---|
| 01 | New account information available |
| 02 | Cannot approve at this time, try again later |
| 03 | Do not try again |
| 04 | Token not supported |
| 21 | Stop recurring payment |
| 24 | Retry after 1 hour |
| 25 | Retry after 24 hours |
| 26 | Retry after 2 days |
| 27 | Retry after 4 days |
| 28 | Retry after 6 days |
| 29 | Retry after 8 days |
| 30 | Retry after 10 days |
| 40 | Consumer non-reloadable prepaid card |
| 41 | Consumer single-use virtual card number |
| 43 | Consumer multi-use virtual card number |
