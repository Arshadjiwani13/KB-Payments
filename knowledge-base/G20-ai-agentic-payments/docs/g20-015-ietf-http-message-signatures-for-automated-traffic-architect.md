---
document_id: g20-015
title: 'IETF — HTTP Message Signatures for automated traffic: Architecture (Web Bot Auth, Internet-Draft)'
group: G20
group_title: AI in Payments & Agentic Commerce
also_in:
- G13
source: Internet Engineering Task Force
regulator: IETF
jurisdiction: GLOBAL
doc_type: specification
tier: 1B
status: consultation
licence: public
source_url: https://datatracker.ietf.org/doc/draft-meunier-web-bot-auth-architecture/
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 0e12fb009404d75c16a288f314886f8847ecac12c21cc9a24106523d4a5c3da9
converter: trafilatura/2.0
tags:
- g20
- global
- ietf
- specification
---

# IETF — HTTP Message Signatures for automated traffic: Architecture (Web Bot Auth, Internet-Draft)

> **Publisher:** Internet Engineering Task Force · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1B · **Status:** consultation  
> **Source:** <https://datatracker.ietf.org/doc/draft-meunier-web-bot-auth-architecture/>  
> **Retrieved:** 2026-12-10  
> Cryptographic agent identification used by Visa TAP and Mastercard Agent Pay to let merchants/CDNs verify legitimate AI agents; draft, revisions continue

---

# HTTP Message Signatures for automated traffic Architecture

draft-meunier-web-bot-auth-architecture-05

This document is an Internet-Draft (I-D).
        Anyone may submit an I-D to the IETF.
        This I-D is **not endorsed by the IETF** and has **no formal standing** in the
        [IETF standards process](https://datatracker.ietf.org/doc/rfc2026/).

| Document | Type |  | Replaced Internet-Draft     (individual) Expired & archived |
|---|---|---|---|
|  | Authors |  | [Thibault Meunier](https://datatracker.ietf.org/person/ot-ietf@thibault.uk)                  , [Sandor Major](https://datatracker.ietf.org/person/ietf@sandormajor.com)                   |
|  | Last updated |  | 2026-03-02 |
|  | Replaced by |  | [draft-meunier-webbotauth-httpsig-protocol](https://datatracker.ietf.org/doc/draft-meunier-webbotauth-httpsig-protocol/) |
|  | RFC stream |  | (None) |
|  | Intended RFC status |  | (None) |
|  | Formats |  |  |
| Stream | Stream state |  | (No stream defined) |
|  | Consensus boilerplate |  | Unknown |
|  | RFC Editor Note |  | (None) |
| IESG |                              [IESG state](https://datatracker.ietf.org/doc/help/state/draft-iesg/)                          |  | Replaced by [draft-meunier-webbotauth-httpsig-protocol](https://datatracker.ietf.org/doc/draft-meunier-webbotauth-httpsig-protocol/) |
|  | Telechat date |  | (None) |
|  | Responsible AD |  | (None) |
|  | Send notices to |  | (None) |

**This Internet-Draft is no longer active. A copy of
                    the expired Internet-Draft is available in these formats:**

Abstract

This document describes an architecture for identifying automated traffic using \[HTTP-MESSAGE-SIGNATURES\]. The goal is to allow automated HTTP clients to cryptographically sign outbound requests, allowing HTTP servers to verify their identity with confidence.

Authors

(Note: The e-mail addresses provided for the authors of this Internet-Draft may no longer be valid.)
