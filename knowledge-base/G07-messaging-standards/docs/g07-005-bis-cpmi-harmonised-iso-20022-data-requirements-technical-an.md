---
document_id: g07-005
title: 'BIS CPMI — Harmonised ISO 20022 data requirements: technical annex (data models, Feb 2026)'
group: G07
group_title: Payment Messaging Standards
also_in:
- G05
source: Bank for International Settlements — Committee on Payments and Market Infrastructures
regulator: CPMI
jurisdiction: GLOBAL
doc_type: specification
tier: 1A
status: in-force
effective_date: '2026-02-26'
licence: public
source_url: https://www.bis.org/publications/cpmi-paper/d230-annex.pdf
format: pdf
page_count: 42
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 4954a550d5a6a69fdcca55deaadcd1d5e5ac5e0afa52ae728367ceb83a363ff9
converter: pymupdf4llm/2.0
tags:
- cpmi
- g07
- global
- iso20022
- specification
---

# BIS CPMI — Harmonised ISO 20022 data requirements: technical annex (data models, Feb 2026)

> **Publisher:** Bank for International Settlements — Committee on Payments and Market Infrastructures · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1A · **Status:** in-force · **Date:** 2026-02-26  
> **Source:** <https://www.bis.org/publications/cpmi-paper/d230-annex.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 42 · **Original:** [g07-005-bis-cpmi-harmonised-iso-20022-data-requirements-technical-an.pdf](../originals/g07-005-bis-cpmi-harmonised-iso-20022-data-requirements-technical-an.pdf)  
> Field-level data models for pacs.008/pacs.009 etc. implementing the CPMI harmonised requirements

---

<!-- page 1 -->

**Technical annex**

**Harmonised ISO 20022 data requirements for enhancing cross-border payments: data models**

<!-- page 2 -->

© Bank for International Settlements 2026. All rights reserved. Limited extracts may be reproduced or translated provided the source is stated.

www.bis.org email@bis.org

Follow us

<!-- page 3 -->

# Table of contents

|Explanatory not|e  … 2|
|---|---|
|1 Harmonised|data model for person/entity (ISO 20022 “Party“)  … 3|
|2<br>Harmonised|data model for financial institution (ISO 20022 “Agent“)  … 5|
|3<br>Harmonised|data model for an account (ISO 20022 “Account”)  … 6|
|4<br>Harmonised|data models for specific message types  … 7|
|4.1 Core IS|O 20022 messages in scope of the harmonisation requirements  … 7|
|4.1.1|Customer Credit Transfer (pacs.008)  … 7|
|4.1.2|Financial Institution Credit Transfer (pacs.009)  … 10|
|4.1.3|Payment Status Report (pacs.002)  … 13|
|4.1.4|Payment Cancellation Request (camt.056)  … 15|
|4.1.5|Payment Cancellation Response (camt.029)  … 17|
|4.1.6|Payment Return (pacs.004)  … 19|
|4.1.7|Payment Status Request (pacs.028)  … 22|
|4.1.8|Investigation Request (camt.110)  … 23|
|4.1.9|Investigation Response (camt.111)  … 26|
|4.2 ISO 20|022 messages informing the harmonised data model  … 29|
|4.2.1|Customer Credit Transfer Initiation (pain.001)  … 29|
|4.2.2|Request for Payment (pain.013)  … 31|
|4.2.3|Request for Payment Response (pain.014)  … 33|
|4.2.5|Payment Cancellation Request (camt.055)  … 35|
|4.2.6|Payment Cancellation Response (camt.029)  … 37|

<!-- page 4 -->

# Explanatory note

This technical annex complements the report on harmonised ISO 20022 data requirements for the enhanced processing of cross-border payments (“harmonisation requirements”). It lays out the updated and expanded data models for ISO 20022 messages relevant to cross-border payments (“harmonised data models”), aimed at improving end-to-end payment processes.<sup>1</sup> The annex is designed to supplement existing usage guidelines and market practices, harmonise the use of ISO 20022, and contribute to achieving the Roadmap’s goals of enhancing speed, reducing costs, and increasing transparency. It takes into account standardisation and regulatory developments since 2023.

The harmonised data models in this technical annex can be interpreted as follows:

- _Required (R):_ the information must be provided across an end-to-end cross-border payment

- _Recommended (RC):_ while not required, if included the information may positively affect the data quality of the payment and further improve the processing efficiency

- _Conditional (C):_ the need for the information to be shared depends on the presence of other element(s) (with conditions documented)

- _Not to be included (N):_ the data element is to be excluded as the information might negatively affect the data quality and processing efficiency of the cross-border payment.

Any data element that is optional at global ISO 20022 and has not been restricted under the harmonised data models may or may not be provided, depending on the payment use case. However, if provided, all financial institutions (FIs) involved in processing the payment must be able to receive and pass on the information unchanged throughout the end-to-end payment chain.

> 1 The data models were originally part of the 2023 report on harmonised ISO 20022 data requirements (Annexes 3 and 4). They have since been updated and expanded and are now published as a standalone technical annex, which will be updated as needed.

<!-- page 5 -->

# 1 Harmonised data model for person/entity (ISO 20022 “Party“)

Core Data Elements – Person/Entity Identification<sup>1</sup>

Table 1.1

|ISO 20022 Data Te Format|ISO 20022|Harmonised|Harmonisation|
|---|---|---|---|
|yp|Data Model|Data Model|Requirement|
|Name|[0..1]|R<sup>2</sup>|9|
|Postal Address|[0..1]|R<sup>2,3</sup>|9, 10, 11|
|Address Type|[0..1]|N||
|Care Of|[0..1]|||
|Department|[0..1]|||
|Sub Department|[0..1]|||
|Street Name|[0..1]|||
|BuildingNumber|[0..1]|||
|BuildingName|[0..1]|||
|Floor|[0..1]|||
|Unit Number|[0..1]|||
|Post Box|[0..1]|||
|Room|[0..1]|||
|Post Code|[0..1]|RC||
|Town Name|[0..1]|R||
|Town Location Name|[0..1]|||
|District Name|[0..1]|||
|CountrySub Division<sup>4</sup>|[0..1]||2|
|Country|[0..1]|R||
|Address Line|[0..7]|[0..2]||
|Identification|[0..1]|||
|Organisation Identification|[1..1]|||
|AnyBIC|[0..1]|RC<sup>5</sup>|9|
|LEI|[0..1]|RC<sup>5</sup>|9|
|Other|[0..*]|[0..2]||
|Identification|[1..1]|||
|Scheme Name|[0..1]|R<sup>5</sup>|2|
|Issuer|[0..1]|RC<sup>5</sup>||
|Private Identification|[1..1]|||
|Date And Place Of Birth|[0..1]|||
|Other|[0..*]|[0..2]||
|Identification|[1..1]|||
|Scheme Name|[0..1]|R<sup>5</sup>|2|
|Issuer|[0..1]|RC<sup>5</sup>||
|CountryOf Residence|[0..1]|||
|Contact Details|[0..1]|N<sup>6</sup>||

<!-- page 6 -->

- 1 Financial Action Task Force (FATF) Recommendation 16 requires that all cross-border payments or value transfers above the applicable de minimis threshold (if any) should always contain: (a) the name of the originator and beneficiary; (b) the account number of the originator and beneficiary where such an account is used to process the transaction – in the absence of an account, a unique transaction reference number should be included, which permits traceability of the transaction; (c) the address of the originator and the country and town name (or the nearest alternative) of the beneficiary; (d) where the originator is a natural person, the date of birth of the originator; and (e) where the originator and/or beneficiary is a legal person, the following information, where this exists: (i) the connected business identifier code (BIC), or (ii) the Legal Entity Identifier (LEI), or (iii) the unique official identifier of the originator and/or beneficiary. The changes are expected to be fully implemented by the end of 2030, and the FATF will produce guidance to help industry prepare for the changes, expected by the end of 2026 (FATF (2025)). The CPMI’s harmonised ISO 20022 data model for persons and entities is identifier-neutral and aligned with these updated expectations. It provides an early-alignment framework, enabling institutions to prepare for the revised FATF Recommendation 16 requirements by the end-2030 deadline set by the FATF, while preserving flexibility in the choice of compliant identifier schemes. Once the FATF guidance is finalised, the data model will be reviewed to ensure continued consistency.

- 2 _Name_ and _Postal Address_ are required for natural persons and entities. For entities, eg corporations, it is recommended to complement this information to the extent possible by globally recognised identifiers such as a BIC (in ISO 20022 element _Any BIC_ ) or LEI (in ISO 20022 element _LEI_ ).

- 3 Further to the minimum required Country and Town Name, and recommended Post Code information, in dedicated ISO 20022 elements, additional address information may be provided in dedicated structured ISO 20022 elements and/or in up to two occurrences of the free-formatted Address Line element.

- 4 Use of codes should be in line with the ISO 3166-2 standard (eg NY for the state of New York), bearing in mind jurisdictional practices.

- 5 If an identification other than BIC or LEI is used, then it is required to provide the Scheme Name of the identification and recommended to use the Issuer if the identifier is not globally recognised.

- 6 Contact Details are not required nor desired from an end-to-end cross-border payments efficiency point of view. This does not apply to a person/entity identified as Invoicer or Invoicee in a Structured remittance information of a cross-border customer credit transfer (pacs.008) where it may be used.

<!-- page 7 -->

# 2 Harmonised data model for financial institution (ISO 20022 “Agent“)

## Core Data Elements – Financial Institution Identification

Table 2.1

|ISO 20022 Dt T Ft|ISO 20022|Harmonised|Harmonisation|
|---|---|---|---|
|aa ype orma|Data Model|Data Model|Requirement|
|Financial Institution Identification|[1..1]|||
|BICFI|[0..1]|R<sup>1</sup>|8|
|Clearing System Member Identification|[0..1]|||
|Clearing System Identification|[1..1]||2|
|Member Identification|[1..1]|||
|LEI|[0..1]|RC<sup>1</sup>|8|
|Name|[0..1]|N||
|Postal Address|[0..1]|N||
|Other|[0..1]|N||
|Branch Identification|[0..1]|N||

