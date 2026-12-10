---
document_id: g07-014
title: 'ECB / 4CB — T2 Change Request T2-0188-SYS: Allow fully unstructured postal address format in RTGS messages'
group: G07
group_title: Payment Messaging Standards
also_in:
- G03
source: European Central Bank (TARGET Services)
regulator: ECB
jurisdiction: EU
doc_type: specification
tier: 1B
status: in-force
effective_date: 2026-09
licence: public
source_url: https://www.ecb.europa.eu/paym/target/consolidation/profuse/shared/pdf/ecb.t2cr260903_T2-0188-SYS-Allow-fully-unstructured-postal-address-format-in-RTGS-messages.en.pdf
format: pdf
page_count: 11
retrieved: '2026-12-10'
retrieval_status: OK
sha256: f69f06ec03838238d4e869d915b57190fd3662749f8a5ff481f50c6482ba4521
converter: pymupdf4llm/2.0
tags:
- ecb
- eu
- g07
- rtgs
- specification
---

# ECB / 4CB — T2 Change Request T2-0188-SYS: Allow fully unstructured postal address format in RTGS messages

> **Publisher:** European Central Bank (TARGET Services) · **Jurisdiction:** EU · **Type:** specification · **Tier:** 1B · **Status:** in-force · **Date:** 2026-09  
> **Source:** <https://www.ecb.europa.eu/paym/target/consolidation/profuse/shared/pdf/ecb.t2cr260903_T2-0188-SYS-Allow-fully-unstructured-postal-address-format-in-RTGS-messages.en.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 11 · **Original:** [g07-014-ecb-4cb-t2-change-request-t2-0188-sys-allow-fully-unstructur.pdf](../originals/g07-014-ecb-4cb-t2-change-request-t2-0188-sys-allow-fully-unstructur.pdf)  
> Formal T2 change keeping unstructured addresses beyond Nov 2026 — key evidence of the revised address timeline

---

<!-- page 1 -->

**General Information (Origin of Request)** User Requirements Document (URD) User Detailed Functional Specification (UDFS) User Handbook (UHB)

Other User Functional or Technical Documentation (SYS)

|**Request raised by:**4CB|**Institute:**4CB|**Date**|**raised:**August 2026|
|---|---|---|---|
|**Request title:**Allow fully unstructure<br>messages|d postal address format in RTGS|**Requ**|**est ref. no:**T2-0188-SYS|
|**Request type:**Common|**Classification:**Scope enhance|ment|**Urgency:**Fast-track|
|**1. Legal/business importance param**|**eter:**<br>**2. Market**<br>**Stakeholder**|**imple**<br>**impact**|**mentation efforts parameter –**<br>**:**|
|**3. Operational impact:**|**4. Financial i**|**mpact**|**parameter:**|
|**5. Functional/ Technical impact:**|**6.Interoper**|**ability**|**impact:**|
|**Requestor Category:**4CB|**Status:**4CB|detailed|assessment|

# **Reason for change and expected benefits/business motivation:**

T2 RTGS uses multiple core payments, exception/investigation and reporting messages based on the High-Value Payments System Plus (HVPS Plus) market practice. The reference to HVPS Plus is reflected in the T2 RTGS UDFS as well as in the T2 RTGS message customisation, business rules and annotations published on MyStandards.

HVPS Plus has further developed their market practice benefitting from the experience gained by various ISO 20022 market infrastructures. These market practice changes are to be reflected in the T2 RTGS message portfolio.

To align T2 with the HVPS Plus market practice, an update of HVPS Plus relevant T2 RTGS A2A messages and T2 RTGS U2A screens was requested for T2 R2026.NOV. The Change Request T2-0156-UDFS, which has been implemented and deployed on T2 EAC on 7 August 2026, included the removal of unstructured postal addresses in pacs and camt messages in alignment with the HVPS Plus UG2026 as follows:

