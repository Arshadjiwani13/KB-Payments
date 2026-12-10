---
document_id: g19-023
title: IETF HTTPAPI WG — The Idempotency-Key HTTP Header Field (draft-ietf-httpapi-idempotency-key-header-09)
group: G19
group_title: Merchant Acquiring, Checkout Performance & Payment Orchestration
also_in:
- G09
- G13
source: Internet Engineering Task Force
regulator: IETF
jurisdiction: GLOBAL
doc_type: specification
tier: 1A
status: consultation
licence: public
source_url: https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: af9e65ae16e83af599b20765e6bc0262cfd95d295252b4a3b117f69812134366
converter: trafilatura/2.0
tags:
- g19
- global
- ietf
- specification
---

# IETF HTTPAPI WG — The Idempotency-Key HTTP Header Field (draft-ietf-httpapi-idempotency-key-header-09)

> **Publisher:** Internet Engineering Task Force · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1A · **Status:** consultation  
> **Source:** <https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html>  
> **Retrieved:** 2026-12-10  
> Emerging standard for making POST/PATCH fault-tolerant: key uniqueness, fingerprinting, expiry, 409/422 error semantics (Internet-Draft, not yet an RFC)

---

| Internet-Draft | The Idempotency-Key HTTP Header Field | November 2026 |
|---|---|---|
| Jena, et al. | Expires 25 May 2027 | \[Page\] |

- Workgroup:
  Network Working Group
- Internet-Draft:
  draft-ietf-httpapi-idempotency-key-header-09
- Published:
- Intended Status:
  Standards Track
- Expires:

The HTTP Idempotency-Key request header field can be used to make non-idempotent HTTP methods such as `POST` or `PATCH` fault-tolerant.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-abstract-1)

This note is to be removed before publishing as an RFC.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-note.1-1)

Status information for this document may be found at [https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/).[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-note.1-2)

Discussion of this document takes place on the
        HTTPAPI Working Group mailing list ([mailto:httpapi@ietf.org](mailto:httpapi@ietf.org)),
        which is archived at [https://mailarchive.ietf.org/arch/browse/httpapi/](https://mailarchive.ietf.org/arch/browse/httpapi/).
        Subscribe at [https://www.ietf.org/mailman/listinfo/httpapi/](https://www.ietf.org/mailman/listinfo/httpapi/).
        Working Group information can be found at [https://ietf-wg-httpapi.github.io/](https://ietf-wg-httpapi.github.io/).[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-note.1-3)

Source for this draft and an issue tracker can be found at
        [https://github.com/ietf-wg-httpapi/idempotency](https://github.com/ietf-wg-httpapi/idempotency).[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-note.1-4)

This Internet-Draft is submitted in full conformance with the
        provisions of BCP 78 and BCP 79.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-boilerplate.1-1)

Internet-Drafts are working documents of the Internet Engineering Task
        Force (IETF). Note that other groups may also distribute working
        documents as Internet-Drafts. The list of current Internet-Drafts is
        at [https://datatracker.ietf.org/drafts/current/](https://datatracker.ietf.org/drafts/current/).[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-boilerplate.1-2)

Internet-Drafts are draft documents valid for a maximum of six months
        and may be updated, replaced, or obsoleted by other documents at any
        time. It is inappropriate to use Internet-Drafts as reference
        material or to cite them other than as "work in progress."[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-boilerplate.1-3)

This Internet-Draft will expire on 25 May 2027.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-boilerplate.1-4)

Copyright (c) 2026 IETF Trust and the persons identified as the
            document authors. All rights reserved.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-boilerplate.2-1)

This document is subject to BCP 78 and the IETF Trust's Legal
            Provisions Relating to IETF Documents
            ([https://trustee.ietf.org/license-info](https://trustee.ietf.org/license-info)) in effect on the date of
            publication of this document. Please review these documents
            carefully, as they describe your rights and restrictions with
            respect to this document. Code Components extracted from this
            document must include Revised BSD License text as described in
            Section 4.e of the Trust Legal Provisions and are provided without
            warranty as described in the Revised BSD License.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-boilerplate.2-2)

In mathematics and computer science, an idempotent operation is one that can be applied multiple times without changing the result beyond the initial application. It does not matter if the operation is called only once or tens of times over.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-1-1)

Idempotency is important in building fault-tolerant HTTP APIs. An HTTP request method is considered `idempotent` if the intended effect on the server of multiple identical requests with that method is the same as the effect for a single such request. Per \[[RFC9110](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC9110)\], the methods `OPTIONS`, `HEAD`, `GET`, `PUT` and `DELETE` are idempotent while methods `POST` and `PATCH` are not.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-1-2)

Let's say a client of an HTTP API wants to create (or update) a resource using a `POST` method. Repeating the request multiple times can result in duplication or incorrect updates. Consider a scenario where the client sent a `POST` request to the server, but the request timed out. The client is left uncertain about the status of the resource. It doesn't know if the resource was created or updated, or if the server even completed processing the request. Furthermore, the client does not know if it can safely retry the request.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-1-3)

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED",
"MAY", and "OPTIONAL" in this document are to be interpreted as
described in BCP 14 \[[RFC2119](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC2119)\] \[[RFC8174](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC8174)\] when, and only when, they
appear in all capitals, as shown here.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-1.1-1)