> 1 To identify an FI the use of the global standardised and publicly available BIC is required, while use of the LEI is recommended.

<!-- page 8 -->

# 3 Harmonised data model for an account (ISO 20022 “Account”)

## Core Data Elements – Account Identification

Table 3.1

|ISO 20022 Data Type Format|ISO 20022<br>Data Model|Harmonised Data<br>Model|Harmonisation<br>Requirement|
|---|---|---|---|
|Identification|[0..1]|C<sup>1</sup>|7|
|IBAN|[1..1]|||
|Other|[1..1]|||
|Identification|[1..1]|||
|Scheme Name|[0..1]||2|
|Issuer|[0..1]|||
|Type|[0..1]||2|
|Currency|[0..1]|||
|Name|[0..1]|||
|Proxy|[0..1]|C<sup>1</sup>|7|
|Type|[0..1]|R|2|
|Identification|[1..1]|||

- 1 Either an account _Identification_ or _Proxy_ , eg email or mobile phone number, is required. Both may be provided.

<!-- page 9 -->

- 4 Harmonised data models for specific message types

- 4.1 Core ISO 20022 messages in scope of the harmonisation requirements

- 4.1.1 Customer Credit Transfer (pacs.008)

## FI to FI Customer Credit Transfer

pacs.008.001.13

Table 4.1.1

|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|---|---|---|---|
|Message Elements<sup>1</sup>|Data Model|Data Model|Requirement|
|Group Header|[1..1]|||
|Message Identification|[1..1]|||
|Creation Date Time|[1..1]||4|
|ExpiryDate Time|[0..1]||4|
|Batch Booking|[0..1]|||
|Number Of Transactions|[1..1]|||
|Control Sum|[0..1]|||
|Total Interbank Settlement Amount|[0..1]|||
|Interbank Settlement Date<sup>2</sup>|[0..1]|||
|Settlement Information<sup>3</sup>|[1..1]||2, 7, 8|
|Settlement Method|[1..1]|||
|Settlement Account|[0..1]||7|
|ClearingSystem|[0..1]||2|
|InstructingReimbursement Agent|[0..1]||8|
|InstructingReimbursement Agent Account|[0..1]||7|
|Instructed Reimbursement Agent|[0..1]||8|
|Instructed Reimbursement Agent Account|[0..1]||7|
|Third Reimbursement Agent|[0..1]||8|
|Third Reimbursement Agent Account|[0..1]||7|
|Payment Type Information<sup>2</sup>|[0..1]|||
|InstructingAgent<sup>2</sup>|[0..1]|N||
|Instructed Agent<sup>2</sup>|[0..1]|N||
|Credit Transfer Transaction Information<sup>4</sup>|[1..*]|||
|Payment Identification|[1..1]|||
|Instruction Identification|[0..1]|||
|**End To End Identification**|[1..1]|||
|Transaction Identification|[0..1]|||
|**UETR**|[0..1]|R|5|
|ClearingSystem Reference|[0..1]|||
|Payment Type Information|[0..1]|||
|Instruction Priority|[0..1]|||
|ClearingChannel|[0..1]|||
|Service Level<br>|[0..*]|[0..3]|2|
|Local Instrument|[0..1]|||
|CategoryPurpose|[0..1]||2|
|**Interbank Settlement Amount**|[1..1]|||

<!-- page 10 -->

|**Interbank Settlement Date**|[0..1]|R||
|---|---|---|---|
|Settlement Priority|[0..1]|||
|Settlement Time Indication|[0..1]||4|
|Settlement Time Request|[0..1]||4|
|Additional Date Time|[0..1]|||
|Acceptance Date Time|[0..1]||4|
|PoolingAdjustment Date|[0..1]|N||
|ExpiryDate Time|[0..1]||4|
|**Instructed Amount**|[0..1]|R|6|
|**Exchange Rate**<sup>5</sup>|[0..1]||6|
|**Agreed Rate**|[0..1]||6|
|Unit Currency|[0..1]|||
|Quoted Currency|[0..1]|||
|Pre Agreed Exchange Rate|[1..1]|||
|Quotation Date Time|[0..1]||4|
|Quote Identification|[0..1]|||
|Foreign Exchange Agent|[0..1]||8|
|**Charge Bearer**|[1..1]||6|
|**Charges Information**<sup>6</sup>|[0..*]||6|
|Amount|[1..1]||6|
|Agent|[1..1]||8|
|Type|[0..1]||2, 6|
|Mandate Related Information|[0..1]|N||
|Payment Signature|[0..1]|||
|Previous InstructingAgent 1<sup>7</sup>|[0..1]||8|
|Previous InstructingAgent 1 Account<sup>7</sup>|[0..1]||7|
|Previous InstructingAgent 2<sup>7</sup>|[0..1]||8|
|Previous InstructingAgent 2 Account<sup>7</sup>|[0..1]||7|
|Previous InstructingAgent 3<sup>7</sup>|[0..1]||8|
|Previous InstructingAgent 3 Account<sup>7</sup>|[0..1]||7|
|InstructingAgent|[0..1]|R||
|Instructed Agent|[0..1]|R||
|IntermediaryAgent 1|[0..1]||8|
|IntermediaryAgent 1 Account|[0..1]||7|
|IntermediaryAgent 2|[0..1]||8|
|IntermediaryAgent 2 Account|[0..1]||7|
|IntermediaryAgent 3|[0..1]||8|
|IntermediaryAgent 3 Account|[0..1]||7|
|**Ultimate Debtor**<sup>8</sup>|[0..1]||9, 10|
|InitiatingParty<sup>8</sup>|[0..1]||9, 10|
|**Debtor**|[1..1]||9, 10|
|**Debtor Account**|<br>[0..1]|RC|7|
|**Debtor Agent**|[1..1]||8|
|Debtor Agent Account|[0..1]||7|
|**Creditor Agent**|[1..1]||8|
|Creditor Agent Account|[0..1]||7|
|**Creditor**|[1..1]||9, 10|
|**Creditor Account**|[0..1]|R|7|

<!-- page 11 -->

|**Ultimate Creditor**<sup>8</sup>|[0..1]|||
|---|---|---|---|
|Instruction For Creditor Agent<sup>9</sup>|[0..*]|[0..2]|2|
|Instruction For Next Agent|[0..*]|N|2|
|**Purpose**<sup>10</sup>|[0..1]|RC|2|
|RegulatoryReporting<sup>10</sup>|[0..10]||2|
|Tax<sup>10,11</sup>|[0..1]|N|2|
|**Related Remittance Information**|[0..10]|[0..1]<sup>13</sup>|12|
|**Remittance Information**<sup>12</sup>|[0..1]|||
|Unstructured|[0..*]|[0..1]|12|
|Structured|[0..*]|Max 9,000<br>characters|12|
|SupplementaryData|[0..*]|N||
|SupplementaryData|[0..*]|N||

- 1 Items in **bold** may have to be reported to the Debtor and/or Creditor to provide complete transparency on the cross-border payment and to enable seamless customer reconciliation, eg via ISO 20022 reporting messages camt.052, camt.053, camt.054.

- 2 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Credit Transfer Transaction Information below.

- 3 Usage of elements within Settlement Information is ruled by the chosen Settlement Method. If present underlying elements must align with the relevant minimum data requirements, eg Settlement Account with requirement 10 for accounts, Reimbursement Agents with requirement 11 for FIs.

- 4 The harmonised data model for cross-border payments applies to the ISO 20022 message whether or not it is used to send single or multiple credit transfers.

- 5 Use of Exchange Rate is ruled by the ISO 20022 message standard depending on the Instructed Amount and Interbank Settlement Amount currencies and is therefore use case-dependent.

- 6 Usage of _Charges Information_ is ruled by the ISO 20022 message standard depending on the chosen _Charge Bearer_ and therefore use case-dependent. If used, then _Amount_ must be specified in the currency of the payment and _Agent_ must align with the CPMI requirements to identify FIs.

- 7 Use of _Previous Instructing Agent 1, 2, 3_ and _Previous Instructing Agent Account 1, 2, 3_ is payment use case-dependent, but once added these elements must be carried across the end-to-end cross-border payment chain unchanged.

- 8 Use of _Ultimate Debtor_ , _Initiating Party_ and _Ultimate Creditor_ is payment use case-dependent, but once added these elements must be carried across the end-to-end cross-border payment chain unchanged.

- 9 Instruction For Creditor Agent is repetitive and may occur up to twice.

- 10 Cross-border customer payments may carry a payment _Purpose_ , _Regulatory Reporting_ and/or _Tax_ information to meet local jurisdictional requirements that once added must be carried across the end-to-end payment chain unchanged. To further improve efficiency, the CPMI recommends for jurisdictions to publicly share any local regulatory or tax requirements related to cross-border customer payments.

- 11 The _Tax_ component is available in the _Structured_ remittance information component.

- 12 _Remittance Information_ may take the form of either a single occurrence of maximum 140 characters of _Unstructured_ (freeformatted) remittance information or repetitive occurrences of _Structured_ remittance Information up to 9,000 characters excluding xml tags.

- 13 Separating remittance information from the payment may trigger delays in the cross-border payment chain due to lack of transparency on the underlying payment details. The possibility of using hyperlinks may require specific approval from relevant authorities or market-wide establishment of common standards to mitigate potential implications for security.

<!-- page 12 -->

## Financial Institution Credit Transfer