|**HVPS**<br>**Plus**|**Category**|**Msg ID**|**Name**|**Description**|
|---|---|---|---|---|
|**CR ID**|||||
|0018|PMPG|pacs.004,<br>pacs.008,<br>pacs.009,<br>pacs.010,<br>camt.029,<br>camt.056|Introduction of Hybrid<br>Postal Address: Part<br>B: Removal of<br>Unstructured Postal<br>Address|Removal of Unstructured Postal Address from all<br>instances of the Postal Address component, across all<br>message types:<br>•<br>All instances of “Town Name” to change multiplicity<br>from [0..1] to [1..1]<br>•<br>All instances of “Country” to change multiplicity from<br>[0..1] to [1..1]<br>•<br>All instances of “Address Line” to change multiplicity<br>from [0..3] to [0..2]<br>•<br>Delete textual rule:<br>`o`<br>HVPSPlus_GracePeriod_Unstructured_TextualR<br>ule<br>`o`<br>HVPSPlus_GracePeriod_Hybrid_TextualRule<br>•<br>Delete relevant formal rules e.g. HV01650|

<!-- page 2 -->

Recent industry discussions have highlighted growing concerns regarding the readiness of parts of the global payments ecosystem to implement the hybrid postal address and the potential risks associated with enforcing mandatory validation requirements in an uncoordinated manner across major infrastructures. Therefore, the market has requested that the Eurosystem aligns the removal of the fully unstructured postal address with corresponding decisions taken by Swift/CBPR+ and other major payment infrastructures. In detail, the fully unstructured format is expected to be allowed on the Swift network and other major payment market infrastructures.

Therefore, this change request proposes to allow fully unstructured postal addresses to be sent to T2 via A2A. It consists of an update in RTGS core payment messages pacs.004, pacs.008, pacs.009, pacs.010, camt.029 and camt.056 messages.

To ensure a timely delivery of this change request in T2 UTEST by end September 2026, it explicitly excludes any change in U2A and business validation rules. Consequently, the RTGS GUI will allow only hybrid or structured postal addresses as of November 2026 according to T2-0156-UDFS. HVPS Plus formal rules related to the grace period of unstructured postal address, which were removed with T2-0156-UDFS, will not be reintroduced (e.g. HV01650).

_____________________________________________________________________________________________ **Description of requested change:**

To maintain straight through processing of the fully unstructured postal address format in a cross-border payment context, the RTGS message customisation is to be adapted to avoid rejection of this format by T2 via A2A. T2 will then be able to process and forward the unstructured postal address data to its participants.

Overview of relevant changes:

# **A2A XSD changes:**

|**RTGS MyStandards**<br>**Change description**|**Msg ID**|**x-path**|
|---|---|---|
|Change the multiplicity of<br>Town Name and Country from<br>[1..1] to [0..1]|pacs.004|PmtRtr/TxInf/ChrgsInf/Agt/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/ChrgsInf/Agt/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/Dbtr/Pty/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/Dbtr/Pty/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/Dbtr/Agt/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/Dbtr/Agt/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/DbtrAgt/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/DbtrAgt/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt1/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt1/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt2/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt2/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt3/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt3/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/IntrmyAgt1/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/IntrmyAgt1/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/IntrmyAgt2/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/IntrmyAgt2/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/IntrmyAgt3/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/IntrmyAgt3/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/CdtrAgt/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/CdtrAgt/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/Cdtr/Pty/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/Cdtr/Pty/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrChain/Cdtr/Agt/FinInstnId/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrChain/Cdtr/Agt/FinInstnId/PstlAdr/Ctry<br>PmtRtr/TxInf/RtrRsnInf/Orgtr/PstlAdr/TwnNm<br>PmtRtr/TxInf/RtrRsnInf/Orgtr/PstlAdr/Ctry|
||pacs.008|FIToFICstmrCdtTrf/CdtTrfTxInf/ChrgsInf/Agt/FinInstnId/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/ChrgsInf/Agt/FinInstnId/PstlAdr/Ctry|

<!-- page 3 -->

||FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt1/FinInstnId/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt1/FinInstnId/PstlAdr/Ctry<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt2/FinInstnId/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt2/FinInstnId/PstlAdr/Ctry<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt3/FinInstnId/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt3/FinInstnId/PstlAdr/Ctry<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt1/FinInstnId/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt1/FinInstnId/PstlAdr/Ctry<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt2/FinInstnId/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt2/FinInstnId/PstlAdr/Ctry<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt3/FinInstnId/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt3/FinInstnId/PstlAdr/Ctry<br>FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/Ctry<br>FIToFICstmrCdtTrf/CdtTrfTxInf/DbtrAgt/FinInstnId/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/DbtrAgt/FinInstnId/PstlAdr/Ctry<br>FIToFICstmrCdtTrf/CdtTrfTxInf/CdtrAgt/FinInstnId/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/CdtrAgt/FinInstnId/PstlAdr/Ctry<br>FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/TwnNm<br>FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/Ctry|
|---|---|
|pacs.009|FICdtTrf/CdtTrfTxInf/PrvsInstgAgt1/FinInstnId/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/PrvsInstgAgt1/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/PrvsInstgAgt2/FinInstnId/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/PrvsInstgAgt2/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/PrvsInstgAgt3/FinInstnId/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/PrvsInstgAgt3/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt1/FinInstnId/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt1/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt2/FinInstnId/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt2/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt3/FinInstnId/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt3/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/Dbtr/FinInstnId/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/Dbtr/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/DbtrAgt/FinInstnId/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/DbtrAgt/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/CdtrAgt/FinInstnId/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/CdtrAgt/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/Cdtr/FinInstnId/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/Cdtr/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/Dbtr/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/Dbtr/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/DbtrAgt/FinInstnId/PstlAdr/Twn<br>Nm<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/DbtrAgt/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt1/FinInstnId/PstlA<br>dr/TwnNm<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt1/FinInstnId/PstlA<br>dr/Ctry<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt2/FinInstnId/PstlA<br>dr/TwnNm<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt2/FinInstnId/PstlA<br>dr/Ctry<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt3/FinInstnId/PstlA<br>dr/TwnNm<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt3/FinInstnId/PstlA<br>dr/Ctry<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt1/FinInstnId/PstlAdr/T<br>wnNm<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt1/FinInstnId/PstlAdr/<br>Ctry<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt2/FinInstnId/PstlAdr/T<br>wnNm|

<!-- page 4 -->

|||FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt2/FinInstnId/PstlAdr/<br>Ctry<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt3/FinInstnId/PstlAdr/T<br>wnNm<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt3/FinInstnId/PstlAdr/<br>Ctry<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/CdtrAgt/FinInstnId/PstlAdr/Twn<br>Nm<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/CdtrAgt/FinInstnId/PstlAdr/Ctry<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/Cdtr/PstlAdr/TwnNm<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/Cdtr/PstlAdr/Ctry|
|---|---|---|
||pacs.010<br>camt.029<br>camt.056|FIDrctDbt/CdtInstr/CdtrAgt/FinInstnId/PstlAdr/TwnNm<br>FIDrctDbt/CdtInstr/CdtrAgt/FinInstnId/PstlAdr/Ctry<br>FIDrctDbt/CdtInstr/Cdtr/FinInstnId/PstlAdr/TwnNm<br>FIDrctDbt/CdtInstr/Cdtr/FinInstnId/PstlAdr/Ctry<br>FIDrctDbt/CdtInstr/DrctDbtTxInf/Dbtr/FinInstnId/PstlAdr/TwnNm<br>FIDrctDbt/CdtInstr/DrctDbtTxInf/Dbtr/FinInstnId/PstlAdr/Ctry<br>FIDrctDbt/CdtInstr/DrctDbtTxInf/DbtrAgt/FinInstnId/PstlAdr/TwnNm<br>FIDrctDbt/CdtInstr/DrctDbtTxInf/DbtrAgt/FinInstnId/PstlAdr/Ctry<br>RsltnOfInvstgtn/CxlDtls/TxInfAndSts/CxlStsRsnInf/Orgtr/PstlAdr/TwnNm<br>RsltnOfInvstgtn/CxlDtls/TxInfAndSts/CxlStsRsnInf/Orgtr/PstlAdr/Ctry<br>FIToFIPmtCxlReq/Undrlyg/TxInf/CxlRsnInf/Orgtr/PstlAdr/TwnNm<br>FIToFIPmtCxlReq/Undrlyg/TxInf/CxlRsnInf/Orgtr/PstlAdr/Ctry|
|Change the multiplicity of<br>Address Line from [0..2] to<br>[0..3]|pacs.004|PmtRtr/TxInf/ChrgsInf/Agt/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/Dbtr/Pty/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/Dbtr/Agt/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/DbtrAgt/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt1/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt2/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt3/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/IntrmyAgt1/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/IntrmyAgt2/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/IntrmyAgt3/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/CdtrAgt/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/Cdtr/Pty/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrChain/Cdtr/Agt/FinInstnId/PstlAdr/AdrLine<br>PmtRtr/TxInf/RtrRsnInf/Orgtr/PstlAdr/AdrLine|
||pacs.008|FIToFICstmrCdtTrf/CdtTrfTxInf/ChrgsInf/Agt/FinInstnId/PstlAdr/AdrLine<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt1/FinInstnId/PstlAdr/AdrLine<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt2/FinInstnId/PstlAdr/AdrLine<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt3/FinInstnId/PstlAdr/AdrLine<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt1/FinInstnId/PstlAdr/AdrLine<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt2/FinInstnId/PstlAdr/AdrLine<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt3/FinInstnId/PstlAdr/AdrLine<br>FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/AdrLine<br>FIToFICstmrCdtTrf/CdtTrfTxInf/DbtrAgt/FinInstnId/PstlAdr/AdrLine<br>FIToFICstmrCdtTrf/CdtTrfTxInf/CdtrAgt/FinInstnId/PstlAdr/AdrLine<br>FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/AdrLine|
||pacs.009|FICdtTrf/CdtTrfTxInf/PrvsInstgAgt1/FinInstnId/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/PrvsInstgAgt2/FinInstnId/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/PrvsInstgAgt3/FinInstnId/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt1/FinInstnId/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt2/FinInstnId/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt3/FinInstnId/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/Dbtr/FinInstnId/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/DbtrAgt/FinInstnId/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/CdtrAgt/FinInstnId/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/Cdtr/FinInstnId/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/Dbtr/PstlAdr/AdrLine<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/DbtrAgt/FinInstnId/PstlAdr/Adr<br>Line<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt1/FinInstnId/PstlA<br>dr/AdrLine|

