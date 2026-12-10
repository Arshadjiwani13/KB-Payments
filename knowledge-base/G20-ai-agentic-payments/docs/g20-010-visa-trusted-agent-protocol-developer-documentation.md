---
document_id: g20-010
title: Visa — Trusted Agent Protocol (developer documentation)
group: G20
group_title: AI in Payments & Agentic Commerce
also_in:
- G04
- G10
source: Visa Inc.
regulator: VISA
jurisdiction: GLOBAL
doc_type: specification
tier: 1A
status: in-force
effective_date: 2025-10
licence: public
source_url: https://developer.visa.com/docs/trusted-agent-protocol
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: a84596266a3f97a014d240fe7b1c37caf16fadd3849b4bf65e0187131b000179
converter: trafilatura/2.0
tags:
- g20
- global
- specification
- visa
---

# Visa — Trusted Agent Protocol (developer documentation)

> **Publisher:** Visa Inc. · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1A · **Status:** in-force · **Date:** 2025-10  
> **Source:** <https://developer.visa.com/docs/trusted-agent-protocol>  
> **Retrieved:** 2026-12-10  
> Agent authentication at the merchant edge: signed HTTP messages (Web Bot Auth) identify trusted agents, carry consumer recognition and payment container data

---

# Getting started with Trusted Agent Protocol

Authenticate AI-driven requests and prevent fraud with Trusted Agent Protocol.

Welcome to the developer platform for the Trusted Agent Protocol! This content is provided for merchants and infrastructure providers who want to securely recognize and transact with Visa-approved AI agents. As agentic traffic and commerce become more prevalent, Visa's Trusted Agent Protocol provides a verifiable, cryptographic standard to help merchants differentiate legitimate agents from nefarious bots or web crawlers.

This following are the two key resources needed to get started:

1. The Trusted Agent Protocol: This is the official rulebook that details the technical processes for recognizing a Visa-approved agent, including the cryptographic standards (RFC9421), required message signature fields, and the process for validating an agent's intent.
2. [Sample Code Implementation](https://github.com/visa/trusted-agent-protocol): To make the protocol concrete, we provide practical code examples. These snippets demonstrate the use of public keys and how to  construct the signature\_base strings, which are the critical first steps in verifying an agent's signature on your end.

The core of the protocol is simple: a trusted agent will include a message signature in its request to your server. A merchant's primary task is to validate this signature. To do this, a merchant system will need to reconstruct the signature\_base string using attributes from the request and then use the agent's public key to verify the signature. This process ensures the request, and thus the agent, is authentic, unaltered, and comes from a trustworthy source. Additionally the protocol describes signatures to enable consumer recognition and payment.

Continue to the pages in the sidebar to dive into the specifics of the protocol and how you can implement the Trusted Agent Protocol.