|pacs.009.001.12|||Table 4.1.2|
|---|---|---|---|
|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|Message Elements<sup>1</sup>|Data Model|Data Model|Requirement|
|Group Header|[1..1]|||
|Message Identification|[1..1]|||
|Creation Date Time|[1..1]||4|
|ExpiryDate Time|[0..1]||4|
|Batch Booking|[0..1]|||
|Number Of Transactions|[1..1]|||
|Control Sum|[0..1]|||
|Total Interbank Settlement Amount|[0..1]|||
|Interbank Settlement Date<sup>2</sup>|[0..1]|||
|Settlement Information<sup>3</sup>|[1..1]||2, 7, 8|
|Settlement Method|[1..1]|||
|Settlement Account|[0..1]||7|
|ClearingSystem|[0..1]||2|
|Instructing Reimbursement Agent|[0..1]||8|
|InstructingReimbursement Agent Account|[0..1]||7|
|Instructed Reimbursement Agent|[0..1]||8|
|Instructed Reimbursement Agent Account|[0..1]||7|
|Third Reimbursement Agent|[0..1]||8|
|Third Reimbursement Agent Account|[0..1]||7|
|Payment Type Information<sup>2</sup>|[0..1]|||
|InstructingAgent<sup>2</sup>|[0..1]|N||
|Instructed Agent<sup>2</sup>|[0..1]|N||
|Credit Transfer Transaction Information<sup>4</sup>|[1..*]|||
|Payment Identification|[1..1]|||
|Instruction Identification|[0..1]|||
|**End To End Identification**|[1..1]|||
|Transaction Identification|[0..1]|||
|**UETR**|[0..1]|R|5|
|ClearingSystem Reference|[0..1]|||
|Payment Type Information|[0..1]|||
|Instruction Priority|[0..1]|||
|ClearingChannel|[0..1]|||
|Service Level|[0..*]|[0..3]|2|
|Local Instrument|[0..1]|||
|CategoryPurpose|[0..1]||2|
|**Interbank Settlement Amount**|[1..1]|||
|**Interbank Settlement Date**|[0..1]|R||
|Settlement Priority|[0..1]|||
|Settlement Time Indication|[0..1]||4|
|Settlement Time Request|[0..1]||4|
|ExpiryDate Time|[0..1]||4|

<!-- page 13 -->

|Payment Signature|[0..1]|||
|---|---|---|---|
|Previous InstructingAgent 1<sup>5</sup>|[0..1]||8|
|Previous InstructingAgent 1 Account<sup>5</sup>|[0..1]||7|
|Previous InstructingAgent 2<sup>5</sup>|[0..1]||8|
|Previous InstructingAgent 2 Account<sup>5</sup>|[0..1]||7|
|Previous InstructingAgent 3<sup>5</sup>|[0..1]||8|
|Previous InstructingAgent 3 Account<sup>5</sup>|[0..1]||7|
|InstructingAgent|[0..1]|R||
|Instructed Agent|[0..1]|R||
|IntermediaryAgent 1|[0..1]||8|
|IntermediaryAgent 1 Account|[0..1]||7|
|IntermediaryAgent 2|[0..1]||8|
|IntermediaryAgent 2 Account|[0..1]||7|
|IntermediaryAgent 3|[0..1]||8|
|IntermediaryAgent 3 Account|[0..1]||7|
|Ultimate Debtor<sup>6</sup>|[0..1]|N||
|**Debtor**|[1..1]||8|
|**Debtor Account**|[0..1]||7|
|**Debtor Agent**|[0..1]||8|
|Debtor Agent Account|[0..1]||7|
|**Creditor Agent**|[0..1]||8|
|Creditor Agent Account|[0..1]||7|
|**Creditor**|[1..1]||8|
|**Creditor Account**|[0..1]||7|
|Ultimate Creditor<sup>6</sup>|[0..1]|N||
|Instruction For Creditor Agent<sup>7</sup>|[0..*]|[0..2]|2|
|Instruction For Next Agent|[0..*]|N|2|
|**Purpose**<sup>8</sup>|[0..1]||2|
|**Remittance Information**|[0..1]|||
|Unstructured|[0..*]|[0..1]|12|
|**Underlying Allocation**|[0..*]|||
|Amount|[1..1]|||
|Credit Debit Indicator|[1..1]|||
|Account|[1..1]|||
|Purpose|[1..1]|||
|Reference|[1..1]|||
|Related References|[0..*]|||
|UnderlyingCustomer Credit Transfer<sup>9,10</sup>|[0..1]|||
|Underlying Financial Institution Credit<br>Transfer<sup>11,12</sup>|[0..1]|||
|SupplementaryData|[0..*]|N||
|SupplementaryData|[0..*]|N||

> 1 Items in **bold** may have to be reported to the Debtor and/or Creditor to provide complete transparency on the cross-border payment and to enable seamless customer reconciliation, eg via ISO 20022 reporting messages camt.052, camt.053, camt.054.

> 2 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Credit Transfer Transaction Information below.

<!-- page 14 -->

- 3 Usage of elements within Settlement Information is ruled by the chosen Settlement Method. If present underlying elements must align with the relevant minimum data requirements, eg Settlement Account with harmonisation requirement 10 for accounts, Reimbursement Agents with harmonisation requirement 11 for FIs.

- 4 The harmonised data model for cross-border payments applies to the ISO 20022 message whether it is used to send single or multiple credit transfers.

- 5 Use of _Previous Instructing Agent 1, 2, 3_ and _Previous Instructing Agent Account 1, 2, 3_ is payment use case-dependent, but once added these elements must be carried across the end-to-end cross-border payment chain unchanged.

- 6 The use case for Ultimate Debtor and Ultimate Creditor in cross-border FI payments is unclear. Either there is an account relationship between the Ultimate Debtor and the Debtor, and then the Ultimate Debtor and Debtor should really be the Debtor and Debtor Agent respectively, or the Ultimate Debtor is not really a party to the transaction and may represent information that is more suitably included in the remittance information. An industry effort to create a structured remittance information component for FI payments versus today’s unstructured remittance information is ongoing. Pending availability of that component, unstructured remittance information should be used in the meantime.

- 7 Instruction For Creditor Agent is repetitive and may occur up to twice.

- 8 Cross-border payments may carry a payment purpose to meet local jurisdictional requirements that, once added, must be carried across the payment chain unchanged end to end. To further improve efficiency, it is recommended that jurisdictions publicly share any local regulatory requirements related to cross-border payments.

- 9 This component is only used for FI payments sent in cover of a separately sent customer credit transfer.

- 10 All cross-border FI payments sent as cover of an underlying cross-border customer payment must carry the information of that underlying customer payment in line with the harmonised data model requirements set for those elements as they appear in the customer credit transfer.

- 11 This component is only used for FI payments sent in cover of a separately sent FI credit transfer.

- 12 All cross-border FI payments sent as cover of an underlying cross-border FI payment must carry the information of that underlying FI payment in line with the harmonised data model requirements set for those elements as they appear in the FI credit transfer.

<!-- page 15 -->

## FI To FI Payment Status Report

|pacs.002.001.15|||Table 4.1.3|
|---|---|---|---|
|ISO 20022<br>Message Elements|ISO 20022<br>Data Model|Harmonised<br>Data Model|Harmonisation<br>Requirement|
|Group Header|[1..1]|||
|Message Identification|[1..1]|||
|Creation Date Time|[1..1]||4|
|InstructingAgent<sup>1</sup>|[0..1]|N||
|Instructed Agent<sup>1</sup>|[0..1]|N||
|Original Business Query|[0..1]|N||
|Original GroupInformation And Status<sup>2</sup>|[0..*]|N||
|Transaction Information And Status<sup>3</sup>|[0..*]|R||
|Status Identification|[0..1]|||
|Original GroupInformation|[0..1]|||
|Original Message Identification|[1..1]|||
|Original Message Name Identification|[1..1]|||
|Original Creation Date Time|[0..1]||4|
|Original Instruction Identification|[0..1]|||
|Original End To End Identification|[0..1]|||
|Original Transaction Identification|[0..1]|||
|Original UETR|[0..1]|R|5|
|Transaction Status<sup>4</sup>|[0..1]|R|2|
|Status Reason Information|[0..*]|C<sup>5</sup>||
|Originator|[0..1]||9, 10|
|Reason<sup>6</sup>|[0..1]|R|2|
|Additional Information<sup>7</sup>|[0..*]|[0..2]||
|Charges Information|[0..1]|N||
|Acceptance Date Time|[0..1]|||
|ProcessingDate|[0..1]|||
|Effective Interbank Settlement Date|[0..1]|||
|Account Servicer Reference|[0..1]|||
|ClearingSystem Reference|[0..1]|||
|Credit Settlement Key|[0..1]|||
|InstructingAgent|[0..1]|R||
|Instructed Agent|[0..1]|R||
|Original Transaction Reference|[0..1]|N||
|SupplementaryData|[0..*]|N||
|SupplementaryData|[0..*]|N||

> 1 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Transaction Information And Status below.

> 2 Refer to Transaction Information And Status below.

<!-- page 16 -->

- 3 The harmonised data model status report applies to the ISO 20022 message whether it is used to send single or multiple payment status reports.

- 4 A code from the ISO 20022 externalised _ExternalPaymentTransactionStatus1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request for inclusion of the code to ISO 20022.

- 5 Must be provided in case of rejection of the cross-border payment.

- 6 A code from the ISO 20022 externalised _ExternalStatusReason1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request for inclusion of the code to ISO 20022 and to use the code “NARR” in combination with use of _Additional Information_ in the meantime.

- 7 Additional Information is repetitive and may occur up to twice.

<!-- page 17 -->

## FI To FI Payment Cancellation Request

camt.056.001.11

Table 4.1.4

|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|---|---|---|---|
|Message Elements|Data Model|Data Model|Requirement|
|Assignment|[1..1]|||
|Identification|[1..1]|||
|Assigner|[1..1]||8|
|Assignee|[1..1]||8|
|Creation Date Time|[1..1]||4|
|Case<sup>1</sup>|[0..1]|N||
|Control Data|[0..1]|N||
|Underlying<sup>2</sup>|[1..*]|||
|Original GroupInformation And Cancellation<sup>3</sup>|[0..1]|N||
|Transaction Information|[0..*]|R||
|Cancellation Identification|[0..1]|||
|Case|[0..1]|R||
|Identification|[1..1]|||
|Creator|[1..1]||8, 9, 10|
|Reopen Case Indicator|[0..1]|N||
|Original GroupInformation|[0..1]|||
|Original Message Identification|[1..1]|||
|Original Message Name Identification|[1..1]|||
|Original Creation Date Time|[0..1]||4|
|Original Instruction Identification|[0..1]|||
|Original End To End Identification|[0..1]|||
|Original Transaction Identification|[0..1]|||
|Original UETR|[0..1]|R|5|
|Original ClearingSystem Reference|[0..1]|||
|Original Interbank Settlement Amount|[0..1]|R||
|Original Interbank Settlement Date|[0..1]|R||
|Assigner<sup>4</sup>|[0..1]|N||
|Assignee<sup>4</sup>|[0..1]|N||
|Cancellation Reason Information|[0..*]|R [1..1]||
|Originator|[0..1]||9, 10|
|Reason<sup>5</sup>|[0..1]|R|2|
|Additional Information<sup>6</sup>|[0..*]|[0..2]||
|Original Transaction Reference|[0..1]|N||
|SupplementaryData|[0..*]|N||
|SupplementaryData|[0..*]|N||

