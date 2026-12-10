---
document_id: g07-017
title: 'CPMI PIE Task Team 3 — Fostering ISO 20022 Harmonisation: Phase III conclusions (May 2026)'
group: G07
group_title: Payment Messaging Standards
also_in:
- G05
source: CPMI Payments Interoperability and Extension Taskforce (via ECB AMI-Pay)
regulator: CPMI
jurisdiction: GLOBAL
doc_type: report
tier: 1B
status: reference
effective_date: 2026-05
licence: public
source_url: https://www.ecb.europa.eu/paym/groups/shared/docs/ab206-ami-pay-2026-05-05-3.1-fostering-iso20022-harmonisation.pdf
format: pdf
page_count: 8
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 114defe737516c0f876d6033c0155e52a879e6ae3b2befbe9af1fc674c1bf2e3
converter: pymupdf4llm/2.0
tags:
- cpmi
- g07
- global
- iso20022
- report
---

# CPMI PIE Task Team 3 — Fostering ISO 20022 Harmonisation: Phase III conclusions (May 2026)

> **Publisher:** CPMI Payments Interoperability and Extension Taskforce (via ECB AMI-Pay) · **Jurisdiction:** GLOBAL · **Type:** report · **Tier:** 1B · **Status:** reference · **Date:** 2026-05  
> **Source:** <https://www.ecb.europa.eu/paym/groups/shared/docs/ab206-ami-pay-2026-05-05-3.1-fostering-iso20022-harmonisation.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 8 · **Original:** [g07-017-cpmi-pie-task-team-3-fostering-iso-20022-harmonisation-phase.pdf](../originals/g07-017-cpmi-pie-task-team-3-fostering-iso-20022-harmonisation-phase.pdf)  
> Industry task team status on obstacles to adopting the CPMI harmonised requirements and transition to effective use

---

<!-- page 1 -->

Payments Interoperability and Extension (PIE) Task Team #3 Fostering ISO 20022 Harmonisation

_Status of Phase III Conclusions and Transition to Effective Use_

May 2026

<!-- page 2 -->

Key Developments Clarifications reduced ambiguity without raising new implementation expectations

While reviewing the current alignment status and market roadmaps towards 2027, as outlined in the January 2025 report, the PIE TT3 also considered relevant industry developments and feedback . In this context, the PIE TT3 engaged closely with the ISO 20022 Harmonisation Panel to support consistent interpretation of the minimum data requirements. This collaboration  has led to clarification notes on selected items, which in turn inform the evolving alignment landscape.

|1|To use the appropriate ISO 20022<br>message for a particular business<br>function<br>Requirement|Initial<br>Assessment|Updated<br>status|Clarification<br>The Harmonisation Panel clarified that CPMI does not<br>expect market infrastructures to introduce E&I<br>messages where such functionality is not currently<br>supported and there is no established market demand.|
|---|---|---|---|---|
|4|To use a common time convention<br>across all ISO 20022 messages<br>associated with cross-border<br>payments|||Requirement #4 was clarified to apply exclusively to the<br>format of timestamps in the message payload. It does<br>not apply to Business Application Headers used for<br>routing or internal processing|
|8 & 9|To use a unique and structured<br>identification of all financial<br>institutions & entities involved|||The Legal Entity Identifier (LEI) remains an optional<br>additional data element for identifying financial<br>institutions and other legal entities|

<!-- page 3 -->

Key Deliverable Updated report  incorporating industry feedback and clarification notes

<!-- page 4 -->

Progress Update Snapshot of convergence across market infrastructures

<!-- Start of picture text -->
Current Alignment Status Expected Alignment Status 2027<br>CBPR+ CBPR+<br>CIPS CIPS<br>T2/Euro1 T2/Euro1<br><!-- End of picture text -->

<!-- page 5 -->

# From Alignment to Effective Use

Following the publication of the updated report, PIE TT3 has launched a new phase of work focusing on regulatory reporting and the consistent use of selected ISO 20022 data elements and external codes sets to support effective implementation and global alignment.

PIE TT3, Fostering ISO 20022 harmonisation, May 2026

<!-- page 6 -->

# Usage Template

<!-- Start of picture text -->
Service Level<br>Local Instrument<br>Category Purpose<br>Purpose<br>Regulatory Reporting<br><!-- End of picture text -->

<!-- page 7 -->

# Progress Update

Coverage reflects early-phase data capture and iterative validation cycles

<!-- Start of picture text -->
Total markets in scope In final validation<br>75 5<br>48<br>28%<br>Markets<br>covered<br>remaining<br><!-- End of picture text -->

Key challenges observed

Access to authoritative local information Regulatory requirements and operational practices are often not fully documented and require validation through local market contacts. Distributed and specialised expertise Effective analysis requires combining deep local operational knowledge with cross-standard (ISO 20022) expertise, which is rarely concentrated in one role. Uneven ability to leverage external networks Contributors differ in their access to, or confidence in engaging with, external stakeholders needed for market validation. Risk of local “tunnel view” Local experts may fully understand domestic requirements but may not always identify tensions or misalignments with ISO 20022 without external challenge. Need for iterative validation Multiple validation cycles are typically required to reconcile local practice with ISO concepts (e.g. Purpose vs Category Purpose vs Regulatory Reporting).

<!-- page 8 -->

# Lesson Learned

Although ISO 20022 includes a Regulatory Reporting component, the regulatory objective it supports varies fundamentally across markets

||Regulatory Objective|Description|Example|
|---|---|---|---|
|1|Macro-Economic and FX Supervision<br>Reporting obligations exist and may draw on<br>payment data but are fulfilled outside the<br>payment message.|> Regulatory reporting obligations exist for balance-of-payments, FX monitoring, or<br>exchange-control purposes. Selected data elements are required within the payment to<br>support these obligations, while authoritative reporting is fulfilled via dedicated<br>reporting channels outside the payment message.<br>>Key takeaway:Regulatory compliance is achieved via mandated reporting channels; ISO<br>20022 messages may be informational, but are not the primary reporting mechanism.|France, China, South<br>Africa, etc.|
|2|Transaction-Level AML and Sanctions<br>Controls<br>It is driven more by AML, sanctions or<br>supervisory controls, which require<br>information at transaction execution time.|> Greater emphasis is placed on transaction-level controls (AML/CFT, sanctions,<br>supervisory traceability), which often require information before or at execution.<br>As a result, compliance-relevant data is increasingly embedded directly in the<br>payment message, with ISO elements, such as Category Purpose, Purpose, or<br>Regulatory Reporting, used more actively – though not always consistently or in a<br>fully structured way.<br>>Key takeaway:The payment message becomes an integral part of the compliance<br>control framework, not merely a transport mechanism.|Jordan, Philippines,<br>Japan, etc.|
|3|No Domestic Reporting Requirement<br>No regulatory reporting objective is linked<br>to the payment message.|> At domestic payment-system level, no regulatory reporting obligation or specific<br>reporting data requirements are linked to the payment message. While institutions<br>may derive statistical information from execution data, regulatory and statistical<br>reporting is fulfilled outside the payment system, typically at institution level.<br>>Key takeaway:ISO 20022 is treated as a pure payment instruction standard, with<br>regulatory compliance handled elsewhere.|Switzerland, United<br>States, Australia, etc.|

This variation explains why ISO 20022 usage patterns diverge despite a high degree of technical alignment. It also underpins why TT3 focuses not only on standards alignment, but on how ISO elements are actually used in practice.
