---
document_id: g19-031
title: Stripe Docs — 3D Secure authentication (frictionless vs challenge, liability shift)
group: G19
group_title: Merchant Acquiring, Checkout Performance & Payment Orchestration
also_in:
- G04
- G15
source: Stripe
regulator: INDUSTRY
jurisdiction: GLOBAL
doc_type: guideline
tier: 1B
status: reference
licence: public
source_url: https://docs.stripe.com/payments/3d-secure
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 276a8f2ea10de9b800c42d195f3030578d3bd97a3fd7d1646f03881c11daf772
converter: trafilatura/2.0
tags:
- g19
- global
- guideline
- industry
---

# Stripe Docs — 3D Secure authentication (frictionless vs challenge, liability shift)

> **Publisher:** Stripe · **Jurisdiction:** GLOBAL · **Type:** guideline · **Tier:** 1B · **Status:** reference  
> **Source:** <https://docs.stripe.com/payments/3d-secure>  
> **Retrieved:** 2026-12-10  
> Merchant view of 3DS2: frictionless flow, challenge rates, SCA exemptions, liability shift and conversion trade-off (EMVCo specs in G04)

---

# 3D Secure authentication

## Reduce fraud and meet regulatory requirements through 3D Secure (3DS) authentication.

[3D Secure authentication](https://docs.stripe.com/payments/3d-secure) (3DS) is a protocol that adds a security layer to card transactions. By verifying that the person making a purchase is the legitimate cardholder, 3DS helps reduce fraud risk for your business and your customers.

When 3DS is activated, the issuing bank might request cardholders to authenticate—typically through a familiar security prompt such as a password, one-time code sent to their mobile device, or biometric verification. Customers might recognize this process through card network branding such as Visa Secure, Mastercard Identity Check, or American Express SafeKey.

The [Strong Customer Authentication](https://docs.stripe.com/strong-customer-authentication) (SCA) regulation, as part of PSD2 in the EEA and similar regulations in the UK, India, Japan, and Australia, might require using 3DS for card payments. 3DS is optional in other regions, and you can use it to reduce fraud.