- 1 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to case below.

> 2 The harmonised data model for cross-border payment cancellation requests applies to the ISO 20022 message whether it is used to send single or multiple payment cancellation requests.

- 3 Refer to Transaction Information below.

> 4 Available at multiple levels of the ISO 20022 message but required Assignment level above.

<!-- page 18 -->

- 5 A code from the ISO 20022 externalised ExternalCancellationReason1Code list must be used. If no appropriate code is available, then it is recommended to submit a request for inclusion of the code to ISO 20022 and to use the code “NARR” in combination with use of Additional Information in the meantime.

- 6 Additional Information is repetitive and may occur up to twice.

<!-- page 19 -->

## Resolution of Investigation (“Payment Cancellation Response”)

camt.029.001.13

Table 4.1.5

|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|---|---|---|---|
|Message Elements|Data Model|Data Model|Requirement|
|Assignment|[1..1]|||
|Identification|[1..1]|||
|Assigner|[1..1]||8|
|Assignee|[1..1]||8, 9, 10|
|Creation Date Time|[1..1]||4|
|Resolved Case<sup>1</sup>|[0..1]|N||
|Status|[0..1]|R||
|Confirmation<sup>2</sup>|[1..1]|R|2|
|Rejected Modification|[1..*]|N||
|Duplicate Of|[1..1]|N||
|Assignment Cancellation Confirmation|[1..1]|N||
|Cancellation Details<sup>3</sup>|[0..*]|R||
|Original GroupInformation And Status<sup>4</sup>|[0..1]|N||
|Original Payment Information And Status<sup>5</sup>|[0..*]|N||
|Transaction Information And Status|[0..*]|R||
|Cancellation Status Identification|[0..1]|||
|Resolved Case|[0..1]|R||
|Identification|[1..1]|||
|Creator|[1..1]||8, 9, 10|
|Reopen Case Indicator|[0..1]|N||
|Original GroupInformation|[0..1]|||
|Original Message Identification|[1..1]|||
|Original Message Name<br>Identification|[1..1]|||
|Original Creation Date Time|[0..1]||4|
|Original Instruction Identification|[0..1]|||
|Original End To End Identification|[0..1]|||
|Original Transaction Identification|[0..1]|||
|Original ClearingSystem Reference|[0..1]|||
|Original UETR|[0..1]|R|5|
|Transaction Cancellation Status<sup>6</sup>|[0..1]|N||
|Cancellation Status Reason Information|[0..*]|C<sup>7</sup>[0..1]||
|Originator|[0..1]||8, 9, 10|
|Reason<sup>8</sup>|[0..1]||2|
|Additional Information|[0..*]|[0..2]||
|Resolution-Related Information|[0..1]|N||
|Original Interbank Settlement Amount|[0..1]|N||
|Original Interbank Settlement Date|[0..1]|N||
|Assigner<sup>9</sup>|[0..1]|N||
|Assignee<sup>9</sup>|[0..1]|N||
|Original Transaction Reference|[0..1]|N||

<!-- page 20 -->

|Modification Details|[0..1]|N|
|---|---|---|
|Claim Non-Receipt Details|[0..1]|N|
|Statement Details|[0..1]|N|
|Correction Transaction|[0..1]|N|
|Resolution-Related Information|[0..1]|N|
|SupplementaryData|[0..*]|N|

- 1 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Resolved Case components below.

- 2 A code from the ISO 20022 externalised _ExternalInvestigationExecutionConfirmation1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request for inclusion of the code to ISO 20022.

- 3 The harmonised data model for cross-border payment cancellation request responses applies to the ISO 20022 message whether it is used to send single or multiple payment cancellation request responses.

- 4 Refer to Transaction Information And Status below.

- 5 To be used in response to a customer payment cancellation request (camt.055) only. See Table 4.12.

- 6 Refer to _Status_ above. Only a single transaction cancellation status must be provided and is required at Status level.

- 7 Must be provided in case of rejection.

- 8 A code from the ISO 20022 externalised _ExternalPaymentCancellationRejection1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request for inclusion of the code to ISO 20022 and to use the code “ _NARR_ ” in combination with use of _Additional Information_ in the meantime.

- 9 Available at multiple levels of the ISO 20022 message but required at assignment level above.

<!-- page 21 -->

## Payment Return

pacs.004.001.14

Table 4.1.6

|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|---|---|---|---|
|Message Elements<sup>1</sup>|Data Model|Data Model|Requirement|
|Group Header|[1..1]|||
|Message Identification|[1..1]|||
|Creation Date Time|[1..1]||4|
|Authorisation|[0..2]|||
|Batch Booking|[0..1]|||
|Number Of Transactions|[1..1]|||
|Control Sum|[0..1]|||
|GroupReturn|[0..1]|||
|Total Returned Interbank Settlement Amount|[0..1]|||
|Interbank Settlement Date<sup>2</sup>|[0..1]|||
|Settlement Information<sup>3</sup>|[1..1]||2, 7, 8|
|Settlement Method|[1..1]|||
|Settlement Account|[0..1]||7|
|Clearing System|[0..1]||2|
|InstructingReimbursement Agent|[0..1]||8|
|InstructingReimbursement Agent Account|[0..1]||7|
|Instructed Reimbursement Agent|[0..1]||8|
|Instructed Reimbursement Agent Account|[0..1]||7|
|Third Reimbursement Agent|[0..1]||8|
|Third Reimbursement Agent Account|[0..1]||7|
|Payment Type Information<sup>2</sup>|[0..1]|||
|Instructing Agent<sup>2</sup>|[0..1]|N||
|Instructed Agent<sup>2</sup>|[0..1]|N||
|Original GroupInformation<sup>2</sup>|[0..1]|||
|Transaction Information<sup>4</sup>|[0..*]|R||
|Return Identification|[0..1]|||
|Original GroupInformation|[0..1]|||
|Original Message Identification|[1..1]|||
|Original Message Name Identification|[1..1]|||
|Original Creation Date Time|[0..1]||4|
|Original Instruction Identification|[0..1]|||
|**Original End To End Identification**|[0..1]|R||
|Original Transaction Identification|[0..1]|||
|**Original UETR**|[0..1]|R|5|
|Original ClearingSystem Reference|[0..1]|||
|Original Interbank Settlement Amount<sup>5</sup>|[0..1]|RC||
|Original Interbank Settlement Date<sup>5</sup>|[0..1]|RC||
|Payment Type Information|[0..1]|||
|Instruction Priority|[0..1]|||
|ClearingChannel|[0..1]|||
|Service Level|[0..*]|[0..3]|2|

<!-- page 22 -->

|Local Instrument|[0..1]||2|
|---|---|---|---|
|CategoryPurpose|[0..1]||2|
|**Returned Interbank Settlement Amount**|[1..1]|||
|**Interbank Settlement Date**|[0..1]|R||
|Settlement Priority|[0..1]|||
|Settlement Time Indication|[0..1]||4|
|Settlement Time Request|[0..1]||4|
|**Returned Instructed Amount**|[0..1]|R||
|**Exchange** **Rate**<sup>6</sup>|[0..1]||6|
|**Agreed Rate**|[0..1]||6|
|Unit Currency|[0..1]|||
|Quoted Currency|[0..1]|||
|Pre Agreed Exchange Rate|[1..1]|||
|Quotation Date Time|[0..1]||4|
|Quote Identification|[0..1]|||
|Foreign Exchange Agent|[0..1]||8|
|Compensation Amount<sup>7</sup>|[0..1]|N||
|**Charge Bearer**<sup>8</sup>|[0..1]||6|
|**Charges Information**<sup>9</sup>|[0..*]||6|
|Amount|[1..1]||6|
|Agent|[1..1]||8|
|Type|[0..1]||2, 6|
|ClearingSystem Reference|[0..1]|||
|InstructingAgent|[0..1]|R||
|Instructed Agent|[0..1]|R||
|Return Chain|[0..1]|R||
|**Ultimate Debtor**<sup>10</sup>|[0..1]||9, 10|
|**Debtor**<sup>11</sup>|[1..1]||8, 9, 10|
|**Debtor Account**|[0..1]||7|
|InitiatingParty<sup>11</sup>|[0..1]||8, 9, 10|
|**Debtor Agent**<sup>12</sup>|[0..1]||8|
|Debtor Agent Account<sup>12</sup>|[0..1]||7|
|Previous Instructing Agent 1<sup>12</sup>|[0..1]||8|
|Previous InstructingAgent 1 Account<sup>12</sup>|[0..1]||7|
|Previous InstructingAgent 2<sup>12</sup>|[0..1]||8|
|Previous InstructingAgent 2 Account<sup>12</sup>|[0..1]||7|
|Previous Instructing Agent 3<sup>12</sup>|[0..1]||8|
|Previous InstructingAgent 3 Account<sup>12</sup>|[0..1]||7|
|IntermediaryAgent 1|[0..1]||8|
|IntermediaryAgent 1 Account|[0..1]||7|
|Intermediary Agent 2|[0..1]||8|
|IntermediaryAgent 2 Account|[0..1]||7|
|IntermediaryAgent 3|[0..1]||8|
|IntermediaryAgent 3 Account|[0..1]||7|
|**Creditor Agent**<sup>12</sup>|[0..1]||8|
|Creditor Agent Account<sup>12</sup>|[0..1]||7|
|**Creditor**<sup>11</sup>|[1..1]||8|
|**Creditor Account**|[0..1]||7|

<!-- page 23 -->

