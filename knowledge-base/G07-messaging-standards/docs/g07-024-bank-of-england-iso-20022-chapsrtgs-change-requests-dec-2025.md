---
document_id: g07-024
title: 'Bank of England — ISO 20022 CHAPS/RTGS change requests (Dec 2025) for November 2026: CHAPS Direct Participants'
group: G07
group_title: Payment Messaging Standards
also_in:
- G03
source: Bank of England
regulator: BOE
jurisdiction: GB
doc_type: specification
tier: 1C
status: in-force
effective_date: 2026-11
licence: public
source_url: https://www.bankofengland.co.uk/-/media/boe/files/payments/change-request/iso20022-change-request-dec25-for-nov26-chaps-direct-participants.pdf
format: pdf
page_count: 27
retrieved: '2026-12-10'
retrieval_status: OK
sha256: a1c8324070b982b60a8acc8e3f2005f28f41ccfce73ee32b09aa7a253a097fde
converter: pymupdf4llm/2.0
tags:
- boe
- g07
- gb
- iso20022
- rtgs
- specification
---

# Bank of England — ISO 20022 CHAPS/RTGS change requests (Dec 2025) for November 2026: CHAPS Direct Participants

> **Publisher:** Bank of England · **Jurisdiction:** GB · **Type:** specification · **Tier:** 1C · **Status:** in-force · **Date:** 2026-11  
> **Source:** <https://www.bankofengland.co.uk/-/media/boe/files/payments/change-request/iso20022-change-request-dec25-for-nov26-chaps-direct-participants.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 27 · **Original:** [g07-024-bank-of-england-iso-20022-chapsrtgs-change-requests-dec-2025.pdf](../originals/g07-024-bank-of-england-iso-20022-chapsrtgs-change-requests-dec-2025.pdf)  
> Consolidated schema changes for the Nov 2026 CHAPS/RTGS ISO 20022 release (incl. address-related rules)

---

<!-- page 1 -->

# **ISO 20022 Change Management – November 2026: CHAPS DPs**

**Planned changes as at 19 December 2025**

We have committed to annual upgrades to the ISO 20022 messages used in CHAPS and RTGS. This document contains the consolidated set of schema changes planned for inclusion in the CHAPS and RTGS ISO 20022 release scheduled for November 2026, relevant to CHAPS Direct Participants including Net Settlement participants.<sup>1</sup> This is an updated version of this document, first shared on 25 July 2025, following feedback from participants on change being driven by the Bank and further work by CBPR+ and HVPS+ to refine their change list.

We are sharing this information now so that organisations engaged in processing CHAPS and RTGS messages have visibility of the list of changes being planned as documented in our **<u>Change Management Framework</u>** and can continue to prepare for change implementation in November 2026 **.**

This list includes changes to ensure continued interoperability with the Swift correspondent banking network (through CBPR+) and other high value payment systems (through HVPS+) as well as specific alterations we have identified ourselves or had requested by participants up to 1 April 2025.<sup>2</sup> Any requests received after 1 April 2025 will be considered for 2027 or later, and are detailed in the backlog.

Given the amount of ongoing change in CHAPS, RTGS and other payment systems, we are prioritising changes which support international alignment; these are those changes in the “Mandatory changes and Interoperability changes” tables. Note that there have been a small number of changes to these tables since July 2025, reflecting ongoing work by CBPR+ and HVPS+ to refine the list of changes.

> 1 We have published three versions of this document.  For CHAPS Direct Participants including Net Settlement participants, for Payment System Operators, and for Non-CHAPS Account Holders including Net Settlement participants.

> 2 This deadline reflects the need for message changes to go through the ISO 20022 message change evaluation and registration processes.

<!-- page 2 -->

We also share information about other changes we are planning to deliver in the section “Other Changes – planned for 2026”. Note that there have been some changes since July 2025 reflecting further work we have undertaken on our change capacity, and feedback from participants on prioritisation.

The changes which we do not plan to deliver in 2026 but which remain on our backlog are also shared, for visibility and for any necessary early planning beyond 2026 (in “Change Backlog – not included in 2026”). In particular we note, relevant for Payment System Operators and participants in deferred net settlement schemes, that we will not deliver the planned changes to the pacs.029, camt.054 and camt.053 to provide an optional reference field for individual movements within the settlement request in 2026 – this will however remain on our backlog for further consideration for future years. Please also note that our expectation is that changes for the November 2027 release will be mostly focused on the planned ISO 20022 base message upgrade.

We would suggest that this is reviewed by both your business and technical teams. RTGS participants should also share this document with relevant vendors and service providers where applicable to inform their response.

We are intending to share the draft schemas and technical guidance supporting these changes in late January 2026. These will be available via **<u>MyStandards</u>** .

### **Summary of proposed changes**