The term "resource" is to be interpreted as defined in Section 3.1 of \[[RFC9110](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC9110)\], that is, identified by a URI.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-1.1-2)

An idempotency key is a unique value generated by the client which the resource uses to recognize subsequent retries of the same request. The `Idempotency-Key` HTTP request header field carries this value.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2-1)

`Idempotency-Key` is an Item Structured Header Field \[[RFC9651](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC9651)\]. Its value MUST be a String (Section 3.3.3 of \[[RFC9651](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC9651)\]).[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.1-1)

The idempotency key MUST be unique and MUST NOT be reused with another request with a different request payload.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.2-1)

An idempotency key is an opaque value. A resource MAY define what makes a key unique, and clients sending requests to that resource need to generate keys accordingly. Unless the resource defines otherwise, two keys are considered the same only if their values match exactly.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.2-2)

For example, a resource could require keys that combine a tenant identifier with a request number that is unique within that tenant:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.2-3)

Idempotency-Key: "tenant-4821:1007"

Such keys are predictable; see [Section 5](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#security-considerations) for how a resource can prevent keys from being guessed.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.2-5)

It is RECOMMENDED that a UUID \[[RFC9562](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC9562)\] or a similar random identifier be used as an idempotency key.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.2-6)

The following example shows an idempotency key whose value is a UUID \[[RFC9562](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC9562)\]:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.2-7)

Idempotency-Key: "8e03978e-40d5-43e8-bc93-6894a57f9324"

The resource MAY require time based idempotency keys to be able to purge or delete a key upon its expiry. The resource SHOULD define such expiration policy and publish it in the documentation.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.3-1)

A resource MAY compute a fingerprint of the request payload and store it together with the idempotency key, in order to detect a key being reused with a different request. A resource that does so SHOULD document it.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-1)

When a request arrives with an idempotency key that has been seen before, a resource that uses fingerprints handles it as follows:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-2)

- If the fingerprint matches, the request is a duplicate and is handled as described in [Section 2.6](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#idempotency-enforcement).[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-3.1.1)
- If the fingerprint does not match, the resource fails the request as described in [Section 2.7](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#error-handling) and does not return the result of the original request.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-3.2.1)

A resource that does not use fingerprints cannot detect a key reused with a different payload, and handles such a request as a duplicate.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-4)

Requests that carry different idempotency keys are distinct requests and are each processed, even if their fingerprints match.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-5)

How the fingerprint is computed is up to the resource; for example:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-6)

- Checksum of the entire request payload.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-7.1.1)
- Checksum of selected element(s) in the request payload.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-7.2.1)
- Field value match for each field in the request payload.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-7.3.1)
- Field value match for selected element(s) in the request payload.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-7.4.1)
- Request digest/signature.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-7.5.1)

If the fingerprint covers only part of the payload, requests that differ only outside that part are treated as the same request.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.4-8)

Clients of HTTP API requiring idempotency SHOULD understand the idempotency related requirements as published by the server and use an appropriate algorithm to generate idempotency keys.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.5.1-1)

Clients MAY choose to send an Idempotency-Key field with any valid value to indicate the user's intent is to only perform this action once. Without a priori knowledge, a general client cannot assume the server will respect this request.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.5.1-2)