<!-- page 5 -->

||FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt2/FinInstnId/PstlA<br>dr/AdrLine<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt3/FinInstnId/PstlA<br>dr/AdrLine<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt1/FinInstnId/PstlAdr/<br>AdrLine|
|---|---|
||FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt2/FinInstnId/PstlAdr/<br>AdrLine|
||FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt3/FinInstnId/PstlAdr/<br>AdrLine|
||FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/CdtrAgt/FinInstnId/PstlAdr/Adr<br>Line|
||FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/Cdtr/PstlAdr/AdrLine|
|pacs.010|FIDrctDbt/CdtInstr/CdtrAgt/FinInstnId/PstlAdr/AdrLine<br>FIDrctDbt/CdtInstr/Cdtr/FinInstnId/PstlAdr/AdrLine<br>FIDrctDbt/CdtInstr/DrctDbtTxInf/Dbtr/FinInstnId/PstlAdr/AdrLine<br>FIDrctDbt/CdtInstr/DrctDbtTxInf/DbtrAgt/FinInstnId/PstlAdr/AdrLine|
|camt.029|RsltnOfInvstgtn/CxlDtls/TxInfAndSts/CxlStsRsnInf/Orgtr/PstlAdr/AdrLine|
|camt.056|FIToFIPmtCxlReq/Undrlyg/TxInf/CxlRsnInf/Orgtr/PstlAdr/AdrLine|

# **Editorial items, i.e. changes in MySt ‘annotations’ (incl. textual rules)**