<mark>The tables below set out the change requests proposed for implementation in November 2026. The changes impact the machine-readable schema (xsd) files in MyStandards that form part of the Swift validation libraries that the Bank and participants use to validate CHAPS, RTGS and net settlement messages.</mark>

- The majority of changes proposed for 2026 are corrections, updates and <mark>additions to the existing CHAPS and RTGS ISO 20022 message schemas, aligning with the schema changes internationally with CBPR+ and HVPS+, and correcting previous misalignment.</mark>

- <mark>We are also planning introduction of new message types within RTGS, where participants will be able to request intraday camt.052.001 liquidity reports through the camt.060.001 Request message, and also the ability to cancel unsettled, and in particular forward dated and timed, CHAPS payments through the camt.056.001 payment cancellation request. The accompanying camt.029.001 resolution of investigation will be sent by RTGS in confirmation.</mark>

<!-- page 3 -->

- All proposed changes have been assigned an impact categorisation – definitions for this are in **<u>Annex A</u>** <u>. This includes setting out whether these are</u> new messages, changes to existing messages or changes to technical guidance. We have updated the table to identify the specific messages that we expect to be impacted by these changes.

- Within the part of the table “Other Changes – planned for 2026”, we have narrowed down the list shared in July 2025 reflecting both our internal capacity constraints and industry feedback. In particular we note, relevant for Payment System Operators and participants in deferred net settlement schemes, that we will not deliver the planned changes to the pacs.029, camt.054 and camt.053 to provide an optional reference field for individual movements within the settlement request in 2026 – this will however remain on our backlog for further consideration for future years.

- The “Change backlog – not included in 2026” gives visibility of requested changes we are not progressing in 2026, but which we will revisit for delivery in future years.

- Information on timelines outlining this process and provisional dates is documented in our **<u>Change Management Framework</u>** <u>.</u>

Please read the document carefully to understand how the changes may impact you. We have provided information about which messages are expected to be impacted. Where an impacted message type is not specifically listed, this may be because the proposed change impacts multiple messages or is relevant to technical documentation. You should consult your message sets and documentation to establish impact where necessary.

References are included for changes that are due to interoperability requirements as follows.

<!-- page 4 -->

|**Source of change**|**Example**|
|---|---|
|High Value Payments System (HVPS+) usage<br>guideline templates|HVPS+ CR0007 part A & part B|
|Cross Border Payments and Reporting Plus<br>(CBPR+) usage guidelines|CBPR+ CR000028|
|Committee on Payments and Market|CPMI requirement 4|
|Infrastructures (CPMI) data requirements for<br>cross border payments||

**<u>Annex B</u>** contains a list of all messages used in CHAPS and RTGS for information.

<!-- page 5 -->

## **Change requests in detail**

The change requests listed here are updated from the indicative scope shared in July 2025 and should be considered the planned scope.  It is possible that further changes may need to be made, particularly if CBPR+ and HVPS+ finalise their changes.  We plan to share draft schemas and technical guidance in MyStandards in late January 2026.   The final package will be shared at beginning April 2026.

### **Mandatory changes**

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|Update usage identifier version where any<br>changes are made to a CHAPS/RTGS<br>schema (message). This change is required<br>by the SwiftNet InterAct network to route and<br>validate CHAPS/RTGS messages.<br>Where a schema is changed the Usage<br>Identifier assigned to the schema within the<br>CHAPS/RTGS Collection in MyStandards will<br>have its version incremented by 1. The<br>business Service element [/AppHdr/BizSvc]<br>within the Business Application header (BAH)<br>must carry the same value as the Usage<br>Identifier.|admi.004 Funds_Queue_Status_Message)<br>admi.004 RTGS_Status_Report)<br>camt.052<br>camt.053<br>camt.054 (Cancellation_Advice)<br>camt.054 (Confirmation_of_Liquidity_Decrease)<br>camt.054 (Confirmation_of_Liquidity_Increase)<br>camt.054 (Liquidity_Pre_Advice)<br>camt.060<br>mirs.095<br>head.001<br>pacs.002<br>pacs.004<br>pacs.008<br>pacs.009|2+|CHAPS direct<br>participants<br>Net settlement<br>participants|