For each request, a client SHOULD:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.5.1-3)

- Send a unique idempotency key in the HTTP `Idempotency-Key` request header field.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.5.1-4.1.1)

Resources SHOULD document their idempotency-related behavior, including any expiration policy. A resource is responsible for managing the lifecycle of the idempotency key.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.5.2-1)

For each request, a server SHOULD:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.5.2-2)

- Identify idempotency key from the HTTP `Idempotency-Key` request header field.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.5.2-3.1.1)
- Generate idempotency fingerprint if required.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.5.2-3.2.1)
- Enforce idempotency (see below)[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.5.2-3.3.1)

- First time request (idempotency key and fingerprint has not been seen)[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.6-1.1.1)
The resource SHOULD process the request normally and respond with an appropriate response and status code.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.6-1.1.2)
- Duplicate request (idempotency key and fingerprint has been seen)[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.6-1.2.1)
Retry[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.6-1.2.2)
The request was retried after the original request completed. The resource SHOULD respond with a response consistent with the request being completed according to the user's intent.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.6-1.2.3)
Concurrent Request[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.6-1.2.4)
The request was retried before the original request completed. The resource SHOULD respond with a resource conflict error. See Error Scenarios for details.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.6-1.2.5)

If the `Idempotency-Key` request header is missing for a documented idempotent operation requiring this header, the resource SHOULD reply with an HTTP `400` status code with body containing a link pointing to relevant documentation. The following example shows an error response describing the problem using \[[RFC9457](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC9457)\].[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.7-1)

Alternately, using the HTTP header `Link`, the client can be informed about the error as shown below.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.7-3)

If there is an attempt to reuse an idempotency key with a different request payload, the resource SHOULD reply with an HTTP `422` status code with body containing a link pointing to relevant documentation. The status code `422` is defined in Section 15.5.21 of \[[RFC9110](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC9110)\].[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.7-5)

The server can also inform the client by using the HTTP header `Link` as shown below.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.7-7)

If the request is retried, while the original request is still being processed, the resource SHOULD reply with an HTTP `409` status code with body containing problem description.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.7-9)

Or, alternately using the HTTP header `Link` pointing to the relevant documentation[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.7-11)

Error scenarios above describe the status of failed idempotent requests after the resource processes them. Clients MUST correct the requests (with the exception of 409 where no correction is required) before performing a retry operation, or the resource MUST fail the request and return one of the above errors.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.7-13)

For other 4xx/5xx errors, such as 401, 403, 500, 502, 503, 504, 429, or any other HTTP error code that is not listed here, the client SHOULD act appropriately by following the resource's documentation.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-2.7-14)

Note to RFC Editor: Please remove this section before publication.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-1)

This section records the status of known implementations of the protocol defined by this specification at the time of posting of this Internet-Draft, and is based on a proposal described in \[[RFC7942](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#RFC7942)\].  The description of implementations in this section is intended to assist the IETF in its decision processes in progressing drafts to RFCs.  Please note that the listing of any individual implementation here does not imply endorsement by the IETF. Furthermore, no effort has been spent to verify the information presented here that was supplied by IETF contributors.  This is not intended as, and must not be construed to be, a catalog of available implementations or their features.  Readers are advised to note that
other implementations may exist.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-2)

According to RFC 7942, "this will allow reviewers and working groups to assign due consideration to documents that have the benefit of running code, which may serve as evidence of valuable experimentation and feedback that have made the implemented protocols more mature. It is up to the individual working groups to use this information as they see fit".[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-3)

Organization: Stripe[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-4)

- Description: Stripe uses custom HTTP header named `Idempotency-Key`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-5.1.1)
- Reference:  https://stripe.com/docs/idempotency[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-5.2.1)

Organization: Adyen[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-6)

- Description: Adyen uses custom HTTP header named `Idempotency-Key`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-7.1.1)
- Reference: https://docs.adyen.com/development-resources/api-idempotency/[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-7.2.1)

Organization: Dwolla[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-8)

- Description: Dwolla uses custom HTTP header named `Idempotency-Key`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-9.1.1)
- Reference: https://docs.dwolla.com/[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-9.2.1)

Organization: Interledger[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-10)

