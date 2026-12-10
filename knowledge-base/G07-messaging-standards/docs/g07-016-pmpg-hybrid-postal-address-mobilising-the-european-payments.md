---
document_id: g07-016
title: 'PMPG — Hybrid Postal Address: Mobilising the European Payments Community ahead of November 2026 (AMI-Pay, May 2026)'
group: G07
group_title: Payment Messaging Standards
also_in:
- G05
source: Payments Market Practice Group (via ECB AMI-Pay)
regulator: PMPG
jurisdiction: GLOBAL
doc_type: guideline
tier: 1B
status: reference
effective_date: '2026-05-05'
licence: public
source_url: https://www.ecb.europa.eu/paym/groups/shared/docs/a4f06-ami-pay-2026-05-05-1.5-pmpg-hybrid-postal-address-call-to-action.pdf
format: pdf
page_count: 7
retrieved: '2026-12-10'
retrieval_status: OK
sha256: bd3b89a5480c0b2f3c4986f5464bf2cc5153278431939c78f66c3508b06a7bd1
converter: pymupdf4llm/2.0
tags:
- cbpr-plus
- g07
- global
- guideline
- pmpg
- swift
---

# PMPG — Hybrid Postal Address: Mobilising the European Payments Community ahead of November 2026 (AMI-Pay, May 2026)

> **Publisher:** Payments Market Practice Group (via ECB AMI-Pay) · **Jurisdiction:** GLOBAL · **Type:** guideline · **Tier:** 1B · **Status:** reference · **Date:** 2026-05-05  
> **Source:** <https://www.ecb.europa.eu/paym/groups/shared/docs/a4f06-ami-pay-2026-05-05-1.5-pmpg-hybrid-postal-address-call-to-action.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 7 · **Original:** [g07-016-pmpg-hybrid-postal-address-mobilising-the-european-payments.pdf](../originals/g07-016-pmpg-hybrid-postal-address-mobilising-the-european-payments.pdf)  
> PMPG explanation of hybrid vs structured address rules for CBPR+/HVPS+ (open copy; swift.com PMPG docs are 403)

---

<!-- page 1 -->

Hybrid Postal Address - Mobilising the European Payments Community ahead of November 2026

**AMI Pay 5 MAY 2025**

<!-- page 2 -->

# Where are we today?

<!-- Start of picture text -->
Debtor<br>Structured/Hybrid Unstructured No address<br>33% 62,8% 4,2%<br>Creditor<br>Structured/Hybrid Unstructured No address<br>22% 63,6% 14,4%<br><!-- End of picture text -->

<u>Global adoption of hybrid and structured Postal Address (March 2026)  - Scope: pacs.008 and CBPR+</u>

<!-- page 3 -->

# Act Now, No Contingency Measures Available

<!-- Start of picture text -->
End of MT/MX  Grace period for fully  Only fully structured or<br>MT / MX coexistence for payments messages coexistence unstructured addresses hybrid addresses allowed<br>2023 2024 2025 2026 2027+<br>Fully  Fully structured  Postal Address can be used already today (preferred format)<br>structured<br>End of  «Fully  Fully unstructured<br>unstructured» addresses fail Swift<br>Fully  Migration to fully structured or hybrid Postal Address<br>& RTGS network<br>unstructured<br>validation<br>Go-live «Hybrid»<br>Approval of<br>Hybrid CR0942 (hybrid) Preparation for hybrid Postal Address Hybrid Postal Address can be used<br>November  November<br>2025 2026<br><!-- End of picture text -->

- The hybrid address option went live in **Swift (CBPR+) in November 2025** and was implemented by most **local RTGS systems (HVPS+) in parallel,** ensuring interoperability

- The **decommissioning of fully unstructured addresses** is aligned between **Swift (CBPR+) and** local **RTGS systems (HVPS+)**

- The proposed changes apply to all ISO 20022 **payments message types** containing a Postal Address ( _pacs.008/009/004, pain.001_ )

- The proposed changes apply to **all Postal Address elements within these** message types (debtor, creditor, ultimates* and agents*)