|**MyStandards Change**<br>**description**|**Msg ID**|**x-path**|
|---|---|---|
|**Reintroduce textual rules**<br>**from PostalAddress**<br>**elements:**<br>**HVPSPlus_Grace**<br>**Period_Unstructured_Textu**<br>**alRule:**<br>**If PostalAddress is present**<br>**and if no other element than**<br>**AddressLine is present,**<br>**then every occurrence of**|pacs.004|PmtRtr/TxInf/ChrgsInf/Agt/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrChain/Dbtr/Pty/PstlAdr<br>PmtRtr/TxInf/RtrChain/Dbtr/Agt/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrChain/DbtrAgt/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt1/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt2/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrChain/PrvsInstgAgt3/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrChain/IntrmyAgt1/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrChain/IntrmyAgt2/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrChain/IntrmyAgt3/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrChain/CdtrAgt/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrChain/Cdtr/Pty/PstlAdr<br>PmtRtr/TxInf/RtrChain/Cdtr/Agt/FinInstnId/PstlAdr<br>PmtRtr/TxInf/RtrRsnInf/Orgtr/PstlAdr|
|**AddressLine must not**<br>**exceed 35 characters.**<br>**HVPSPlus_Grace**<br>**Period_Hybrid_TextualRule:**|pacs.008|FIToFICstmrCdtTrf/CdtTrfTxInf/ChrgsInf/Agt/FinInstnId/PstlAdr<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt1/FinInstnId/PstlAdr<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt2/FinInstnId/PstlAdr<br>FIToFICstmrCdtTrf/CdtTrfTxInf/PrvsInstgAgt3/FinInstnId/PstlAdr<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt1/FinInstnId/PstlAdr<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt2/FinInstnId/PstlAdr<br>FIToFICstmrCdtTrf/CdtTrfTxInf/IntrmyAgt3/FinInstnId/PstlAdr<br>|
|**If AddressLine is present**<br>**and any other**<br>**PostalAddress element(s)**<br>||FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr<br>FIToFICstmrCdtTrf/CdtTrfTxInf/DbtrAgt/FinInstnId/PstlAdr<br>FIToFICstmrCdtTrf/CdtTrfTxInf/CdtrAgt/FinInstnId/PstlAdr<br>FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr|
|**are present, then TownName**<br>**and Country are mandatory**<br>**in PostalAddress, and**<br>**maximum of two**<br>**occurrences of AddressLine**<br>**are allowed.**|pacs.009|FICdtTrf/CdtTrfTxInf/PrvsInstgAgt1/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/PrvsInstgAgt2/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/PrvsInstgAgt3/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt1/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt2/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/IntrmyAgt3/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/Dbtr/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/DbtrAgt/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/CdtrAgt/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/Cdtr/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/Dbtr/PstlAdr<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/DbtrAgt/FinInstnId/PstlAdr|

<!-- page 6 -->

||FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt1/FinInstnId/PstlA<br>dr<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt2/FinInstnId/PstlA<br>dr<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/PrvsInstgAgt3/FinInstnId/PstlA<br>dr<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt1/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt2/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/IntrmyAgt3/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/CdtrAgt/FinInstnId/PstlAdr<br>FICdtTrf/CdtTrfTxInf/UndrlygCstmrCdtTrf/Cdtr/PstlAdr|
|---|---|
|pacs.010|FIDrctDbt/CdtInstr/CdtrAgt/FinInstnId/PstlAdr<br>FIDrctDbt/CdtInstr/Cdtr/FinInstnId/PstlAdr<br>FIDrctDbt/CdtInstr/DrctDbtTxInf/Dbtr/FinInstnId/PstlAdr<br>FIDrctDbt/CdtInstr/DrctDbtTxInf/DbtrAgt/FinInstnId/PstlAdr|
|camt.029|RsltnOfInvstgtn/CxlDtls/TxInfAndSts/CxlStsRsnInf/Orgtr/PstlAdr|
|camt.056|FIToFIPmtCxlReq/Undrlyg/TxInf/CxlRsnInf/Orgtr/PstlAdr|

The activation time of the CR during the business day schedule is of fundamental importance. To avoid an activation of the messages during a running business day (i.e. there would be two different message version used before and after the maintenance window), software deployment and activation of the new messages should both happen between End of Day and Start of Day from Friday night to Saturday morning.

No change in U2A or business validation rules ~~on MyStandards i~~ s foreseen with this change request.

The message changes described above are to be implemented in T2 R2026.NOV and will remain valid until a new requirement will be raised via change request to update them again.

_____________________________________________________________________________________________ **Submitted annexes / related documents:**

_____________________________________________________________________________________________ **Proposed wording for the Change request:**

_____________________________________________________________________________________________ **High level description of Impact:**

_____________________________________________________________________________________________ **Impacts on other projects and products:**

_____________________________________________________________________________________________ **Outcome/Decisions:**

TBC

<!-- page 7 -->



<!-- page 8 -->

