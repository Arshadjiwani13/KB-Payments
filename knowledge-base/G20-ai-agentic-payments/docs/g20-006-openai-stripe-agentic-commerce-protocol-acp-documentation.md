---
document_id: g20-006
title: OpenAI & Stripe — Agentic Commerce Protocol (ACP) documentation
group: G20
group_title: AI in Payments & Agentic Commerce
also_in:
- G09
source: Agentic Commerce Protocol (OpenAI, Stripe)
regulator: ACP
jurisdiction: GLOBAL
doc_type: specification
tier: 1A
status: in-force
effective_date: 2025-09
licence: public
source_url: https://www.agenticcommerce.dev/docs
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: cbf4bf3fc3d4d6c40ab38c911bc204f93d22c014ec8bd7d64bac471df21792e9
converter: trafilatura/2.0
tags:
- acp
- g20
- global
- instant-payments
- specification
---

# OpenAI & Stripe — Agentic Commerce Protocol (ACP) documentation

> **Publisher:** Agentic Commerce Protocol (OpenAI, Stripe) · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1A · **Status:** in-force · **Date:** 2025-09  
> **Source:** <https://www.agenticcommerce.dev/docs>  
> **Retrieved:** 2026-12-10  
> Open standard connecting AI agents, buyers and sellers: checkout lifecycle, capability negotiation, extensions and security model (used for Instant Checkout in ChatGPT)

---

# Introduction

The Agentic Commerce Protocol (ACP) is an open specification that enables a programmatic exchange between buyers, their AI agents, and sellers to complete a purchase. Agents render the checkout UI, collect buyer selections and payment credentials, and keep customers informed in real time—while sellers keep their existing back-end models and payment processing.

This documentation helps you understand ACP concepts and implement the required endpoints so agents like ChatGPT can transact with your store.

## Why ACP?

There are many ways for agents to "transact" with sellers -- such as browser-based automations. However, ACP declares a common set of interfaces (think MCP) for how agents can conduct a checkout and how they can securely relay credentials.

- Agent-buyable checkouts: Instead of an agent traversing a site, it can have a determinstic and programmatic experience purchasing.
- Secure credential relay: Agents can interact with sellers and their PSP to provision and relay payment credentials.