- _Exception: for the elements ‘ultimate debtor’, ‘ultimate creditor’ & ‘initiating party’, the fully unstructured option is not permitted_

<!-- page 4 -->

# What is a Hybrid Address?

_As the payments industry transitions to ISO 20022, hybrid address serves as a practical compromise—enabling progress from unstructured to more structured address data, while paving the way for richer, more precise payment information in the future._

### **Definition of the Hybrid Address**

### **Benefits of Hybrid Address**

   - Reduces false positives in sanctions screening and improves AML monitoring

- Hybrid address combines structured data elements with unstructured _AddressLine_

- Enables more accurate creditor name matching in payment processing

- Enhances monitoring of required information for FATF recommendation 16

### **Main Data Element Rules:**

- _TownName_ and Country are always required

   - Improves data quality in client reporting

- _AddressLine_ : max 2 lines, 70 characters each

   - Increases interoperability and reduces friction for cross-border payments through standardized address formats

- No repeating structured info in _AddressLine_

##### **ISO 20022 Postal Address Attributes**

<!-- Start of picture text -->
Name Department Sub Department Street Name Room Post Code Town name Town Location Name<br>Building Number Building Name Floor Post Box District Name Country Subdivision Country AddressLine<br><!-- End of picture text -->

##### **Example (Fully) Unstructured Address**

Obsolete after Nov 2026

```
<Cdtr>
 <Nm>JOHN SMITH</Nm>
    <PstlAdr>
      <AdrLine>HOOGSTRAAT 6, 18th floor</AdrLine>
      <AdrLine>1000 BRUSSELS, BE</AdrLine>
   </PstlAdr>
</Cdtr>
```

<!-- Start of picture text -->
New / Alternative<br><!-- End of picture text -->

##### **Example Hybrid Address**

<!-- Start of picture text -->
<Cdtr><br><Nm> JOHN SMITH < /Nm><br><PstlAdr><br><PstCd > 1000 < /PstCd><br><TwnNm > BRUSSELS </TwnNm><br><Ctry > BE < /Ctry><br><AdrLine> HOOGSTRAAT 6, 18th floor </AdrLine><br></PstlAdr><br></Cdtr><br><!-- End of picture text -->

<!-- Start of picture text -->
Example (Fully) Structured Address Preferred & Recommended<br><Cdtr><br><Nm > JOHN SMITH < /Nm><br><PstlAdr><br><StrNm > HOOGSTRAAT </StrNm><br><BldgNb>6</BldgNb><br><Flr >18< /Flr><br><PstCd > 1000 < /PstCd><br><TwnNm > BRUSSELS </TwnNm><br><Ctry > BE < /Ctry><br></PstlAdr><br></Cdtr><br><!-- End of picture text -->

<!-- page 5 -->

# Message Scope of Hybrid Address

### Impacted pain & camt message types:

### Impacted pacs message types:

|**Message type**|**Description**|
|---|---|
|pacs.008|FI-to-FI Customer Credit Transfer|
|pacs.008(stp)|FI-to-FI Customer Credit Transfer ‘STP’|
|pacs.009(core)|Financial Institution Credit Transfer|
|pacs.009(cov)|Cover Financial Institution Credit Transfer ‘Cover’|
|pacs.009(adv)|Advice Financial Institution Credit Transfer ‘Advice’|
|pacs.002|FI-to-FI Payment Status Report|
|pacs.003|FI-to-FI Customer Direct Debit|
|pacs.004|Payment Return|
|pacs.010|Interbank Direct Debit|

### Impacted ISO 20022 elements

|**Message type**|**Description**|
|---|---|
|pain.001|Customer-to-Bank Credit Transfer|
|pain.002|Customer Payment Status Report|
|pain.008|Customer Direct Debit Initiation|
|camt.029|Resolution of Investigation|
|camt.055|Customer Payment Cancellation Request|
|camt.056|FI-to-FI Payment Cancellation Request|
|camt.057|Notification to Receive|
|camt.058|Notification to Receive Cancellation Advice|
|camt.060|Account Reporting Request|
|camt.105|Charges Payment Notification|
|camt.106|Charges Payment Request|
|camt.107|Cheque Presentment Notification|
|camt.108|Cheque Presentment Cancellation Request|
|camt.109|Cheque Presentment Cancellation Status Report|