|**Ultimate Creditor**<sup>10</sup>|[0..1]||9, 10|
|---|---|---|---|
|**Return Reason Information**|[0..*]|R [1..1]||
|Originator|[0..1]||9, 10|
|Reason<sup>13</sup>|[0..1]|R|2|
|Additional Information<sup>14</sup>|[0..*]|[0..2]||
|Original Transaction Reference|[0..1]|N||
|SupplementaryData|[0..*]|N||
|SupplementaryData|[0..*]|N||

- 1 Items in **bold** may have to be reported to the Debtor and/or Creditor to provide complete transparency on the cross-border payment and to enable seamless customer reconciliation, eg via ISO 20022 reporting messages camt.052, camt.053, camt.054.

- 2 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Resolved Case components below.

- 3 Usage of elements within _Settlement Information_ is ruled by the chosen _Settlement Method_ . If present underlying elements must align with the relevant minimum data requirements, eg Settlement Account with harmonisation requirement 10 for accounts, Reimbursement Agents with harmonisation requirement 11 for FIs.

- 4 The harmonised data model for cross-border payments applies to the ISO 20022 message whether or not it is used to send single or multiple return payments.

- 5 If the return payment follows the same path as the original payment, then it is recommended to include the _Original Interbank_ Settlement _Amount_ and _Original Interbank Settlement Date_ . Otherwise, the elements are optional.

- 6 Use of Exchange Rate is ruled by the ISO 20022 message standard depending on the Returned Instructed Amount and Returned Interbank Settlement Amount currencies and is therefore use case dependent.

- 7 If a compensation is claimed for returning a payment, then it is recommended to handle this separately through the appropriate ISO 20022 messages.

- 8 If charges are claimed for the processing of the return payment, then _Charge Bearer_ and _Charges Information_ must be used in the interest of end-to-end transparency.

- 9 Usage of _Charges Information_ is ruled by the ISO 20022 message standard depending on the chosen _Charge Bearer_ and therefore use case dependent. If used, then _Amount_ must be specified in the currency of the payment and _Agent_ must align with the requirements to identify FIs.

- 10 Ultimate _Debtor_ and _Ultimate Creditor_ may be used when returning a cross-border customer payment, but are not allowed when returning a cross-border FI payment.

- 11 Depending on the payment return use case the _Debtor_ , _Initiating Party_ , and _Creditor_ can either be a person, entity or FI. For that reason, the referenced harmonisation requirements include both _person_ /entity and FI requirements.

- 12 Use of _Debtor Agent_ , Debtor _Agent Account_ , _Previous Instructing Agent_ 1, 2, 3 and _Previous Instructing Agent Account_ 1, 2, 3, _Creditor Agent_ , _Creditor Agent Account_ is return payment use case-dependent, but once added these elements must be carried across the end-to-end cross-border return payment chain unchanged.

- 13 A code from the ISO 20022 externalised _ReturnReason1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request for inclusion of the code to ISO 20022 and to use the code “NARR” in combination with use of _Additional Information_ in the meantime.

- 14 Additional Information is repetitive and may occur up to twice.

<!-- page 24 -->

## FI To FI Payment Status Request

pacs.028.001.06

Table 4.1.7

|ISO 20022<br>Message Elements|ISO 20022<br>Data Model|Harmonised<br>Data Model|Harmonisation<br>Requirement|
|---|---|---|---|
|Group Header|[1..1]|||
|Message Identification|[1..1]|||
|Creation Date Time|[1..1]||4|
|InstructingAgent<sup>1</sup>|[0..1]|N||
|Instructed Agent<sup>1</sup>|[0..1]|N||
|Original GroupInformation<sup>1</sup>|[0..*]|N||
|Transaction Information<sup>2</sup>|[0..*]|R||
|Status Request Identification|[0..1]|||
|Original GroupInformation|[0..1]|||
|Original Message Identification|[1..1]|||
|Original Message Name Identification|[1..1]|||
|Original Creation Date Time|[0..1]|||
|Original Instruction Identification|[0..1]|||
|Original End To End Identification|[0..1]|||
|Original Transaction Identification|[0..1]|||
|Original UETR|[0..1]|R|5|
|Acceptance Date Time|[0..1]|||
|ClearingSystem Reference|[0..1]|||
|InstructingAgent|[0..1]|R||
|Instructed Agent|[0..1]|R||
|Original Transaction Reference|[0..1]|N||
|SupplementaryData|[0..*]|N||
|SupplementaryData|[0..*]|N||

- 1 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Transaction Information below.

> 2 The harmonised data model for cross-border payment status reports applies to the ISO 20022 message whether it is used to send single or multiple payment status reports.

<!-- page 25 -->

## 4.1.8 Investigation Request (camt.110)

## Investigation Request

camt.110.001.01

Table 4.1.8

|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|---|---|---|---|
|Message Elements|Data Model|Data Model|Requirement|
|Investigation Request|[1..1]|||
|Message Identification|[1..1]|||
|Requestor Investigation Identification|[0..1]|||
|Responder Investigation Identification|[0..1]|||
|EIR|[0..1]|R|5|
|Request Action|[0..1]|||
|Action<sup>1</sup>|[1..1]||2|
|Action Reason|[0..1]|||
|Originator|[0..1]||9, 10|
|Reason<sup>2</sup>|[1..1]||2|
|Additional Information<sup>3</sup>|[0..*]|[0..2]||
|Investigation Type<sup>4,5</sup>|[1..1]||2|
|Investigation Sub Type<sup>6</sup>|[0..1]||2|
|Underlying Instrument|[1..1]|R<br>‘XBCT’<sup>7</sup>|2|
|Underlying<sup>8</sup>|[1..1]|||
|Initiation|[1..1]|N||
|Interbank|[1..1]|R||
|Original GroupInformation|[0..1]|||
|Original Message Identification|[1..1]|||
|Original Message Name Identification|[1..1]|||
|Original Creation Date Time|[0..1]||4|
|Original Instruction Identification|[0..1]|||
|Original End To End Identification|[0..1]|||
|Original Transaction Identification|[0..1]|||
|Original UETR|[0..1]|R|5|
|Original Interbank Settlement Amount|[0..1]|||
|Original Interbank Settlement Date|[0..1]|||
|Original Transaction Reference|[0..1]|N||
|Original Service Level|[0..1]||2|
|Statement Entry|[1..1]|N||
|Account|[1..1]|N||
|Other|[1..1]|N||
|Requestor|[1..1]||8, 9, 10|
|Responder|[1..1]||8, 9, 10|
|Request Originator|[0..1]||8, 9, 10|
|Expected Responder|[0..1]||8, 9, 10|
|Service Level<sup>9</sup>|[0..*]|[0..1]|2|

<!-- page 26 -->

|Investigation Data<sup>10</sup>|[1..*]|C||
|---|---|---|---|
|Sequence<sup>11</sup>|[0..1]|||
|Reason<sup>12</sup>|[1..1]||2|
|Reason Sub Type<sup>13</sup>|[0..1]||2|
|Additional Request Data<sup>14</sup>|[0..1]|C||
|Requested Debit Authorisation|[1..1]|||
|Requested Compensation|[1..1]|||
|Requested Valuation|[1..1]|||
|Request Narrative|[1..1]|||
|Related Investigation Data|[0..1]|N||
|Enclosed File|[0..*]|N||
|Related File Data|[0..*]|N||
|SupplementaryData|[0..*]|N||

- 1 If the _Request Action_ component is used, then _Action_ must contain a code from the ISO 20022 externalised _ExternalInvestigationAction1Code_ list.

- 2 If the _Action Reason_ component is used, then _Reason_ must contain a code from the ISO 20022 externalised _ExternalInvestigationActionReason1Code_ list. If no appropriate code is available, then it is recommended to submit a request to ISO 20022 for inclusion of the code and use the code “NARR” in combination with use of _Additional Information_ in the meantime.

- 3 Additional _Information_ is repetitive and may occur up to two times.

- 4 A code from the ISO 20022 externalised _ExternalInvestigationType1Code_ list must be used.

- 5 The Investigation _Type_ impacts the usage of other elements and codes in those elements. Please refer to the table at the end of this section.

- 6 If used, then a code from the ISO 20022 externalised _ExternalInvestigationSubType1Code_ list must be used.

- 7 The code “XCBT“ (Cross-border Credit Transfer) from the ISO 20022 externalised _ExternalUnderlyingInvestigationInstrument1Code_ list must be used.

- 8 Underlying is a choice component. Use of the component has been restricted to the _Interbank_ option in line with the CPMI focus on cross-border payments as reflected in the CPMI ISO 20022 core message set.

- 9 If used, then a code from the ISO 20022 externalised _ExternalInvestigationServiceLevel1Code_ list must be used.

- 10 Repetition of _Investigation Data_ is subject to the type of investigation. Please refer to the table at the end of this section.

- 11 Use of _Sequence_ is subject to the type of investigation and dependent on whether _Investigation Data_ is repeated or not. For example, in case of a _Request for Information_ (type code _RQFI_ ), _Sequence_ is required and only allowed when _Investigation Data_ occurs more than once. However, in case of an _Unable To Apply_ (type code UTAP), _Investigation Data_ can only occur once, and _Sequence_ is not allowed.

- 12

   - A code from the ISO 20022 externalised _ExternalInvestigationReason1Code_ list must be used.

- 13 If used, then a code from the ISO 20022 externalised _ExternalInvestigationReasonSubType1Code_ list must be used.

- 14 Use of _Additional Request Data_ and the individual components therein, is subject to the type of investigation. Please refer to the table at the end of this section.

<!-- page 27 -->

## Use of camt.110 elements/codes per type of investigation

Table 4.1.8a