<!-- page 6 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|For example, from boe.chaps.02 to<br>boe.chaps.03.|pacs.009COV|||
|Documentation update for DP reference only<br>Update the Account Switching Procedures in<br>the CHAPS Operational Reference Manual<br>(CORM) to specify that with the introduction<br>of the admi.024 for one way correspondence<br>in November 2026, the admi.024 Notification<br>of Correspondence can be used to<br>communicate that funds have been forwarded<br>to a beneficiary’s new bank. In line with<br>current practice for the MT199, we expect to<br>update the CORM to provide guidance on<br>populating the Notification Narrative element<br>of the admi.024.|admi.024 (MT199, MT299)<br>camt.110<br>(MT199, MT299) (MT195, MT295)<br>camt.111<br>(MT199, MT299)|3|CHAPS direct<br>participants|
|Update references in the CHAPS Operational<br>Reference Manual (CORM) - we will engage<br>with CHAPS DPs on their specific<br>requirements set out in the annexes:<br>•General communication: MT199 and<br>MT299 are replaced by the admi.024<br>•Exception handling scenarios: MT199<br>request and MT299 request are<br>replaced by the camt.110; MT195<br>query MT295 query are replaced by<br>the camt.110; and MT199 response||||

<!-- page 7 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|and MT299 response are replaced by<br>the camt.111.||||
|Add formal and textual rule(s) to agents and<br>parties to require minimum level of name and<br>address to align with existing 2025 CBPR+<br>and HVPS+ usage guidelines.<br>Note that the below formal and textual rules<br>may change depending on the final CBPR+<br>November 2026 implementation.|pacs.002<br>pacs.004<br>pacs.008<br>pacs.009<br>pacs.009COV|2|CHAPS direct<br>participants|
|Add a formal rule (network validated) to<br>agents “Name and Address must always be<br>present together.”||||
|Add textual rule (not validated) to parties<br>“Organisation Identification/AnyBIC AND<br>(Account Number OR Organisation<br>Identification/Other)”||||
|Add textual rule (not validated) to parties<br>“Name AND ([Structured Address with<br>minimum Town Name & Country (+<br>recommended to add Post code when<br>available)] OR [Hybrid postal address with<br>minimum Town Name and Country (+<br>recommended to add Post code when||||

<!-- page 8 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|available)] AND (Account Number OR<br>Identification: Private or Organisation)”<br>Add textual rules (not validated) to ultimate<br>debtor<br>Name AND [(Structured Postal Address) OR<br>(Hybrid Postal Address) with minimum Town<br>Name & Country - it is recommended to add<br>Post code when available)]||||
|Name AND [(Structured Postal Address) OR<br>(Hybrid Postal Address) with minimum Town<br>Name & Country- it is recommended to add<br>Post code when available] AND<br>(Identification: Private or Organisation)||||
|Add textual rules (not validated) to ultimate<br>creditor<br>Name AND [(Structured Postal Address) OR<br>(Hybrid Postal Address) with minimum Town<br>Name & Country - it is recommended to add<br>Post code when available)]. Other elements<br>are optional, eg Identification: Private or<br>Organisation.||||

<!-- page 9 -->

