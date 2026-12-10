---
document_id: g19-029
title: Adyen Docs — Reversal (cancel or refund)
group: G19
group_title: Merchant Acquiring, Checkout Performance & Payment Orchestration
also_in:
- G14
source: Adyen
regulator: INDUSTRY
jurisdiction: GLOBAL
doc_type: guideline
tier: 1B
status: reference
licence: public
source_url: https://docs.adyen.com/online-payments/reversal
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 6734ef22816ee0ed03ddb498146f85fe8be518059e6f825867a3acc638f8e742
converter: trafilatura/2.0
tags:
- g19
- global
- guideline
- industry
---

# Adyen Docs — Reversal (cancel or refund)

> **Publisher:** Adyen · **Jurisdiction:** GLOBAL · **Type:** guideline · **Tier:** 1B · **Status:** reference  
> **Source:** <https://docs.adyen.com/online-payments/reversal>  
> **Retrieved:** 2026-12-10  
> Authorisation reversal vs refund semantics and the 'reverse when state unknown' pattern for timeouts — key for safe retries and fund release

---

If you are not sure if a payment has been [captured](https://docs.adyen.com/online-payments/capture), you can use a reversal to return the funds to the shopper.

A reversal does one of the following:

- If the payment has not been captured, it [cancels](https://docs.adyen.com/online-payments/cancel) the payment.
- If the payment has been captured, it [refunds](https://docs.adyen.com/online-payments/refund) the payment.

## Requirements

| Requirement | Description |
|---|---|
| **Integration type** | An [online payments integration](https://docs.adyen.com/online-payments/build-your-integration). |
| **[Customer Area roles](https://docs.adyen.com/account/user-roles)** | To edit capture settings, make sure that you have the following roles: **Merchant admin** **View payments** **Merchant manage payments** |
| **[Webhooks](https://docs.adyen.com/development-resources/webhooks)** | Listen for webhook messages with the following `eventCode` value: |
| **Limitations** | You cannot use a reversal for the following cases: If you have made [multiple partial captures](https://docs.adyen.com/online-payments/capture) for the payment. When the payment includes [split data](https://docs.adyen.com/classic-platforms/processing-payments#providing-split-instructions) in the payment request or in the capture request for Adyen for Platforms. In these cases, check if the payment has been captured, and [cancel](https://docs.adyen.com/online-payments/cancel) or [refund](https://docs.adyen.com/online-payments/refund) it. |

## Reverse a payment

Make a POST  [/payments/{paymentPspReference}/reversals](<https://docs.adyen.com/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/reversals>)  request, including the following:

| Parameter | Required | Description |
|---|---|---|
| `paymentPspReference` Path parameter |  | The PSP reference of the payment. You can find this in the following: The webhook message with `eventCode`: **AUTHORISATION** for the payment. In your [Customer Area](https://ca-test.adyen.com), in the list of payments (**Payments** > **Payment list**). If you made a  [/payments](https://docs.adyen.com/api-explorer/Checkout/latest/post/payments) request for the payment, the [/payments](https://docs.adyen.com/api-explorer/Checkout/latest/post/payments) response. |
| `merchantAccount` |  | Your merchant account used to process the payment. |
| `reference` |  | Your reference for the reversal request. For reconciliation, this can be useful to identify a partial cancel or refund. |

The  [/payments/{paymentPspReference}/reversals](<https://docs.adyen.com/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/reversals>)  response includes a `pspReference`, Adyen's unique reference associated with this reversal request.

```json
{
    "merchantAccount": "ADYEN_MERCHANT_ACCOUNT",
    "paymentPspReference": "VK9DRSLLRCQ2WN82",
    "pspReference" : "TF995R5G6L2GWR82",
    "reference": "YOUR_UNIQUE_REFERENCE",
    "status" : "received"
}
```
## CANCEL\_OR\_REFUND webhook

You receive the outcome of the reversal request asynchronously, in a [webhook](https://docs.adyen.com/development-resources/webhooks) message that includes the following:

| Parameter | Description |
|---|---|
| `eventCode` | **CANCEL\_OR\_REFUND** |
| `originalReference` | The PSP reference of the original payment. |
| `pspReference` | The PSP reference of the reversal that you can find in the [/payments/{paymentPspReference}/reversals](<https://docs.adyen.com/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/reversals>) response |
| `success` | Indicates the outcome of the refund validations. Possible values: **true**: Adyen's validations were successful and we sent the refund request to the card scheme. This usually means that the refund will be processed successfully. However, in rare cases the refund can be rejected by the card scheme, or reversed. For information about these exceptions, see [**REFUND\_FAILED** webhook](https://docs.adyen.com/online-payments/refund#refund-failed), and [**REFUNDED\_REVERSED** webhook](https://docs.adyen.com/online-payments/refund#refunded-reversed). **false**: the refund validations failed. The webhook includes a `reason` field with a short description of the problem. [Review the reason](https://docs.adyen.com/online-payments/classic-integrations/modify-payments/refund#unsuccessful-refund-request), fix the issue if possible, and resubmit the refund request. |

For more information about the included fields, see the  [CANCEL\_OR\_REFUND](https://docs.adyen.com/api-explorer/Webhooks/latest/post/CANCEL_OR_REFUND) webhook reference.
