---
document_id: g20-007
title: OpenAI & Stripe — ACP Delegate Payment specification (delegated payment credentials)
group: G20
group_title: AI in Payments & Agentic Commerce
also_in:
- G04
source: Agentic Commerce Protocol (OpenAI, Stripe)
regulator: ACP
jurisdiction: GLOBAL
doc_type: specification
tier: 1A
status: in-force
effective_date: 2025-09
licence: public
source_url: https://www.agenticcommerce.dev/docs/reference/payments
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 39f9271cc8d76b5cb42cd309bd986e9b25a98ba476bac453be30663f289ee96a
converter: trafilatura/2.0
tags:
- acp
- g20
- global
- specification
- tokenisation
---

# OpenAI & Stripe — ACP Delegate Payment specification (delegated payment credentials)

> **Publisher:** Agentic Commerce Protocol (OpenAI, Stripe) · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1A · **Status:** in-force · **Date:** 2025-09  
> **Source:** <https://www.agenticcommerce.dev/docs/reference/payments>  
> **Retrieved:** 2026-12-10  
> How a PSP vaults the buyer's credential and issues a scoped, time- and amount-limited token (allowance) the agent passes to the seller — tokenised agent credentials

---

# Delegate payment

The Delegate Payment API enables merchants to tokenize payment credentials with controlled usage constraints through an allowance framework. This creates secure, time-limited tokens that restrict how payment methods can be used.

## Overview

The Delegate Payment API provides:

- **Payment tokenization**: Securely store payment credentials and receive a vault token
- **Allowance constraints**: Control maximum amounts, expiration times, and usage scope
- **Risk screening**: Integrate fraud signals before tokenization
- **Idempotency**: Safely retry requests without duplicate token creation

All API endpoints use HTTPS and return JSON. The merchant maintains full control over how delegated payment tokens are used within the specified constraints.

## Authentication

All API requests must be authenticated using a bearer token in the Authorization header:

```
Authorization: Bearer YOUR_API_KEY
```
The bearer token should be issued by the merchant and validated on each request to ensure authorized access to payment delegation operations.

## Headers

### Required headers

All API requests must include these headers:

| Header | Description |
|---|---|
| `Authorization` | Bearer token for API authentication (e.g., `Bearer sk_live_123`) |
| `Content-Type` | Must be `application/json` |
| `API-Version` | API version date in format `YYYY-MM-DD` (e.g., `2026-01-30`) |

### Optional headers

These headers provide additional functionality:

| Header | Description |
|---|---|
| `Idempotency-Key` | Unique key to safely retry requests without duplicate token creation |
| `Request-Id` | Unique identifier for request tracking and debugging |
| `Accept-Language` | Preferred language for response messages (e.g., `en-US`) |
| `User-Agent` | Client application identifier |
| `Signature` | Detached JSON signature for request verification |
| `Timestamp` | ISO 8601 timestamp for request timing validation |

## Endpoints

### Create delegated payment token

Creates a new delegated payment token with allowance constraints.

This endpoint tokenizes payment credentials and returns a vault token that can be used within the specified allowance constraints. The token enforces temporal and monetary limits on payment usage.