### **Interoperability changes**

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|CHAPS/RTGS schemas<br>(messages): create and apply new<br>data type pattern restrictions based<br>on ISODateTime, ISODate and<br>ISOTime<br>Modify datatype based on the<br>following ISO types as follows<br>ISODateTime<br>•  allows+14:00 time offset<br>•  Positive dates only<br>•  2-digit day<br>•  2-digit month<br>ISODate<br>•  offset not allowed at all<br>•   Positive dates only<br>•  2-digit day<br>•  2-digit month|admi.004 (Funds_Queue_Status_Message)<br>admi.004_(RTGS_Status_Report)<br>camt.052<br>camt.053<br>camt.054 (Cancellation_Advice)<br>camt.054 (Confirmation_of_Liquidity_Decrease)<br>camt.054(Confirmation_of_Liquidity_Increase)<br>camt.054 (Liquidity_Pre_Advice)<br>camt.060<br>mirs.095<br>head.001<br>pacs.002<br>pacs.004<br>pacs.008<br>pacs.009<br>pacs.009COV|2-|CHAPS direct<br>participants<br>Net settlement<br>participants|
|ISOTime<br>•  allows +14:00 time offset||||
|[See HVPS+, CBPR+ and CPMI<br>requirements:||||

<!-- page 10 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|HVPS+ CR0007 part A & part B<br>CBPR+ CR000028 | CR 003039<br>ISODate||||
|CPMI requirement 4||||
|Remove the Postal Address block<br>in Related Remittance Information<br>because there is no valid use case<br>for this message block.|pacs.008|2+|CHAPS direct<br>participants|
|Remove the following element in<br>pacs.008:<br>/Document/FIToFICstmrCdtTrf/Cdt<br>TrfTxInf/RltdRmtInf/RmtLctnDtls/Ps<br>tlAdr||||
|CBPR+CR000064 | CR 003024||||
|<br>Mandate the use of Type when<br>Proxy element is used to provide<br>additional information about the<br>identification of an account when a<br>proxy identifier is used.|pacs.004<br>pacs.008<br>pacs.009<br>pacs.009COV|2+|CHAPS direct<br>participants|
|HVPS+ CR0009<br>CBPR+CR000026 | CR 003012||||
|<br>[Removed~~] Align requirements for~~<br>~~the identification of parties and~~<br>~~agents across HVPS+ and~~<br>~~CBPR+. ~~|~~pacs.004, pacs.008, pacs.009, pacs.009COV~~<br>~~potential for changes to camt messages~~|~~2+~~|~~CHAPS direct~~<br>~~participants~~<br>~~Non-CHAPS~~<br>~~account holders~~|

<!-- page 11 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|~~Further details will be available in~~<br>~~September when the HVPS+ 2026~~<br>~~technical articulation is finalised.~~<br>~~May not go ahead until 2027 when~~<br>~~HVPS+ and CBPR+ will align.~~|||~~Net settlement~~<br>~~participants~~|
|~~[HVPS+ CR0022]~~||||
|For all parties and agents,<br>Mandate Scheme Name<br>[…/OrgId/Othr/SchmeNm] where<br>Other Identification is used to help<br>identify what the other identification<br>represents<br>Remove the Proprietary<br>[/OrgId/Othr/SchmeNm/Prtry]<br>choice under Scheme Name|pacs.002<br>pacs.004<br>pacs.008<br>pacs.009<br>pacs.009COV|2+|CHAPS direct<br>participants|
|CBPR+ CR000029 | CR 003031<br>HVPS+CR0032||||
|Remove unstructured only<br>address.<br>For every Postal Address message<br>block<br>Make town name and country<br>mandatory<br>Remove GracePeriod formal rules|pacs.002<br>pacs.004<br>pacs.008<br>pacs.009<br>pacs.009 COV|2+|CHAPS direct<br>participants|
|[HVPS+CR0018 Part B]||||

<!-- page 12 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|[Removed~~] Add a formal rule to~~<br>~~restrict the format of the Member~~<br>~~Identification when the Clearing~~<br>~~System Identification is USABA~~<br>~~(9!n for Fedwire Routing Number)~~<br>~~or USPID (6!n for CHIPS Universal~~<br>~~Identifier)~~|~~pacs.002~~<br>~~pacs.004~~<br>~~pacs.008~~<br>~~pacs.009~~<br>~~pacs.009COV~~|~~2+~~|~~CHAPS direct~~<br>~~participants~~|
|~~[CBPR+ CR000082]~~||||
|Removal of Clearing System Id ><br>Proprietary for all agents where it<br>still exists to ensure consistency<br>across the message.|pacs.004|2+|CHAPS direct<br>participants|
|CBPR+CR000005 | CR 003009||||
|<br>Remove Branch Id under Creditor<br>Agent to ensure consistency<br>across the message and avoid<br>misuse of the message block.|pacs.004|2+|CHAPS direct<br>participants|
|HVPS+ CR3034<br>CBPR+CR000042 | CR 003032||||
|Remove Mandate Related<br>Information<br>[/Document/PmtRtr/TxInf/OrgnlTxR<br>ef/MndtRltdInf] because this<br>information is not relevant within a<br>pacs.004<br>CBPR+CR000084 | CR 003111|pacs.004|2+|CHAPS direct<br>participants|

<!-- page 13 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|Improve the wording of the Update<br>Charges Information / Amount<br>recommendation comment to<br>reduce the chance of<br>misinterpretation. This will have no<br>impact on message structure or<br>network validation.<br>Note that the final comment may<br>change slightly based upon the<br>HVPS+ implementation.|pacs.004<br>pacs.008|1|CHAPS direct<br>participants|
|To:<br>It is recommended that all agents<br>document their own charges in the<br>currency of the Interbank<br>Settlement Amount. Existing<br>Charges Information must be<br>carried unchanged along the end-<br>to-end payment chain.||||
|[HVPS+ CR0023]<br>CPMI requirement 6||||
|[Removed~~] Add two formal network~~<br>~~validated rules to Debtor and~~<br>~~Creditor whereby If Any BIC is~~<br>~~present, then (Name and Postal~~<br>~~Address) is NOT allowed (other~~<br>~~elements remain optional)~~|~~pacs.004~~<br>~~pacs.008~~<br>~~pacs.009 COV~~|~~2+~~|~~CHAPS direct~~<br>~~participants~~|

<!-- page 14 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|~~[CBPR+ CR000090] though may~~<br>~~not go ahead until 2027 when~~<br>~~HVPS+ and CBPR+ will align~~||||
|Mandate Returned Instructed<br>Amount and Instructed Amount<br>elements to convey the amount of<br>money that was originally<br>instructed to be returned by the<br>party or agent who created the<br>return (and must be transported<br>unchanged throughout the<br>transaction chain) and to ensure<br>consistency across the payment<br>chain.|pacs.004<br>pacs.008<br>pacs.009COV|2+|CHAPS direct<br>participants|
|HVPS+ CR0010<br>CBPR+ CR000020 | CR<br>003013CPMI requirement 6||||
|Mandate Reference<br>[/CdtTrfTxInf/RmtInf/Strd/CdtrRefIn<br>f/Ref] where Creditor Reference<br>Information is populated|pacs.008|2+|CHAPS direct<br>participants|
|HVPS+ CR0039<br>CBPR+CR000068 | CR 003072||||
|<br>[Removed~~] Change the naming~~<br>~~convention of rules and datatypes~~<br>~~in CHAPS/RTGS and Net~~<br>~~settlement MyStandards schemas~~|~~All CHAPS/RTGS messages~~<br>~~All Net settlement messages~~|~~1~~|~~CHAPS direct~~<br>~~participants~~<br>~~Non-CHAPS~~<br>~~account holders~~|

<!-- page 15 -->

|**Description**<br>|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**<br>|
|---|---|---|---|
|~~by removing name prefix (no~~<br>‘~~HVPS+~~’~~or~~‘~~CBPR+~~’~~prefixes to~~<br>~~remain).~~<br>~~This will have no impact on~~<br>~~message structure or network~~<br>~~validation. Likely to be very limited~~<br>~~(datatypes only) for 2026 or~~<br>~~pushed out to 2027.~~|||~~Net settlement~~<br>~~Payment System~~<br>~~Operators~~<br>~~Net settlement~~<br>~~participants~~|
|~~[CBPR+ CR000046]~~||||
|[Removed~~] Update rules in~~<br>~~MyStandards to use formal~~<br>~~element names - capitalised words~~<br>~~without space(s) in between.~~<br>~~For example.~~<br>~~From~~<br>~~If Postal Address is present then~~<br>~~Name is mandatory.~~<br>~~To~~<br>~~If PostalAddress is present then~~<br>~~Name is mandatory.~~|~~All CHAPS/RTGS messages~~|~~1~~|~~CHAPS direct~~<br>~~participants~~<br>~~Non-CHAPS~~<br>~~account holders~~<br>~~Net settlement~~<br>~~participants~~|
|~~This will have no impact on~~<br>~~message structure or network~~<br>~~validation.~~||||
|~~CBPR+ CR000047~~||||

<!-- page 16 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|Remove textual guidance in<br>MyStandards that was added as a<br>discussion note, is in a removed<br>element, or is empty.<br>Final implementation will depend<br>on CBPR+ 2026 implementation.<br>This will have no impact on<br>message structure or network<br>validation.<br>CBPR+ CR000050 | CR 003087|camt.052<br>camt.053<br>camt.054 (Cancellation_Advice)<br>camt.054 (Confirmation_of_Liquidity_Decrease)<br>camt.054 (Confirmation_of_Liquidity_Increase)<br>camt.054 Liquidity_Pre_Advice)<br>camt.060<br>pacs.002<br>pacs.004<br>pacs.008<br>pacs.009<br>pacs.009COV|1|CHAPS direct<br>participants<br>Net settlement<br>participants|
|Replace the word “field” with<br>“element” across all Usage<br>guidelines in MyStandards rules<br>(textual and formal), guidance and<br>datatypes.<br>This will have no impact on<br>message structure or network<br>validation.<br>CBPR+ CR000008 | CR 003007|admi.004_(Funds_Queue_Status_Message)<br>admi.004_(RTGS_Status_Report)<br>camt.052<br>camt.053<br>camt.054_(Cancellation_Advice)<br>camt.054 (Confirmation_of_Liquidity_Decrease)<br>camt.054 (Confirmation_of_Liquidity_Increase)<br>camt.054 (Liquidity_Pre_Advice)<br>camt.060<br>head.001<br>mirs.095<br>pacs.002<br>pacs.004<br>pacs.008<br>pacs.009<br>pacs.009COV|1|CHAPS direct<br>participants<br>Net settlement<br>participants|