||||**Process**|**User**<br>**Interaction**|**Business**<br>**Data**<br>**Definition**|**Non-**<br>**functional**<br>**Requirements**|
|---|---|---|---|---|---|---|
|||CLM Payment Order|||||
||**AL**|CLM Liquidity Transfer<br>Order|||||
|**CLM)**|**GENER**|CLM Liquidity<br>Reservation|||||
|**ENT (**||Modify Credit Line|||||
|**AGEM**|**ES**|Connected Payments|||||
|**MAN**|**RVIC**|Overnight Deposit|||||
|**ITY**|**K SE**|Marginal Lending|||||
|**AL LIQID**|**AL BAN**|Minimum Reserve<br>Management|||||
|**CENTR**|**CENTR**|EoD General Ledger<br>Files|||||
|**S)**||RTGS Payment Order|**X**||||
|**(RTG**||Queue Management|||||
|**EMENT**||RTGS Liquidity Transfer<br>Order|||||
|**SETTL**|**AL**|RTGS Liquidity<br>Reservation|||||
|**E GROSS**|**GENER**|RTGS Services for<br>Ancillary Systems (AS)|||||
|**REAL-TIM**|**CB**<br>**SER-**<br>**VICES**||||||
|||ESMIG|||||
|**ENTS**||CRDM|||||
|**MPON**||Business Day|||||
|**CO**||User Roles and Access|||||
|**COMMON**|**AL**|Information and<br>Reporting|||||
||**GENR**|Data Warehouse<br>Services|||||

<!-- page 9 -->

|||Billing|
|---|---|---|
|**TRAL**<br>**K**|**VICES**|Legal Archiving|
|**CEN**<br>**BAN**|**SER**|Contingency Settlement|

**Impact on major documentation**

|**Document**|**Chapter**|**Change**|
|---|---|---|
|Impacted UDFS<br>chapter|**RTGS**<br>Catalogue of messages|MyStandards links to be updated|
|Impacted IDFS<br>chapter|||
|IDFS Screens|||
||**MyStandards**<br>RTGS||
|Additional<br>deliveries for<br>Message<br>Specification<br>(UDFS,<br>MyStandards,<br>MOP<br>contingency<br>templates)|Update of collection RTGS guidelines:<br>pacs.004<br>pacs.008<br>pacs.009<br>pacs.010<br>camt.029<br>camt.056|Change of XSDs and addition of textual rules<br>for ‘Grace Period’ (see details and xpaths<br>above)<br>Update of binding XSDs for T2 R2026.NOV|
|UHB|||
|Impacted DTS<br>chapter|||
|Internal training<br>materials|||
|External training<br>materials|||

<!-- page 10 -->

|Other impacted<br>documentation||
|---|---|
|Impacted GDPR<br>message/ screen<br>fields||
|Configuration<br>Guide||
|Other||
|documentations||
|Links with other requests||
|Links<br>Reference|Title|

**<mark>O</mark> VERVIEW OF THE IMPACT OF THE REQUEST ON THE** **<mark>T2</mark> SYSTEM AND ON THE PROJECT**

**Summary of functional, development, infrastructure and migration impacts**

**RTGS:**

Schema changes in RTGS according to the description part of the CR above.

Reintroduction of textual rules for ‚Grace Period‘ in usage guidelines on MyStandards.

Further considerations:

Update of binding XSDs and related communication (including to NSP).

Update of MyStandards links in the UDFS in view of the final SDD publication in September 2026.

The business validation rules deleted with CR-156 will not be restored. Therefore the respective Xpath will not be validated as before the changes of CR-156. (This also includes the validation rules ensuring that when some structured address Information is provided there must be at least some input in either Town Name and Country or the Address Line. Without this validation rule and the multiplicity of [0..1] for Town Name and Country, participants may now send Postal Addresses which would have been flagged as an error prior to CR156.)

Further no adaptions in GUI will be done for the above described solution, i.e. the status quo after implementation of CR-156 will be kept.

Impact on other TARGET Services

T2S: no impact

TIPS: no impact

ECMS: no impact

Summary of project risk

<!-- page 11 -->

The late changes of RTGS core messages XSDs and the limited analysis and implementation time of this solution might increase the risk of unforeseen side effects and bugs in general which could compromise smooth running of payment processing in RTGS

There is a regression-risk that the T2 DWH will not be able to process data on the first PROD day of T2 R2026.NOV. Also, the absence of a full test environment for T2 R2026.NOV software version as of midSeptember causes a small risk.

Security analysis

No adverse effect has been identified during security assessment