|Investigation|Type||Investig|ation Data||Reque|st Action<sup>**1**</sup>|
|---|---|---|---|---|---|---|---|
||||||Additional|||
|Type|Sub<br>Type<sup>2</sup>|_Component_<br>_recurrence_|Reason|Reason<br>Sub Type|Request<br>Data|Action<sup>3</sup>|Action<br>Reason<sup>4</sup>|
|**UTAP**<br>Unable To Apply|**-**|[1..1]|**UTAP**|-|-|**RQCL**<br>**RQST**<br>**RQOB**|**IRSI**<br>**IRRR**<br>**IRIC**<br>**NARR**|
|**CCNR**||||||**RQCL**<br>|**IRSI**<br>**IRRR**|
|Creditor Claim<br>Non-Receipt|**-**|[1..1]|**CCNR**|-|-|**RQST**<br>**RQOB**|**IRIC**<br>**NARR**|
|**CONR**||||||**RQCL**|**IRSI**<br>|
|Creditor Agent<br>Claim Cover<br>Non-Receipt|**-**|[1..1]|**CONR**|-|-|<br>**RQST**<br>**RQOB**|**IRRR**<br>**IRIC**<br>**NARR**|
|**RQFI**<br>Request For<br>Information -<br>Compliance|**AMLI**<br>**FCCI**<br>**FRAD**<br>**FWTR**|[1..*]|**R**<sup>5</sup>|**C**<sup>6,7</sup>|**C**<sup>6,7</sup>|**RQCL**<br>**RQST**<br>**RQOB**|**IRSI**<br>**IRRR**<br>**IRIC**<br>**NARR**|
|**RQFI**<br>Request For<br>Information -<br>Sanctions|**SANC**|[1..*]|**R**<sup>5</sup>|**C**<sup>6,7</sup>|**C**<sup>6,7</sup>|**RQCL**<br>**RQST**<br>**RQOB**|**IRSI**<br>**IRRR**<br>**IRIC**<br>**NARR**|
|**RQFI**<br>Request for<br>Information -<br>Unable to<br>Execute|**UTEX**|[1..*]|**R**<sup>5</sup>|**C**<sup>6,7</sup>|**C**<sup>6,7</sup>|**RQCL**<br>**RQST**<br>**RQOB**|**IRSI**<br>**IRRR**<br>**IRIC**<br>**NARR**|

- 1 Request _Action_ must only be used in successive Investigation Request (camt.110) messages, not when the investigation is started (ie not in the first camt.110 sent).

- 2 _AMLI (Anti-Money Laundering), FFCI (Financial Crime Compliance), FRAD (Fraud), FWTR (Funds/Wire Transfer Regulation), SANC (Sanctions), COMP._

- 3 _RQCL (Request Investigation Closure), RQST (Request Investigation Status), RQOB (Request Objection)._

- 4 _IRSI (Investigation Request Sent In Error), IRRR (Investigation Request Resolved), IRIC (Investigation Response Incomplete), NARR (Narrative). If code_ “ _NARR_ “ _is used, then Additional Information_ must be present.

- 5 Must contain a code from the _ExternalInvestigationReason1Code_ list.

- 6 Either _Investigation Reason Sub Type_ or _Additional Request Data_ may be used, but not both.

- 7 If used, then a code from the _ExternalInvestigationReason1Code_ list must be used.

<!-- page 28 -->

## 4.1.9 Investigation Response (camt.111)

## Investigation Response

camt.111.001.02

Table 4.1.9

|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|---|---|---|---|
|Message Elements|Data Model|Data Model|Requirement|
|Investigation Response|[1..1]|||
|Message Identification|[1..1]|||
|Responder Investigation Identification|[0..1]|||
|Investigation Status|[1..1]|||
|Status<sup>1</sup>|[1..1]||2|
|Status Reason<sup>2</sup>|[0..1]|C<sup>3</sup>|2|
|Next Responder|[0..1]||8, 9, 10|
|Investigation Data|[0..*]<sup>4</sup>|C<sup>5</sup>||
|Original Investigation Sequence|[0..1]|||
|Original Investigation Reason<sup>6</sup>|[0..1]||2|
|Original Investigation Reason Sub Type<sup>7</sup>|[0..1]||2|
|Response Data<sup>8</sup>|[1..1]|||
|Debit Authorisation|[1..1]|||
|Compensation|[1..1]|||
|Valuation|[1..1]|||
|Confirmation|[1..1]|||
|Transaction Status|[1..1]||2|
|Transaction Data<sup>9</sup>|[1..*]|||
|Path||||
|Record||||
|Response Narrative|[1..1]|||
|Related Investigation Data|[0..1]|||
|Investigation Identification|[0..1]|||
|Location|[0..*]|[0..1]||
|Enclosed File<sup>10</sup>|[0..*]|||
|Related File Data<sup>11</sup>|[0..*]|N||
|Response Originator|[0..1]||8, 9, 10|
|Original Investigation Request<sup>12</sup>|[1..1]|||
|Message Identification|[1..1]|||
|Requestor Investigation Identification|[0..1]|||
|Responder Investigation Identification|[0..1]|||
|EIR|[0..1]|R|5|
|Request Action|[0..1]|||
|Action<sup>13</sup>|[1..1]||2|
|Action Reason|[0..1]|||
|Originator|[0..1]||9, 10|
|Reason<sup>14</sup>|[1..1]||2|
|Additional Information|[0..*]|[0..2]||
|Investigation Type<sup>15,16</sup>|[1..1]||2|
|Investigation Sub Type<sup>17</sup>|[0..1]||2|
|UnderlyingInstrument<sup>18</sup>|[0..1]|R|2|

<!-- page 29 -->

|Underlying|[0..1]|N||
|---|---|---|---|
|Requestor|[1..1]||8, 9, 10|
|Responder|[1..1]||8, 9, 10|
|Request Originator|[0..1]|N|8, 9, 10|
|Expected Responder|[0..1]|N|8, 9, 10|
|Service Level|[0..*]|N|2|
|Supplementary Data|[0..*]|N||

- 1

   - A code from the ISO 20022 externalised _ExternalInvestigationStatus1Code_ list must be used.

- 2 If used, then a code from the ISO 20022 externalised _ExternalInvestigationStatusReason1Code_ list must be used.

- 3 If Status is “PDNG“ (Pending) or “RJCT“ (Rejected), then _Status Reason_ must be present.

- 4 Repetition of _Investigation Data_ is subject to the type of investigation. Please refer to the table at the end of this section.

- 5 Use of _Investigation Data_ is subject to the _Investigation Status_ . Please refer to the table at the end of this section.

- 6 If used, then a code from the ISO 20022 externalised _ExternalInvestigationReason1Code_ list must be used.

- 7 If used, then a code from the ISO 20022 externalised _ExternalInvestigationReasonSubType1Code_ list must be used.

- 8 Use of the individual components within the _Response Data_ component is subject to the type of investigation. Please refer to the table at the end of this section.

- 9 Repetition of _Transaction Data_ is subject to the type of investigation. Please refer to the table at the end of this section.

- 10 Use of _Enclosed File_ to transfer documents is subject to community or jurisdictional support/agreement.

- 11 Use of _Related File Data_ to make documents available, eg via secure file upload, is subject to community or jurisdictional supported/agreed mechanisms.

- 12 Copied from the original _Investigation Request_ message but _underlying_ not to be used.

- 13 If used, then a code from the ISO 20022 externalised _ExternalInvestigationAction1Code_ list must be used.

- 14 If used, then a code from the ISO 20022 externalised _ExternalInvestigationActionReason1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request for inclusion of the code to ISO 20022 while using the code “NARR” in combination with use of _Additional Information_ in the meantime.

- 15 A code from the ISO 20022 externalised _ExternalInvestigationType1Code_ list must be used.

- 16 The _Investigation Type_ impacts the usage of other elements and codes in those elements. Please refer to the table at the end of this section.

- 17 If used, then a code from the ISO 20022 externalised _ExternalInvestigationSubType1Code_ list must be used.

- 18 A code from the ISO 20022 externalised Inv _estigationInstrument1Code_ list must be used.

<!-- page 30 -->

Use of camt.111 elements/codes per type of investigation

Table 4.1.9a

|Investigation T|ype|Investiga|tion Data|In|vestigation Data|
|---|---|---|---|---|---|
||||**Status**|_Comonent_||
|**Type**|**Sub Type**<sup>**1**</sup>|**Status**<sup>**2**</sup>|<br>**Reason**<sup>3</sup>|_p_<br>_occurrence_<sup>4,5</sup>|**Response Data**<sup>**6**</sup>|
|**UTAP**<br>Unable To Apply|**-**|**CLSD**<br>**PDNG**<br>**RJCT**|**C**|**C**|**Transaction Data**<br>**(Remittance Information)**<br>or<br>**Response Narrative**|
|**CCNR**||**CLSD**|||**Confirmation**|
|Creditor Claim Non-<br>Receipt|**-**|**PDNG**<br>**RJCT**|**C**|**C**|or<br>**Transaction Status**|
|**CONR**||**CLSD**|||**Confirmation**|
|Creditor Agent Claim|**-**|**PDNG**|**C**|**C**|or|
|Cover Non-Receipt||**RJCT**|||**Transaction Status**|
|**RQFI**<br>Request For<br>Information -<br>Compliance|**AMLI**<br>**FCCI**<br>**FRAD**<br>**FWTR**|**CLSD**<br>**PDNG**<br>**RJCT**|**C**|**C**|**Transaction Data**<br>or<br>**Response Narrative**|
|**RQFI**<br>Request For<br>Information -<br>Sanctions|**SANC**|**CLSD**<br>**PDNG**<br>**RJCT**|**C**|**C**|**Transaction Data**<br>or<br>**Response Narrative**|
|**RQFI**<br>Request for<br>Information - Unable<br>to Execute|**UTEX**|**CLSD**<br>**PDNG**<br>**RJCT**|**C**|**C**|**Transaction Data**<br>or<br>**Response Narrative**|

- 1 _AMLI (Anti-Money Laundering), FFCI (Financial Crime Compliance), FRAD (Fraud), FWTR (Funds/Wire Transfer Regulation), SANC (Sanctions), COMP._

- 2 CLSD _(Investigation Closed), PDNG (Investigation Pending), RJCT (Investigation Rejected)._

- 3 If _Status_ is “RJCT“ or “PDNG“, then _Status Reason_ must be used with a code from the _ExternalInvestigationStatusReason1Code_ list.

- 4 _Investigation Data_ may be repeated.