- Description: Interledger uses custom HTTP header named `Idempotency-Key`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-11.1.1)
- Reference: https://github.com/interledger/[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-11.2.1)

Organization: WorldPay[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-12)

- Description: WorldPay uses custom HTTP header named `Idempotency-Key`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-13.1.1)
- Reference: https://developer.worldpay.com/docs/wpg/idempotency[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-13.2.1)

Organization: Yandex[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-14)

- Description: Yandex uses custom HTTP header named `Idempotency-Key`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-15.1.1)
- Reference: https://cloud.yandex.com/docs/api-design-guide/concepts/idempotency[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-15.2.1)

Organization: http4s.org[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-16)

- Description: Http4s is a minimal, idiomatic Scala interface for HTTP services.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-17.1.1)
- Reference: https://github.com/http4s/http4s[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-17.2.1)

Organization: Finastra[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-18)

- Description: Finastra uses custom HTTP header named `Idempotency-Key`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-19.1.1)
- Reference: https://developer.fusionfabric.cloud/[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-19.2.1)

Organization: Datatrans[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-20)

- Description: Datatrans focuses on the technical processing of payments, including hosting smart payment forms and correctly routing payment information.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-21.1.1)
- Reference: https://docs.datatrans.ch/docs/api-endpoints[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4-21.2.1)

This is a list of implementations that implement the general concept, but do so using different mechanisms:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-1)

Organization: Django[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-2)

- Description: Django uses custom HTTP header named `HTTP_IDEMPOTENCY_KEY`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-3.1.1)
- Reference:  https://pypi.org/project/django-idempotency-key[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-3.2.1)

Organization: Chargebee[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-4)

- Description: Chargebee uses custom HTTP header named `chargebee-idempotency-key`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-5.1.1)
- Reference: https://apidocs.chargebee.com/docs/api/idempotency[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-5.2.1)

Organization: Twilio[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-6)

- Description: Twilio uses custom HTTP header named `I-Twilio-Idempotency-Token` in webhooks[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-7.1.1)
- Reference: https://www.twilio.com/docs/usage/webhooks/webhooks-connection-overrides[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-7.2.1)

Organization: PayPal[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-8)

- Description: PayPal uses custom HTTP header named `PayPal-Request-Id`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-9.1.1)
- Reference:  https://developer.paypal.com/docs/business/develop/idempotency[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-9.2.1)

Organization: RazorPay[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-10)

- Description: RazorPay uses custom HTTP header named `X-Payout-Idempotency`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-11.1.1)
- Reference: https://razorpay.com/docs/razorpayx/api/idempotency/[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-11.2.1)

Organization: OpenBanking[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-12)

- Description: OpenBanking uses custom HTTP header called `x-idempotency-key`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-13.1.1)
- Reference: https://openbankinguk.github.io/read-write-api-site3/v3.1.6/profiles/read-write-data-api-profile.html#request-headers[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-13.2.1)

Organization: Square[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-14)

- Description: To make an idempotent API call, Square recommends adding a property named `idempotency_key` with a unique value in the request body.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-15.1.1)
- Reference: https://developer.squareup.com/docs/build-basics/using-rest-api[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-15.2.1)

Organization: Google Standard Payments[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-16)

- Description: Google Standard Payments API uses a property named `requestId` in request body in order to provide idempotency in various use cases.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-17.1.1)
- Reference: https://developers.google.com/standard-payments/payment-processor-service-api/rest/v1/TopLevel/capture[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-17.2.1)

Organization: BBVA[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-18)

- Description: BBVA Open Platform uses custom HTTP header called `X-Unique-Transaction-ID`[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-19.1.1)
- Reference: https://bbvaopenplatform.com/apiReference/APIbasics/content/x-unique-transaction-id[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-19.2.1)

Organization: WebEngage[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-20)

- Description: WebEngage uses custom HTTP header called `x-request-id` to identify webhook POST requests uniquely to achieve events idempotency.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-21.1.1)
- Reference: https://docs.webengage.com/docs/webhooks[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-4.1-21.2.1)

This section is meant to inform developers, information providers,
and users of known security concerns specific to the idempotency keys.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-5-1)

Resources that do not implement strong idempotency keys, such as UUIDs, or have appropriate controls to validate the idempotency keys, could be victim to various forms of security attacks from malicious clients:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-5-2)