<!-- page 17 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
||pacs.029<br>pacs.002<br>admi.004<br>head.001|||
|Correct typos in MyStandards<br>rules.<br>Final implementation will depend<br>on CBPR+ 2026 implementation.<br>This will have no impact on<br>message structure or network<br>validation.|pacs.004|1|CHAPS direct<br>participants<br>Net settlement<br>participants|
|HVPS+ CR0030<br>CBPR+CR000057 | CR 003096||||
|Remove textual rules that were<br>added as discussion notes, are in<br>a removed element or are empty.<br>Final implementation will depend<br>on CBPR+ 2026 implementation.<br>This will have no impact on<br>message structure or network<br>validation.|camt.053<br>pacs.004<br>pacs.009|1|CHAPS direct<br>participants<br>Net settlement<br>participants|
|HVPS+ CR0031<br>CBPR+CR000070 | CR 003084||||
|Remove any comments that were<br>added as discussion notes, are in<br>a removed element or are empty.|camt.053<br>camt.054_(Cancellation_Advice)<br>camt.054_(Confirmation_of_Liquidity_Decrease)<br>camt.054_(Confirmation_of_Liquidity_Increase)|1|CHAPS direct<br>participants<br>Net settlement<br>participants|

<!-- page 18 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|Replace comments that require<br>validation to ensure correct<br>implementation by adding the<br>necessary textual or formal rules or<br>by modifying the element’s data<br>type or multiplicity.<br>Final implementation will depend<br>on CBPR+ 2026 implementation.<br>This will have no impact on<br>message structure or network<br>validation|camt.054_(Liquidity_Pre_Advice)<br>CHAPS_camt.060<br>mirs.095<br>pacs.002<br>pacs.004<br>pacs.008<br>pacs.009COV|||
|HVPS+ CR0029<br>CBPR+CR000049 | CR 003019||||
|Change the datatype of page<br>number element in the camt.053<br>so that it cannot be zero<br>HVPS+ CR0033<br>CBPR+CR000032 | CR 003034|camt.053|2-|CHAPS direct<br>participants<br>Net settlement<br>participants|
|Move Structured Remittance<br>textual rule<br>[HVPSPlus_StructuredRemittance<br>_TextualRule] from Remittance<br>Information message component<br>to Remittance Information<br>/Structured<br>[/CdtTrfTxInf/UndrlygCstmrCdtTrf/<br>RmtInf/Strd] message component.|pacs.009COV|1|CHAPS direct<br>participants|