- 5 If _Status_ is “CLSD“ and _Status Reason_ is not present, then _Investigation Data_ must be present. If _Status_ is “RJCT“, then _Investigation Data_ must not be used. If _Status_ is “PDNG“ and _Status Reason_ is not “PARE“ (Partial Response), then _Investigation Data_ must be present.

- 6 _Response Data_ is a choice component, and the table lists the permissible choices for each _Investigation Type_ .

<!-- page 31 -->

- 4.2 ISO 20022 messages informing the harmonised data model

## 4.2.1 Customer Credit Transfer Initiation (pain.001)

## Customer Credit Transfer Initiation

|pain.001.001.12|||Table 4.2.1|
|---|---|---|---|
|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|Message Elements|Data Model|Data Model|Requirement|
|Group Header|[1..1]|||
|Message Identification|[1..1]|||
|Creation Date Time|[1..1]||4|
|Authorisation|[0..2]|||
|Number Of Transactions|[1..1]|||
|Control Sum|[0..1]|||
|InitiatingParty|[1..1]||9, 10|
|ForwardingAgent|[0..1]||8|
|Initiation Source|[0..1]|||
|Payment Information<sup>1</sup>|[1..*]|||
|Payment Information Identification|[1..1]|||
|Payment Method|[1..1]|‘TRF’||
|Requested Advice Type|[0..1]|||
|Batch Booking|[0..1]|||
|Number Of Transactions|[0..1]|||
|Control Sum|[0..1]|||
|Payment Type Information<sup>2</sup>|[0..1]|N||
|Requested Execution Date|[1..1]|||
|PoolingAdjustment Date|[0..1]|||
|Debtor|[1..1]||9, 10|
|Debtor Account|[1..1]||7|
|Debtor Agent|[1..1]||8|
|Debtor Agent Account|[0..1]||7|
|Instruction For Debtor Agent<sup>2</sup>|[0..1]|N||
|Ultimate Debtor<sup>2</sup>|[0..1]|N||
|Charge Bearer<sup>2</sup>|[0..1]|N||
|Charges Account|[0..1]||7|
|Charges Account Agent|[0..1]||8|
|Credit Transfer Transaction Information<sup>1</sup>|[1..*]|||
|Payment Identification|[1..1]|||
|Instruction Identification|[0..1]|||
|End To End Identification|[1..1]|||
|UETR<sup>3</sup>|[0..1]|R|5|
|Payment Type Information|[0..1]|||
|Instruction Priority|[0..1]|||
|Service Level|[0..*]||2|
|Local Instrument|[0..1]||2|
|CategoryPurpose|[0..1]||2|
|Amount|[1..1]|||

<!-- page 32 -->

|Exchange Rate Information|[0..1]|||
|---|---|---|---|
|Charge Bearer<sup>4</sup>|[0..1]|RC|6|
|Mandate Related Information|[0..1]|N||
|Cheque Instruction|[0..1]|N||
|Ultimate Debtor<sup>5</sup>|[0..1]||9, 10|
|IntermediaryAgent 1|[0..1]||8|
|IntermediaryAgent 1 Account|[0..1]||7|
|IntermediaryAgent 2|[0..1]||8|
|Intermediary Agent 2 Account|[0..1]||7|
|IntermediaryAgent 3|[0..1]||8|
|IntermediaryAgent 3 Account|[0..1]||7|
|Creditor Agent|[0..1]|R|8|
|Creditor Agent Account|[0..1]||7|
|Creditor|[0..1]|R|9, 10|
|Creditor Account|[0..1]|RC|7|
|Ultimate Creditor<sup>5</sup>|[0..1]|||
|Instruction For Creditor Agent<sup>6</sup>|[0..*]|[0..2]|2|
|Instruction For Debtor Agent|[0..1]||2|
|Purpose<sup>7</sup>|[0..1]|RC|2|
|RegulatoryReporting<sup>7</sup>|[0..10]|||
|Tax<sup>7,8</sup>|[0..1]|N||
|Related Remittance Information|[0..10]|[0..1]|12|
|Remittance Information<sup>9</sup>|[0..1]|||
|Unstructured|[0..*]|[0..1]|12|
|Structured|[0..*]|Max 9,000<br>characters|12|
|SupplementaryData|[0..*]|N||
|Supplementary Data|[0..*]|N||

- 1 The harmonised data model for cross-border customer payment initiation applies to the ISO 20022 message whether it is used to send single or multiple payment initiations.

- 2 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Credit Transfer Transaction Information below.

- 3 Customer payment application and corporate ERP systems are expected to generate a UETR at initiation of the payment. However, if not provided by the customer initiating the payment, the account servicing FI is expected to generate the UETR on their behalf.

- 4 It is highly recommended for the customer to provide the charge bearer option but not required to allow account servicers to operate in line with regulatory restrictions.

- 5 Use of _Ultimate Debtor_ and _Ultimate Creditor_ is payment use case-dependent, but once added these elements must be carried across the end-to-end cross-border payment chain unchanged.

- 6 Instruction For Creditor Agent is repetitive and may occur up to twice. 7 Cross-border customer payments may carry a payment _Purpose_ , _Regulatory Reporting_ and/or _Tax_ information to meet local jurisdictional requirements that once added must be carried across the end-to-end payment chain unchanged. To further improve efficiency, the CPMI recommends that jurisdictions publicly share any local regulatory or tax requirements related to cross-border customer payments.

- 8 The _Tax_ component is available in the _Structured_ remittance information component.

- 9 _Remittance Information_ may take the form of either a single occurrence of maximum 140 characters of _Unstructured_ (freeformatted) remittance information or repetitive occurrences of _Structured_ remittance Information up to 9,000 characters excluding xml tags.

<!-- page 33 -->

## Creditor Payment Activation Request (aka Request For Payment)

Table 4.2.2

|pain.013.001.11|||Table 4.2.|
|---|---|---|---|
|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|Message Elements|Data Model|Data Model|Requirement|
|Group Header|[1..1]|||
|Message Identification|[1..1]|||
|Creation Date Time|[1..1]||4|
|Number Of Transactions|[1..1]|||
|Control Sum|[0..1]|||
|InitiatingParty|[1..1]||9, 10|
|ForwardingAgent|[0..1]||8|
|Payment Information<sup>1</sup>|[1..*]|||
|Payment Information Identification|[0..1]|||
|Payment Method|[1..1]|‘TRF’||
|Requested Advice Type|[0..1]|||
|Payment Type Information<sup>2</sup>|[0..1]|N||
|Requested Execution Date<sup>2</sup>|[0..1]|N||
|ExpiryDate|[0..1]|R|4|
|Payment Condition<sup>2</sup>|[0..1]|N||
|Debtor|[1..1]||9, 10|
|Debtor Account|[0..1]|RC|7|
|Debtor Agent|[1..1]||8|
|Debtor Agent Account|[0..1]||7|
|Ultimate Debtor<sup>2</sup>|[0..1]|N||
|Charge Bearer<sup>2</sup>|[0..1]|N||
|Credit Transfer Transaction<sup>1</sup>|[1..*]|||
|Payment Identification|[1..1]|||
|Instruction Identification|[0..1]|||
|End To End Identification|[1..1]|||
|UETR<sup>3</sup>|[0..1]|R|5|
|Payment Type Information|[0..1]|||
|Instruction Priority|[0..1]|||
|Service Level|[0..*]||2|
|Local Instrument|[0..1]||2|
|CategoryPurpose|[0..1]||2|
|Payment Condition|[0..1]|||
|Requested Execution Date|[0..1]|R|3|
|Amount|[1..1]|||
|Charge Bearer|[0..1]|RC|6|
|Mandate Related Information|[0..1]|||
|Cheque Instruction|[0..1]|N||
|Ultimate Debtor<sup>4</sup>|[0..1]||9, 10|
|IntermediaryAgent 1|[0..1]||8|
|IntermediaryAgent 2|[0..1]||8|
|IntermediaryAgent 3|[0..1]||8|

<!-- page 34 -->

|Creditor Agent|[1..1]||8|
|---|---|---|---|
|Creditor Agent Account|[0..1]||7|
|Creditor|[1..1]||9, 10|
|Creditor Account|[0..1]|RC|7|
|Ultimate Creditor<sup>4</sup>|[0..1]|||
|Instruction For Creditor Agent<sup>5</sup>|[0..*]|[0..2]|2|
|Purpose<sup>6</sup>|[0..1]|RC|2|
|RegulatoryReporting<sup>6</sup>|[0..10]|||
|Tax<sup>6,7</sup>|[0..1]|N||
|Related Remittance Information|[0..10]|[0..1]|12|
|Remittance Information<sup>8</sup>|[0..1]|||
|Unstructured|[0..*]|[0..1]|12|
|Structured|[0..*]|Max 9,000<br>characters|12|
|Enclosed File|[0..1]|N||
|SupplementaryData|[0..*]|N||
|SupplementaryData|[0..*]|N||

- 1 The harmonised data model for cross-border payments applies to the ISO 20022 message whether or not it is used to send single or multiple requests for payment.

- 2 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Credit Transfer Transaction below.

- 3 Customer payment application and corporate ERP systems are expected to generate a UETR at initiation of the payment. However, if not provided by the customer initiating the payment, the account servicing FI is expected to generate the UETR on their behalf.

- 4 Use of _Ultimate Debtor_ and _Ultimate Creditor_ is payment use case-dependent, but once added these elements must be carried across the end-to-end cross-border payment chain unchanged.

- 5 Instruction For Creditor Agent is repetitive and may occur up to twice.

- 6 Cross-border customer payments may carry a payment _Purpose_ , _Regulatory Reporting_ and/or _Tax_ information to meet local jurisdictional requirements which, once added, must be carried across the end-to-end payment chain unchanged. To further improve efficiency, the CPMI recommends that jurisdictions publicly share any local regulatory or tax requirements related to cross-border customer payments.

- 7 The _Tax_ component is available in the _Structured_ remittance information component.

- 8 _Remittance Information_ may take the form of either a single occurrence of maximum 140 characters of _Unstructured_ (freeformatted) remittance information or repetitive occurrences of _Structured_ remittance Information up to 9,000 characters excluding xml tags.

<!-- page 35 -->

Creditor Payment Activation Request Status (aka Request For Payment Status)