- Injection attacks - When the resource does not validate the idempotency key in the client request and performs an idempotent cache lookup, there can be security attacks (primarily in the form of injection), compromising the server.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-5-3.1.1)
- Data leaks - When an idempotency implementation allows low entropy keys, attackers MAY determine other keys and use them to fetch existing idempotent cache entries, belonging to other clients.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-5-3.2.1)

To prevent such situations, the specification recommends the following best practices for idempotency key implementation in the resource.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-5-4)

- Establish a fixed format for the idempotency key and publish the key’s specification.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-5-5.1.1)
- Always validate the key as per its published specification before processing any request.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-5-5.2.1)
- On the resource, implement a unique composite key as the idempotent cache lookup key. For example, a composite key MAY be implemented by combining the idempotency key sent by the client with other client specific attributes known only to the resource.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-5-5.3.1)

The first example shows an idempotency-key header field with key value using UUID version 4 scheme:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-6-1)

The second example shows an idempotency-key header field with key value using a random string generator:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#section-6-3)

Idempotency-Key: "clkyoesmbgybucifusbbtdsbohtyuuwz"

- \[RFC2119\]

Bradner, S., "Key words for use in RFCs to Indicate Requirement Levels", BCP 14, RFC 2119, DOI 10.17487/RFC2119, , \<[https://www.rfc-editor.org/rfc/rfc2119](https://www.rfc-editor.org/rfc/rfc2119)>.
- \[RFC8174\]

Leiba, B., "Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words", BCP 14, RFC 8174, DOI 10.17487/RFC8174, , \<[https://www.rfc-editor.org/rfc/rfc8174](https://www.rfc-editor.org/rfc/rfc8174)>.
- \[RFC9110\]

Fielding, R., Ed., Nottingham, M., Ed., and J. Reschke, Ed., "HTTP Semantics", STD 97, RFC 9110, DOI 10.17487/RFC9110, , \<[https://www.rfc-editor.org/rfc/rfc9110](https://www.rfc-editor.org/rfc/rfc9110)>.
- \[RFC9457\]

Nottingham, M., Wilde, E., and S. Dalal, "Problem Details for HTTP APIs", RFC 9457, DOI 10.17487/RFC9457, , \<[https://www.rfc-editor.org/rfc/rfc9457](https://www.rfc-editor.org/rfc/rfc9457)>.
- \[RFC9562\]

Davis, K., Peabody, B., and P. Leach, "Universally Unique IDentifiers (UUIDs)", RFC 9562, DOI 10.17487/RFC9562, , \<[https://www.rfc-editor.org/rfc/rfc9562](https://www.rfc-editor.org/rfc/rfc9562)>.
- \[RFC9651\]

Nottingham, M. and P. Kamp, "Structured Field Values for HTTP", RFC 9651, DOI 10.17487/RFC9651, , \<[https://www.rfc-editor.org/rfc/rfc9651](https://www.rfc-editor.org/rfc/rfc9651)>.

- \[RFC7942\]

Sheffer, Y. and A. Farrel, "Improving Awareness of Running Code: The Implementation Status Section", BCP 205, RFC 7942, DOI 10.17487/RFC7942, , \<[https://www.rfc-editor.org/rfc/rfc7942](https://www.rfc-editor.org/rfc/rfc7942)>.

This revision has made the following changes:[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#appendix-A-1)

- Clarified how resources define idempotency key uniqueness[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#appendix-A-2.1.1)
- Relaxed the requirement to document idempotency behavior from MUST to SHOULD[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#appendix-A-2.2.1)
- Clarified optional request fingerprints and duplicate-request handling[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#appendix-A-2.3.1)

The authors would like to thank Mark Nottingham for his support for this Internet Draft. We would like to acknowledge that this draft is inspired by Idempotency related patterns described in API documentation of [PayPal](https://github.com/paypal/api-standards/blob/master/patterns.md#idempotency) and [Stripe](https://stripe.com/docs/idempotency) as well as Internet Draft on [POST Once Exactly](https://tools.ietf.org/html/draft-nottingham-http-poe-00) authored by Mark Nottingham.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#appendix-B-1)

The authors take all responsibility for errors and omissions.[¶](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html#appendix-B-2)