[PaymentMethodCard](https://www.agenticcommerce.dev/docs/reference/payments#paymentmethodcard)

`payment_method`
[Allowance](https://www.agenticcommerce.dev/docs/reference/payments#allowance)

`allowance`
[RiskSignal\[\]](https://www.agenticcommerce.dev/docs/reference/payments#risksignal[])

`risk_signals``metadata``billing_address````
POST /agentic_commerce/delegate_payment
{
  "payment_method": {
    "type": "card",
    "card_number_type": "network_token",
    "number": "4242424242424242",
    "display_card_funding_type": "credit",
    "metadata": {}
  },
  "allowance": {
    "reason": "one_time",
    "max_amount": 10000,
    "currency": "usd",
    "checkout_session_id": "cs_123",
    "merchant_id": "acme_corp",
    "expires_at": "2025-12-31T23:59:59Z"
  },
  "risk_signals": [
    { "type": "card_testing", "score": 10, "action": "authorized" }
  ],
  "metadata": { "source": "agent_checkout" }
}
```
**Status Codes:**

- `201 Created` - Delegated payment token successfully created
- `400 Bad Request` - Invalid request parameters or malformed data
- `401 Unauthorized` - Missing or invalid authentication credentials
- `409 Conflict` - Idempotency conflict (same key with different parameters)
- `422 Unprocessable Entity` - Semantic validation failure (e.g., invalid expiration date)
- `429 Too Many Requests` - Rate limit exceeded
- `500 Internal Server Error` - Server processing error
- `503 Service Unavailable` - Service temporarily unavailable

## Schema objects

Below are the data models used in the Delegate Payment API.

### DelegatePaymentRequest

[PaymentMethodCard](https://www.agenticcommerce.dev/docs/reference/payments#paymentmethodcard)

`payment_method`
[Allowance](https://www.agenticcommerce.dev/docs/reference/payments#allowance)

`allowance``billing_address``risk_signals``metadata````
{
  "payment_method": {
    "type": "card",
    "card_number_type": "fpan",
    "number": "4242424242424242",
    "exp_month": "11",
    "exp_year": "2026",
    "name": "Jane Doe",
    "cvc": "223",
    "checks_performed": [
      "avs",
      "cvv"
    ],
    "iin": "424242",
    "display_card_funding_type": "credit",
    "display_brand": "visa",
    "display_last4": "4242",
    "metadata": {}
  },
  "allowance": {
    "reason": "one_time",
    "max_amount": 5000,
    "currency": "usd",
    "checkout_session_id": "cs_01HV3P3ABC123",
    "merchant_id": "acme_corp",
    "expires_at": "2026-02-13T12:00:00Z"
  },
  "billing_address": {
    "name": "Jane Doe",
    "line_one": "185 Berry Street",
    "line_two": "Suite 550",
    "city": "San Francisco",
    "state": "CA",
    "country": "US",
    "postal_code": "94107"
  },
  "risk_signals": [
    {
      "type": "card_testing",
      "score": 5,
      "action": "authorized"
    }
  ],
  "metadata": {
    "session_id": "sess_abc123",
    "user_agent": "ChatGPT/2.0"
  }
}
```
### PaymentMethodCard

`type`
| Possible values |
|---|
| `card` |

`card_number_type`
| Possible values |
|---|
| `fpan` |
| `network_token` |

`number``exp_month``exp_year``name``cvc``cryptogram``eci_value``checks_performed``iin``display_card_funding_type`
| Possible values |
|---|
| `credit` |
| `debit` |
| `prepaid` |

`display_wallet_type``display_brand``display_last4``metadata``virtual````
{
  "type": "card",
  "card_number_type": "fpan",
  "number": "4242424242424242",
  "exp_month": "12",
  "exp_year": "2027",
  "name": "John Smith",
  "cvc": "123",
  "checks_performed": [
    "avs",
    "cvv"
  ],
  "iin": "424242",
  "display_card_funding_type": "credit",
  "display_brand": "visa",
  "display_last4": "4242",
  "metadata": {
    "card_origin": "manual_entry"
  }
}
```
### Address

`name``line_one``line_two``city``state``country``postal_code````
{
  "name": "John Smith",
  "line_one": "555 Golden Gate Avenue",
  "line_two": "Apt 401",
  "city": "San Francisco",
  "state": "CA",
  "country": "US",
  "postal_code": "94102"
}
```
### Allowance

`reason`
| Possible values |
|---|
| `one_time` |

`max_amount``currency``checkout_session_id``merchant_id``expires_at````
{
  "reason": "one_time",
  "max_amount": 100000,
  "currency": "usd",
  "checkout_session_id": "csn_01HV3P3XYZ789",
  "merchant_id": "merchant_12345",
  "expires_at": "2026-02-15T18:30:00Z"
}
```
### RiskSignal

`type`
| Possible values |
|---|
| `card_testing` |

`score``action`
| Possible values |
|---|
| `blocked` |
| `manual_review` |
| `authorized` |

```
{
  "type": "card_testing",
  "score": 15,
  "action": "manual_review"
}
```
### DelegatePaymentResponse

`id``created``metadata````
{
  "id": "vt_01J8Z3WXYZ9ABC123",
  "created": "2026-02-12T14:30:00Z",
  "metadata": {
    "source": "agent_checkout",
    "merchant_id": "acme_corp",
    "idempotency_key": "idem_xyz789"
  }
}
```
### Error

`type`
| Possible values |
|---|
| `invalid_request` |
| `rate_limit_exceeded` |
| `processing_error` |
| `service_unavailable` |

`code`
| Possible values |
|---|
| `invalid_card` |
| `duplicate_request` |
| `idempotency_conflict` |
| `too_many_requests` |

`message``param````
{
  "type": "invalid_request",
  "code": "invalid_card",
  "message": "Invalid card expiration year",
  "param": "$.payment_method.exp_year"
}
```