pain.014.001.11

Table 4.2.3

|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|---|---|---|---|
|Message Elements|Data Model|Data Model|Requirement|
|Group Header|[1..1]|||
|Message Identification|[1..1]|||
|Creation Date Time|[1..1]||4|
|InitiatingParty|[1..1]||9, 10|
|Forwarding Agent|[0..1]||8|
|Debtor Agent|[0..1]|R|8|
|Creditor Agent|[0..1]|R|8|
|Original GroupInformation And Status<sup>1</sup>|[1..1]|||
|Original Message Identification|[1..1]|||
|Original Message Name Identification|[1..1]|||
|Original Creation Date Time|[0..1]||4|
|Original Number Of Transactions|[0..1]|N||
|Original Control Sum|[0..1]|N||
|GroupStatus<sup>2</sup>|[0..1]|N||
|Status Reason Information|[0..*]|N||
|Number Of Transactions Per Status|[0..*]|N||
|Original Payment Information And Status<sup>1</sup>|[0..*]|R [1..1]||
|Original Payment Information Identification|[1..1]|||
|Original Number Of Transactions|[0..1]|N||
|Original Control Sum|[0..1]|N||
|Payment Information Status<sup>2</sup>|[0..1]|N||
|Status Reason Information|[0..*]|N||
|Number Of Transactions Per Status|[0..*]|N||
|Transaction Information And Status<sup>1</sup>|[0..*]|R [1..1]||
|Status Identification|[0..1]|||
|Original Instruction Identification|[0..1]|||
|Original End To End Identification|[0..1]|R||
|Original UETR|[0..1]|R|5|
|Transaction Status<sup>3</sup>|[0..1]|R|2|
|Status Reason Information|[0..*]|C<sup>4</sup>||
|Originator|[0..1]||9, 10|
|Reason<sup>5</sup>|[0..1]|R|2|
|Additional Information<sup>6</sup>|[0..*]|[0..2]||
|Payment Condition Status|[0..1]|||
|Charges Information|[0..*]|N||
|Debtor Decision Date Time|[0..1]|N<sup>7</sup>||
|Acceptance Date Time|[0..1]||3|
|Account Servicer Reference|[0..1]|||
|ClearingSystem Reference|[0..1]|||
|Original Transaction Reference|[0..1]|N||

<!-- page 36 -->

|Enclosed File|[0..*]|N|
|---|---|---|
|SupplementaryData|[0..*]|N|
|Supplementary Data|[0..*]|N|

- 1 The harmonised data model for a cross-border request for payment status applies to the ISO 20022 message whether or not it is used to send single or multiple requests for payment statuses.

- 2 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Transaction Information And Status below.

- 3 A code from the ISO 20022 externalised _ExternalPaymentTransactionStatus1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request for inclusion of the code to ISO 20022.

- 4 Must be provided in case of rejection of the cross-border payment.

- 5 A code from the ISO 20022 externalised _ExternalStatusReason1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request for inclusion of the code to ISO 20022 and to use the code “NARR” in combination with use of Additional Information in the meantime.

- 6 Additional Information is repetitive and may occur up to twice.

- 7 This time is not related to the cross-border RFP or eventual cross-border payment processing time.

<!-- page 37 -->

## Customer Payment Cancellation Request

Table 4.2.5

|camt.055.001.12|||Table 4.2.|
|---|---|---|---|
|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|Message Elements|Data Model|Data Model|Requirement|
|Assignment|[1..1]|||
|Identification|[1..1]|||
|Assigner|[1..1]||9, 10|
|Assignee|[1..1]||8|
|Creation Date Time|[1..1]||4|
|Case<sup>1</sup>|[0..1]|N||
|Control Data|[0..1]|N||
|Underlying<sup>2</sup>|[1..*]|||
|Original GroupInformation And Cancellation<sup>3</sup>|[0..1]|N||
|Original Payment Information And Cancellation<sup>3</sup>|[0..*]|R||
|Payment Cancellation Identification|[0..1]|||
|Case<sup>1</sup>|[0..1]|N||
|Identification|[1..1]|||
|Creator|[1..1]||9, 10|
|Reopen Case Indicator|[0..1]|N||
|Original Payment Information Identification|[1..1]|||
|Original Group Information|[0..1]|||
|Original Message Identification|[1..1]|||
|Original Message Name Identification|[1..1]|||
|Original Creation Date Time|[0..1]||4|
|Number Of Transactions|[0..1]|N||
|Control Sum|[0..1]|N||
|Payment Information Cancellation|[0..1]|N||
|Cancellation Reason Information<sup>3</sup>|[0..*]|N||
|Transaction Information|[0..*]|R||
|Cancellation Identification|[0..1]|||
|Case<sup>1</sup>|[0..1]|R||
|Identification|[1..1]|||
|Creator|[1..1]||9, 10|
|Reopen Case Indicator|[0..1]|N||
|Original Instruction Identification|[0..1]|||
|Original End To End Identification|[0..1]|R||
|Original UETR|[0..1]|RC|5|
|Original Instructed Amount|[0..1]|R||
|Original Requested Execution Date|[0..1]|R||
|Original Requested Collection Date|[0..1]|N||
|Cancellation Reason Information|[0..*]|R||
|Originator|[0..1]||9, 10|
|Reason<sup>4</sup>|[0..1]|R|2|
|Additional Information<sup>5</sup>|[0..*]|[0..2]||
|Original Transaction Reference|[0..1]|N||

<!-- page 38 -->

|Supplementary Data|[0..*]|N|
|---|---|---|
|Supplementary Data|[0..*]|N|

- 1 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Case below.

- 2 The harmonised data model for cross-border payment cancellation requests applies to the ISO 20022 message whether it is used to send single or multiple payment cancellation requests.

- 3 Refer to Transaction Information below.

- 4 A code from the ISO 20022 externalised _ExternalCancellationReason1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request to ISO 20022 for inclusion of the code and use the code “ _NARR_ ” in combination with use of _Additional Information_ in the meantime.

- 5 Additional Information is repetitive and may occur up to twice.

<!-- page 39 -->

## 4.2.6 Payment Cancellation Response (camt.029)

## Resolution of Investigation (aka Payment Cancellation Response)

camt.029.001.13

Table 4.2.6

|ISO 20022|ISO 20022|Harmonised|Harmonisation|
|---|---|---|---|
|Message Elements|Data Model|Data Model|Requirement|
|Assignment|[1..1]|||
|Identification|[1..1]|||
|Assigner|[1..1]||8|
|Assignee|[1..1]||8, 9, 10|
|Creation Date Time|[1..1]||4|
|Resolved Case<sup>1</sup>|[0..1]|N||
|Status|[0..1]|R||
|Confirmation<sup>2</sup>|[1..1]|R|2|
|Rejected Modification|[1..*]|N||
|Duplicate Of|[1..1]|N||
|Assignment Cancellation Confirmation|[1..1]|N||
|Cancellation Details<sup>3</sup>|[0..*]|R||
|Original GroupInformation And Status<sup>4</sup>|[0..1]|N||
|Original Payment Information And Status|[0..*]|R||
|Original Payment Information Cancellation<br>Identification|[0..1]|||
|Resolved Case|[0..1]|R||
|Identification|[1..1]|||
|Creator|[1..1]||8, 9, 10|
|Reopen Case Indicator|[0..1]|N||
|Original Payment Information Identification|[1..1]|||
|Original GroupInformation|[0..1]|||
|Original Message Identification|[1..1]|||
|Original Message Name<br>Identification|[1..1]|||
|Original Creation Date Time|[0..1]||4|
|Original Number Of Transactions|[0..1]|N||
|Original Control Sum|[0..1]|N||
|Payment Information Cancellation Status|[0..1]|N||
|Cancellation Status Reason Information|[0..1]|N||
|Number Of Transactions Per Cancellation Status|[0..*]|N||
|Transaction Information And Status|[0..*]|R||
|Cancellation Status Identification|[0..1]|||
|Resolved Case|[0..1]|R||
|Identification|[1..1]|||
|Creator|[1..1]||9, 10|
|Reopen Case Indicator|[0..1]|N||
|Original Instruction Identification|[0..1]|||
|Original End To End Identification|[0..1]|R||
|Original UETR|[0..1]|RC|5|

<!-- page 40 -->

|Transaction Cancellation Status<sup>1</sup>|[0..1]|N||
|---|---|---|---|
|Cancellation Status Reason Information|[0..*]|C<sup>1</sup>[0..1]||
|Originator|[0..1]||8, 9, 10|
|Reason<sup>5</sup>|[0..1]||2|
|Additional Information|[0..*]|[0..2]||
|Original Instructed Amount|[0..1]|N||
|Original Requested Execution Date|[0..1]|N||
|Original Requested Collection Date|[0..1]|N||
|Original Transaction Reference|[0..1]|N||
|Transaction Information And Status<sup>6</sup>|[0..*]|N||
|Modification Details|[0..1]|N||
|Claim Non-Receipt Details|[0..1]|N||
|Statement Details|[0..1]|N||
|Correction Transaction|[0..1]|N||
|Resolution-Related Information|[0..1]|N||
|SupplementaryData|[0..*]|N||

- 1 Available at multiple levels of the ISO 20022 message, but mutually exclusive. Refer to Resolved Case components below.

- 2 A code from the ISO 20022 externalised _ExternalInvestigationExecutionConfirmation1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request to ISO 20022 for inclusion of the code.

- 3 The harmonised data model for cross-border payment cancellation request responses applies to the ISO 20022 message whether it is used to send single or multiple payment cancellation request responses.

- 4 Refer to Transaction Information And Status below.

- 5 A code from the ISO 20022 externalised _ExternalPaymentCancellationRejection1Code_ list must be used. If no appropriate code is available, then it is recommended to submit a request for inclusion of the code to ISO 20022 and to use the code “ _NARR_ ” in combination with use of _Additional Information_ in the meantime.

- 6 To be used in response to an FI To FI payment cancellation request (camt.056) only. See Table 4.1.4.

<!-- page 41 -->



<!-- page 42 -->

Bank for International Settlements (BIS)

ISBN (online) 978-92-9259-927-0