|**ISO 20022 element**|**Type**(party or agent)|**Structured**<br>only structured elements|**Fully unstructured**<br>only AdrLine elements|**Hybrid**<br>Mix of structured elements with minimum structured<br>TownName & Country and<br>up to 2 x 70 char AdrLine|
|---|---|---|---|---|
|Previous InstructingAgent 1|Agent|Preferred|To be decommissioned byNOV26|Allowed from NOV25 onwards|
|Previous InstructingAgent 2|Agent|Preferred|To be decommissioned byNOV26|Allowed from NOV25 onwards|
|Previous InstructingAgent 3|Agent|Preferred|To be decommissioned byNOV26|Allowed from NOV25 onwards|
|IntermediaryAgent 1|Agent|Preferred|To be decommissioned byNOV26|Allowed from NOV25 onwards|
|IntermediaryAgent 2|Agent|Preferred|To be decommissioned byNOV26|Allowed from NOV25 onwards|
|IntermediaryAgent 3|Agent|Preferred|To be decommissioned byNOV26|Allowed from NOV25 onwards|
|Ultimate Debtor|Party|Preferred|Not allowed(new element)|Allowed from NOV25 onwards|
|InitiatingParty|Party|Preferred|Not allowed(new element)|Allowed from NOV25 onwards|
|Debtor|Party|Preferred|To be decommissioned byNOV26|Allowed from NOV25 onwards|
|Debtor Agent|Agent|Preferred|To be decommissioned byNOV26|Allowed from NOV25 onwards|
|Creditor Agent|Agent|Preferred|To be decommissioned byNOV26|Allowed from NOV25 onwards|
|Creditor|Party|Preferred|To be decommissioned byNOV26|Allowed from NOV25 onwards|
|Ultimate Creditor|Party|Preferred|Not allowed(new element)|Allowed from NOV25 onwards|

<!-- page 6 -->

# _Data Quality Managed by Corporates_

#### **Responsibility** :

<!-- Start of picture text -->
Financial  Payment Market<br>Institutions Infrastructures<br>Impacted stakeholders<br>ERP / TMS<br>Non-bank<br>Software<br>PSP’s<br>providers<br>Corporate Clients<br><!-- End of picture text -->

Provide accurate, complete address details for debtor and creditor in payment initiations (MT101/pain.001). (Ultimate) Debtor (Agent) data is managed by the bank; (Ultimate) creditor data is the corporate’s responsibility.

#### **Data Quality:**

Review and update records to ensure Town Name and Country are present for all parties. Map all required structured address elements into pain.001.

#### **Format & System Readiness:**

Ensure all payment channels and tools support ISO 20022 (MX) address formats. If using legacy formats, discuss upgrades with your bank. Migrate stored payment templates to the new format.

#### **ERP Vendor Coordination:**

For corporates using standard ERP software, proactively engage your vendor to align on hybrid address requirements and implementation timelines. Timely coordination is critical for a successful transition.

#### **Best Practices:**

- Use the **hybrid format** where not all address components can be provided in structured data elements. Place unknown sub-elements in _AddressLine_ and do not duplicate structured data.

- **MT message only:** for agent identification, use Option D (structured, aligned with field 50/59F) to support smooth processing.

- **MT101 from November 2026 (SR 2026** ): Option F is required, as it allows conversion to hybrid addresses with mandatory _Town Name_ and _Country Code_ for cross-border payments.

- **Fully unstructured address data** can lead to incomplete party information being transmitted and increases the risk of delay, rejections, or NACKs, especially for cross-border payments.

<!-- page 7 -->

## Further resources :

For additional guidance and detailed specifications: Swift : ISO 20022 milestone for November 2026: Unstructured addresses to be removed | Swift PMPG Document Center: <u>Swift Payments Market Practice Group document centre | Swift</u> To contact the PMPG or provide feedback on the content of this paper, please email <u>info@pmpg.info</u>