<!-- page 19 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|This will have no impact on<br>message structure or network<br>validation.||||
|CBPR+CR000052 | CR 003065||||
|[Removed~~] Align the wording of the~~<br>~~Remittance Information rules /~~<br>~~comments with HVPS+ and~~<br>~~CBPR+. This will have no impact~~<br>~~on message structure or network~~<br>~~validation. May not go ahead until~~<br>~~2027 when HVPS+ and CBPR+~~<br>~~will align.~~|~~pacs.004, pacs.008, pacs.009COV~~|~~1~~|~~CHAPS direct~~<br>~~participants~~|
|~~RelatedRemitInfo_RemitInfo_Mutu~~<br>~~allyExclusive~~<br>~~Remittance_MutuallyExclusive~~||||
|~~[HVPS+ backlog #12]~~||||

<!-- page 20 -->

### **Other Changes – planned for 2026**

|**Description**|**May apply to (message types)**|**Swift**<br>**impac**<br>**t level**|**Relevant**<br>**for**|
|---|---|---|---|
|Remove all legacy MT mapping comments from usage<br>guidelines on MyStandards.<br>This will have no impact on message structure or network<br>validation.|admi.004_(Funds_Queue_Status_Messag<br>e)<br>admi.004_(RTGS_Status_Report)<br>camt.052_(Liquidity_Report)<br>camt.053<br>camt.054_(Cancellation_Advice)<br>camt.054_(Confirmation_of_Liquidity_Decr<br>ease)<br>camt.054_(Confirmation_of_Liquidity_Incre<br>ase)<br>camt.054_(Liquidity_Pre_Advice)<br>camt.060|0|CHAPS<br>direct<br>participan<br>ts<br>Net<br>settlemen<br>t<br>participan<br>ts|
|Automated cancellation of current and future dated CHAPS<br>payments that have not yet settled in RTGS. This would be<br>optional for participants to utilise.<br>CHAPS direct participant to send camt.056 FI To FI Payment<br>Cancellation Request and receive camt.029 Resolution of<br>Investigation as a response.|New messages<br>camt.056, camt.029|3-|CHAPS<br>direct<br>participan<br>ts|
|Enable correct reporting of the time of camt.053 Statement<br>data by enabling and populating<br>…/BkToCstmrStmt/Stmt/Bal/Dt/DtTm with a date and time<br>instead of …/BkToCstmrStmt/Stmt/Bal/Dt/Dt which currently<br>only contains a date.|camt.053|2+|CHAPS<br>direct<br>participan<br>ts<br>Net<br>settlemen<br>t|

<!-- page 21 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impac**<br>**t level**|**Relevant**<br>**for**|
|---|---|---|---|
||||participan<br>ts|
|Enable the camt.060 to allow the request of a camt.052<br>Liquidity Report by removing the fixed value ‘camt.053<br>Statement’ from …/AcctRptgReq/RptgReq/ReqdMsgNmId|camt.060|2-|CHAPS<br>direct<br>participan<br>ts|
|Participants will be able to request intraday liquidity reports<br>(camt.052.001) as well as the current intraday statements<br>(camt.053.001).  Participants will be able to request a higher<br>number of intraday liquidity reports than the current maximum<br>5 intraday statements (exact number TBC).|||Net<br>settlemen<br>t<br>participan<br>ts|
|Requested by net settlement participant.<br>Enable a new field Bank Transaction Code/proprietary/code<br>[/Document/BkToCstmrStmt/Stmt/Ntry/BkTxCd/Prtry/Cd] in the<br>camt.053 Statement and populate it with the underlying<br>transfer type responsible for the entry in the camt.053.|camt.053|2+|CHAPS<br>direct<br>participan<br>ts<br>Net<br>settlemen|
|Allows the transfer type of the entry to be returned to the<br>receiver of the camt.053 for the purpose of reconciliation,<br>including the net settlement scheme the entry relates to.|||t<br>participan<br>ts|
|Report euro currency accounts in the camt.052 Liquidity<br>Report, which are currently missing.<br>Remove the fixed value currency of ‘GBP’ from balance<br>amount currency<br>[/Document/BkToCstmrAcctRpt/Rpt/Bal/Amt/] in the camt.052<br>so that the Liquidity report (camt.052) will be able to report<br>EUR currency accounts.|camt.052|2-|CHAPS<br>direct<br>participan<br>ts|
|Include the code for settlement method ‘CLRG’ in the original<br>transaction reference block|pacs.004|2+|CHAPS<br>direct|

<!-- page 22 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impac**<br>**t level**|**Relevant**<br>**for**|
|---|---|---|---|
|[/Document/PmtRtr/TxInf/OrgnlTxRef/SttlmInf/SttlmMtd] of the<br>pacs.004<br>This allows a CHAPS pacs.008 or pacs.009 to be returned via<br>CHAPS pacs.004 with the correct original settlement method<br>code.|||participan<br>ts|
|Remove two contact details message blocks in the pacs.004<br>to align with the current 2025 CBPR+ usage guidelines<br>.../OrgnlTxRef/CdtrSchmeId/CtctDtlscam<br>.../OrgnlTxRef/MndtRltdInf/AmdmntInfDtls/OrgnlCdtrSchmeId/<br>CtctDtls|pacs.004|2+|CHAPS<br>direct<br>participan<br>ts|
|[Moved to the Change backlog]~~Requested by Net settlement~~<br>~~participant.~~<br>~~Return an optional underlying settlement participant reference~~<br>~~from the pacs.029 Multilateral Settlement Request message in~~<br>~~the camt.054 Liquidity Pre-advice and Advice messages.~~<br>~~This allows the PSO to provide a specific reference to each~~<br>~~individual movement within its settlement request to the Bank~~<br>~~and the settling participant (receiver of the statement or~~<br>~~advice) to reconcile using this reference, this may help when~~<br>~~reconciling against the underlying settlement participant for~~<br>~~each movement in a net settlement.~~|~~camt.054~~|~~2+~~|~~Net~~<br>~~settlemen~~<br>~~t~~<br>~~participan~~<br>~~ts~~|
|[Moved to the Change backlog]~~Requested by Net settlement~~<br>~~participant.~~<br>~~Return an optional underlying settlement participant reference~~<br>~~from the pacs.029 Multilateral Settlement Request message in~~<br>~~the camt.053 Statement.~~|~~camt.053~~|~~2+~~|~~Net~~<br>~~settlemen~~<br>~~t~~<br>~~participan~~<br>~~ts~~|

<!-- page 23 -->

|**Description**|**May apply to (message types)**|**Swift**<br>**impac**<br>**t level**|**Relevant**<br>**for**|
|---|---|---|---|
|~~This allows the PSO to provide a specific reference to each~~<br>~~individual movement within its settlement request to the Bank~~<br>~~and the settling participant (receiver of the statement or~~<br>~~advice) to reconcile using this reference, this may help when~~<br>~~reconciling against the underlying settlement participant for~~<br>~~each movement in a net settlement~~||||
|~~.~~<br>Correct the population of the camt.052 liquidity Report to use<br>the correct balance type code XPCD (expected) for intraday<br>reports instead of balance type code CLBD (closing booked)|camt.052|2-|CHAPS<br>direct<br>participan<br>ts|

<!-- page 24 -->

### **Change backlog – not included in 2026**

|**Description**|**May apply to**<br>**(message**<br>**types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|To implement external ISO 20022 code lists, replace fixed<br>value reason code list|pacs.002|2-|CHAPS direct participants|
|[/Document/FIToFIPmtStsRpt/TxInfAndSts/StsRsnInf/Rsn/Cd]<br>in the pacs.002 with external code list<br>ExternalStatusReason1Code.||||
|The current code list in use and referenced in the CHAPS ISO<br>20022 Technical Guidance will not change.||||
|Implementation of Authorised Transfer capability<br>Add a new schema to a new collection in MyStandards to<br>define the pacs.010 authorised transfer message aligned with<br>the HVPS+pacs.010.|pacs.010|3|CHAPS direct participants|
|To implement external ISO 20022 code lists, replace fixed|camt.053|2-|CHAPS direct participants|
|bank transaction values code list|||Net settlement participants|
|[/Document/BkToCstmrStmt/Stmt/Ntry/BkTxCd/Domn/Fmly/Cd]<br>in the camt.053 with external code list<br>ExternalBankTransactionFamily1Code||||
|The current code list in use and referenced in the CHAPS ISO<br>20022 Technical Guidance will not change.||||
|Requested by Net settlement participant.<br>Return an optional underlying settlement participant reference<br>from the pacs.029 Multilateral Settlement Request message in<br>the camt.054 Liquidity Pre-advice and Advice messages.<br>This allows the PSO to provide a specific reference to each<br>individual movement within its settlement request to the Bank<br>and the settling participant (receiver of the statement or<br>advice) to reconcile using this reference, this may help when|camt.054|2+|Net settlement participants|

<!-- page 25 -->

|**Description**|**May apply to**<br>**(message**<br>**types)**|**Swift**<br>**impact**<br>**level**|**Relevant for**|
|---|---|---|---|
|reconciling against the underlying settlement participant for<br>each movement in a net settlement.||||
|Requested by Net settlement participant.<br>Return an optional underlying settlement participant reference<br>from the pacs.029 Multilateral Settlement Request message in<br>the camt.053 Statement.<br>This allows the PSO to provide a specific reference to each<br>individual movement within its settlement request to the Bank<br>and the settling participant (receiver of the statement or<br>advice) to reconcile using this reference, this may help when<br>reconciling against the underlying settlement participant for<br>each movement in a net settlement|camt.053|2+|Net settlement participants|

<!-- page 26 -->

### **Annex A: Swift impact level categorisation of the change requests**

All change requests contain an evaluation of their impact on interfaces and applications expressed as a number in the range [0 - 3] with or without a plus “+” or minus “-” sign as in the following table.

#### **Index of impact**

|Level 0|This is a minor change that does not impact the structure of the<br>message, but it may have an impact on some automated<br>applications, for example, the scope of the message is updated.|
|---|---|
|Level 1|This change relates to the use of the message syntax but does<br>not affect the message structure or the message validation, for<br>example, a definition or a usage rule is changed.|
|Level 1+|An existingmessage is removed from the service.|
|Level 2-|The change has a small effect on the message syntax and the<br>message validation, for example, simple data types are<br>changed.|
|Level 2+|The message syntax or the message validation or both are<br>significantly impacted, for example, an element or a message<br>component or a message building block is added or deleted, or<br>a validation rule is changed or added.|
|Level 3-|A new message is added to the service.|

#### **Impact on interfaces**

All changes can have a direct impact on interfaces. This also applies to level 0 and level 1 changes, which may require an update to input screens or help screens or both.

#### **Impact on applications**

Level 0 changes should have zero to minimal impact on applications. Higher level changes will normally have an impact on applications, although the impact for applications that send the message may be different from the impact for applications that receive the message.

<!-- page 27 -->

### **Annex B: CHAPS ISO 20022 XML message definition**

### **identifiers with their CHAPS usage identifiers and names**

|**ISO 20022 Message**<br>**definition identifier**|**CHAPS 2025 Usage**<br>**identifier**|**CHAPS Message name**|
|---|---|---|
|admi.004.001.02|boe.chaps.qbk.01|Funds Queue Status|
|admi.004.001.02|boe.chaps.sts.01|Status Report|
|camt.052.001.08|boe.chaps.01|LiquidityReport|
|camt.053.001.08|boe.rtgs.01|Statement|
|camt.054.001.08|boe.chaps.can.01|Cancellation advice|
|camt.054.001.08|boe.chaps.dbt.01|Liquiditydecrease|
|camt.054.001.08|boe.chaps.cdt.01|Liquidityincrease|
|camt.054.001.08|boe.chaps.pre.01|LiquidityPre-Advice|
|camt.060.001.05|boe.rtgs.01|Report Request|
|mirs.095.001.01|boe.chaps.01|MIRS activation/de-<br>activation|
|pacs.002.001.10|boe.chaps.02|Payment Status Report|
|pacs.004.001.09|boe.chaps.02|Payment Return|
|pacs.008.001.08|boe.chaps.02|Customer credit transfer|
|pacs.009.001.08|boe.chaps.02|Financial institution transfer|
|pacs.009.001.08|boe.chaps.cov.02|Financial institution transfer<br>cover|
|head.001.001.02|boe.chaps.01|Business Application<br>Header (standalone<br>version)|
