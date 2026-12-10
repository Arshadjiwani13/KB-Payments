---
document_id: g07-021
title: Payments Canada — Lynx ISO 20022 Message Specification Companion Document for Core Messages (v1.4, Mar 2025)
group: G07
group_title: Payment Messaging Standards
also_in:
- G03
source: Payments Canada
regulator: PAYCAN
jurisdiction: CA
doc_type: specification
tier: 1C
status: in-force
effective_date: '2025-03-31'
licence: public
source_url: https://www.payments.ca/sites/default/files/Lynx_ISO_20022_MessageSpecificationCompanionDocumentForCoreMessages.pdf
format: pdf
page_count: 48
retrieved: '2026-12-10'
retrieval_status: OK
sha256: b98349e18f6c8da786ef052d4a4f52050f05925f56537c0eaa06965dab1ddfb3
converter: pymupdf4llm/2.0
tags:
- ca
- g07
- iso20022
- paycan
- specification
---

# Payments Canada — Lynx ISO 20022 Message Specification Companion Document for Core Messages (v1.4, Mar 2025)

> **Publisher:** Payments Canada · **Jurisdiction:** CA · **Type:** specification · **Tier:** 1C · **Status:** in-force · **Date:** 2025-03-31  
> **Source:** <https://www.payments.ca/sites/default/files/Lynx_ISO_20022_MessageSpecificationCompanionDocumentForCoreMessages.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 48 · **Original:** [g07-021-payments-canada-lynx-iso-20022-message-specification-compani.pdf](../originals/g07-021-payments-canada-lynx-iso-20022-message-specification-compani.pdf)  
> How pacs.008/pacs.009/pacs.004/camt are used in Canada's HVPS (Lynx), HVPS+-aligned

---

<!-- page 1 -->

Version 1.4 / March 2025

Lynx ISO 20022 message specification companion document for core messages

<!-- page 2 -->

## Version Control

|Version|Date|Change Description|
|---|---|---|
|1.2|March 2023|Final Release|
|1.3|Dec 2024|Updated document removing MT comparison content, MT<br>flows and updated current timelines<br>Updated to include Hybrid Postal Address changes|
|1.4|March 2025|Finalized document with members feedback|

<!-- page 3 -->

# TABLE OF CONTENTS

|Version Control|1|
|---|---|
|Legal notices|3|
|1. Purpose|4|
|1.1 Related documentation|6|
|2. Lynx ISO 20022 current timeline|8|
|3. Message development approach|9|
|4. Lynx ISO 20022 message portfolio|12|
|4.1 Message flows|14|
|4.2  Implementation of ISO 20022 for Lynx|17|
|4.2.1  Single payments only in Lynx|18|
|4.2.2  Character Set|18|
|4.2.3  Use of Local Instrument|18|
|4.2.4  Agents and parties|19|
|5. Payment returns (pacs.004)|27|
|5.1  Settlement mechanism and settlement priority for pacs.004|28|
|5.2  The use of the related BAH in a pacs.004|28|
|5.3  Return Chain component|28|
|Appendix 1 - Definition of Terms/Glossary|29|
|Appendix 2 - ISO 20022 Message Development Group Information|31|
|Appendix 3 - Summary of Differences Between CBPR+ and Lynx ISO 20022 Messages|33|
|Appendix 4 – Sample Messages|35|

<!-- page 4 -->

## **Legal notices**

Information from Payments Canada for Lynx Implementation.

Not to be disclosed or used for any other purpose without the express consent of Payments Canada.

<!-- page 5 -->

## **1. Purpose**

This document is a companion document to the Lynx ISO 20022 Message Specifications. It should be read prior to implementing the ISO 20022 messages since there is important information included about the message usage in the context of Lynx. This companion document explains the information in the Lynx ISO 20022 Message Specifications at a higher level. If there is a conflict between the Lynx ISO 20022 Message Specifications and the companion document, the Lynx ISO 20022 Message Specifications shall take precedence. The companion document is a living document that will evolve and change as the implementation of ISO 20022 in Lynx moves from pre-implementation all the way to the target state of full implementation of ISO 20022 for all Lynx flows.

The target audience for this document (and the ISO 20022 Message Specifications) is broad and includes both Payments Canada Members and the vendor community who will support Members with ISO 20022 implementation. This document will primarily be important for developers and technical managers and staff who are responsible for implementing the new formats in either new or existing applications. It will also be relevant for business and product managers who want to gain an overall understanding of how the messages work and what new content is available. In addition, operational managers will find it useful to understand how the messages are part of the payment flows and what exception processes might need to be enhanced and/or created to ensure a smooth end-to-end experience for their customers.

This document focuses on the November 2025 Lynx UG2025 release which aligns with  CBPR+ SR2025 Release.. SWIFT will replace Categories 1 and2 payment instruction MT messages with their MX ISO 20022 equivalent messages over the period from November 2022 to November 2025 (for more information on SwiftsISO 20022 end of co-existenence,please visit the swift.com website (https://www.swift.com). As a result of this migration, SWIFT participants will be able to send all Payment Instruction MX ISO 20022 messages beginning in March 2023. Therefore, Payments Canada (in consultation with Members) decided to implement a limited set of these messages for Lynx release two to accommodate any payments that need to be settled through Lynx, particularly those that originate outside of Canada. This limited set of core messages includes:

<!-- page 6 -->

|ISO 20022<br>Message name|ISO 20022<br>Message identifier|Lynx<br>Message function|
|---|---|---|
|Business Application Header<br>(BAH)|head.001.001.02|Business Application Header<br>for all Messages|
|FI to FI Customer Credit<br>Transfer|pacs.008.001.08|Single customer credit<br>transfer|
|Financial Institution Credit<br>Transfer|pacs.009.001.08 (core)|Single financial institution<br>credit transfer (core)|
|Financial Institution Credit<br>Transfer|pacs.009.001.08 (cov)|Single financial institution<br>credit transfer (cover)|
|Payment Return|pacs.004.001.09|Return of a single (customer<br>or financial institution) credit<br>transfer|

If a Canadian financial institution receives an MX ISO 20022 payment instruction message (pacs.008, pacs.009 (core or cov) or pacs.004)<sup>1</sup> through SWIFT beginning in November 2022, they will be able to pass on the complete information in a Lynx ISO 20022 payment instruction message.

While a Definition of Terms/Glossary is included as Appendix 1, it is important to note that a working familiarity with both SWIFT documentation and ISO 20022 documentation will be required in order to implement the Lynx ISO 20022 messages. Payments Canada uses the SWIFT

> 1 The full Message Identifier Name for these ISO 20022 messages is pacs.008.001.08, pacs.009.001.08 (core or cov) and pacs.004.001.09. For the sake of brevity and simplicity, we are shortening this notation in this document and will refer to the messages by the shorter notation pacs.008, pacs.009 (core or cov) and pacs.004.

<!-- page 7 -->

MyStandards Editor<sup>2</sup> in order to create the Usage Guidelines that become our Lynx ISO 20022 Message Specifications. A working familiarity with the SWIFT MyStandards product family will also be helpful when reading both this document and the Lynx ISO 20022 Message Specifications. More information about SWIFT’s MyStandards platform can be found here <u>(https://www.swift.com/our-solutions/compliance-and-shared-services/mystandards).</u>

Detailed content information related to each specific ISO 20022 message (elements, rules and detailed implementation information) is contained in the Lynx ISO 20022 Message Specification document (one document for each message). Both the Lynx ISO 20022 Message Specification documents and this companion document will be published on the Payments Canada website and are also available on the SWIFT MyStandards web platform. This document is downloadable in PDF form and the Lynx ISO 20022 Message Specification documents are downloadable in PDF and Excel format. XSD versions of the individual message are available upon request from Payments Canada.

## 1.1 Related documentation

The following documents should also be reviewed and understood for the implementation of ISO 20022 for Lynx.

- Lynx ISO 20022 Message Specifications UG2025 (March 31, 2025)

- Lynx MX Functional Requirements Document

- Lynx MX Participant Requirements Document

- Lynx SWIFTNet Partial Y-Copy Companion Document

2 Payments Canada makes use of the SWIFT MyStandards platform to both create (through the use of the MyStandards Editor) as well as share (through the use of the MyStandards Web Portal) our Usage Guidelines. Usage Guidelines is the term that SWIFT uses when referring to the set of restrictions placed on the master ISO 20022 messages for use in a particular community or restricted set of users. Once these Usage Guidelines are finalized and published for implementation on any of Payments Canada’s payment systems/platforms, we will refer to the final documents as Lynx ISO 20022 Message Specifications. Occasionally the term Usage Guideline may be used to describe the messages but we will endeavour to differentiate between a Usage Guideline and the final Lynx ISO 20022 Message Specifications. The Lynx ISO 20022 Message Specifications are the documents that must be used by Lynx participants when they are ready to implement the messages in the SWIFT MX Closed User Group for Lynx.

<!-- page 8 -->

All of the above related documents should be read as part of the Lynx implementation since they all provide necessary information for implementation and for creating messages that will be used in SWIFT’s InterAct Partial Y-Copy Service. The Lynx ISO 20022 Message Specifications are public documents and can be found on the Payments Canada website. The Lynx SWIFTNet Partial Y-Copy Companion Document, the Lynx MX Functional Requirements Document and the Lynx MX Participant Requirements Document are available only to Payments Canada Members.

<!-- page 9 -->

## **2. Lynx ISO 20022 current timeline**

The Lynx ISO 20022 core messages included in this document and in the accompanying Lynx ISO 20022 Message Specifications are for the Lynx UG2025 release in November 2025. All Lynx participants must be able to send and receive ISO 20022 messages.

Please refer to section 4 for the full portfolio of ISO 20022 messages that are under consideration for Lynx and target timing for implementation.

<!-- page 10 -->

## **3. Message development approach**

All messages have been developed in conjunction with the ISO 20022 Message Development Group from late 2019 through 2024. This group was formed in 2018 and there are 22 organizations participating in the group. It consists of Payments Canada Members, including the Bank of Canada, as well as government and corporate stakeholder representatives. It is a cross-system group and each firm may send different experts to the meetings depending on whether we are creating messages for high-value payments (Lynx), real-time payments (RTR) or batch payments.

Meetings were held in November and December 2019 to finalize the pacs.008, pacs.009 (core and cov) and head.001 (BAH) over the course of five full-day sessions. Pacs.004 was finalized during sessions held in the fourth quarter of 2020. Minor updates to all messages related to two subsequent sets of CBPR+ changes were reviewed and finalized in April and December 2021. Meetings held regularly throughout 2024 to align with CBPR+ changes that will impact Lynx UG2025 specifications.  All Lynx Participants were invited to participate. See Appendix 2 for more information related to the ISO 20022 Message Development Group, including the terms of reference and list of participating organizations.

An important aspect of the work to create the Lynx ISO 20022 messages has been the alignment of the Lynx messages with both the CBPR+ and HVPS+ message usage guidelines (see definitions of these important groups in Appendix 1). CBPR+’s work focuses on high-value cross border payments and HVPS+’s work focuses on domestic, centrally cleared high-value payments. The two groups have aligned their respective usage guidelines very closely and the Lynx ISO 20022 messages are similarly aligned. The main differences between the Lynx ISO 20022 messages and the CBPR+ ISO 20022 messages are that the Lynx messages are designed to be fit-for-purpose for Canadian high-value payments that are centrally cleared and settled through Lynx on the books of the Bank of Canada.<sup>3</sup> We frequently refer to CBPR+ and HVPS+ in both this companion document and in the Lynx ISO 20022 Message Specifications because alignment and

3 See Appendix 3 for a summary of the differences between CBPR+ guidelines and the Lynx ISO 20022 messages.

<!-- page 11 -->

harmonization with these important initiatives is of critical importance for data integrity and interoperability. It is important to note that alignment with the CBPR+ usage guidelines has taken precedence over alignment with HVPS+ because the CBPR+ usage guidelines will be implemented on the SWIFT network when they begin their migration to ISO 20022 in November of 2022. Therefore, Canadian financial institutions will begin to receive these messages from cross-border SWIFT correspondents and if they plan to transmit those messages within Canada, they will need to have the capability to formulate ISO 20022 Lynx messages that allow for all the same elements and components that are part of the CBPR+ usage guidelines implemented on SWIFT. This will ensure that all data elements can be transmitted in full and avoid truncation between Canadian financial institutions. See illustration of this flow in Diagram 1 below:

**DIAGRAM 1 – Cross-border correspondent payment flow for Lynx.**

Over the past few years Payments Canada has been working closely with other high-value payment system operators around the globe to harmonize our respective ISO 20022 messages, promote common approaches to message usage and further ensure global interoperability.

In 2015 SWIFT launched an ISO 20022 Harmonization Charter to promote common approaches to implementation among Financial Market Infrastructures (FMIs) around the world (ISO 20022

<!-- page 12 -->

Harmonization Charter on swift.com). Some 30 FMIs (including Payments Canada and the Bank of Canada) have signed the Harmonization Charter. The key principles of the Charter include:

- Sharing of information - FMIs share information about their ISO 20022 implementation plans with the other endorsing and supporting FMIs.

- Adherence to market practice – FMIs adhere to global ISO 20022 Market Practices and base their own usage guidelines on these market practices.

- Adherence to the message version and release management – FMIs update to the latest ISO 20022 message version that is in line with the ISO 20022 release cycle.

With this in mind, SWIFT and other global payment system operators have agreed to begin the migration to ISO 20022 starting with the version of the messages published in 2019 (referred to as Standards Release 2019 or SR2019). Payments Canada will also use this version for the Lynx release two implementation in November of 2022.

In 2024 the HVPS+ group realized that a new charter should be formed to better meet the needs of today vs what was created with the Harmonization Charter and the ISO 20022 Payment Interoperability Charter was created with the key principles of the Charter being:

- Live implementations should be kept current, aligning to one of the two most recent HVPS+ UG collections

- Live implementations should avoid any unnecessary variation from HVPS+ UGs to maximize interoperability. Where notable variation is deemed necessary, details and rationale should be shared with the HVPS+ Group.

- New implementations should align to the most recent HVPS+ UG collection

This new ISO 20022 Payments Interoperability Charter is led by the global MI community and provides more flexibility to MIs when considering frequency of upgrading UGs and it has been agreed by Swift CBPR+ group that they will align with the HVPS+ UGs as well..

<!-- page 13 -->

## **4. Lynx ISO 20022 message portfolio**

Below is the portfolio of the Lynx ISO 20022 messages

|ISO 20022<br>Message name|ISO 20022<br>Message<br>identifier|Lynx Message<br>function|Lynx release|Message<br>status for<br>Lynx|
|---|---|---|---|---|
|Core Messages|||||
|Business<br>Application Header<br>(BAH)|head.001.001.02|Business Application<br>Header for all<br>Messages|Released, March<br>2023|Final|
|FI to FI Customer<br>Credit Transfer|pacs.008.001.08|Single customer<br>credit transfer|Released, March<br>2023<br>Updated, Nov<br>2025|Final|
|Financial<br>Institution Credit<br>Transfer|pacs.009.001.08<br>(core)|Single financial<br>institution credit<br>transfer (core)|Released, March<br>2023<br>Updated, Nov<br>2025|Final|
|Financial<br>Institution Credit<br>Transfer|pacs.009.001.08|Single financial<br>institution credit<br>transfer (cover)|Released, March<br>2023<br>Updated, Nov<br>2025|Final|
|Payment Return|pacs.004.001.09|Return of a single<br>(customer or<br>financial institution)<br>credit transfer|Released, March<br>2023<br>Updated, Nov<br>2025|Final|

<!-- page 14 -->

|ISO 20022<br>Message name|ISO 20022<br>Message<br>identifier|Lynx Message<br>function|Lynx release|Message<br>status for<br>Lynx|
|---|---|---|---|---|
|Reporting Messag|i<br>es||||
|Bank to Customer<br>Statement|camt.053.001.08|Statement (includes<br>balances and<br>transactions)|Released, March<br>2023.<br>Updated, Nov<br>2025|Final|
|Supporting Messa|ges||||
|Payment Status<br>Report|pacs.002.001.10|Report of payment<br>status|Being considered<br>for future<br>implementation|Initial draft|
|FI to FI Payment<br>Status Request|pacs.028.001.03|Request for a report<br>of payment status|Being considered<br>for future<br>implementation|Initial draft|
|Request for<br>Cancellation|camt.056.001.08|Request for a return<br>of a single customer<br>credit transfer|Being considered<br>for future<br>implementation|Initial draft|
|Resolution of<br>Investigation|camt.029.001.09|Refusal of a request<br>for a single customer<br>credit transfer|Being considered<br>for future<br>implementation|Initial draft|
|Receipt|camt.025.001.05|Message receipt<br>acknowledgement|Being considered<br>for future<br>implementation|Initial draft|

This document only covers the Core Messages in the list above, i.e. the pacs.008, pacs.009 (core and cov), pacs.004 and head.001. Payments Canada also published the camt.053 message

<!-- page 15 -->

specification but there is no separate accompanying companion document for the camt.053 since the content of the camt.053 is consistent with the rules and formats in the pacs messages. The rest of the message portfolio was discussed with the members and was deemed not necessary for the time being and the CBPR+ version of the message would be leveraged.. For Lynx release two, Lynx participants must be able to receive only the pacs.008 (+BAH), pacs.009 (core and cov +BAH) and pacs.004 (+BAH) messages through the new Lynx SWIFTNet Partial Y-Copy Closed User Group (CUG also referred to as the MX CUG). This new MX CUG will coexist and run in parallel with the existing SWIFT MT CUG (for MT 103 and MT 205). This coexistence period will remain in place until a date is set for the discontinuation of the SWIFT Lynx MT CUG, after which Lynx will begin to process only the ISO 20022 messages.<sup>4</sup> Details related to the new MX CUG and the partial Y-copy details can be found in the Lynx SWIFTNet Partial Y-Copy Companion Document and the Lynx Rules (under development as of the publication of this document).

## 4.1 Message flows

The pacs.008, pacs.009 and pacs.004 messages and Y-copy flows are illustrated in Diagrams 2, 3 and 4 below:

> 4 The plan and dates for decommissioning the MT CUG will be discussed and agreed to with Lynx participants as there will be a number of factors that need to be taken into consideration (e.g. SWIFT migration window until 2025) prior to any changes being made.

<!-- page 16 -->

**DIAGRAM 2 – pacs.008 SWIFTNet Message and Y-Copy Flow.**

<!-- page 17 -->

**DIAGRAM 3 – pacs.009 SWIFTNet Message and Y-Copy Flow.**

<!-- page 18 -->

##### **DIAGRAM 4 – pacs.004 SWIFTNet Message and Y-Copy Flow.**

The Business Application Header (head.001) will be part of the business message and sit atop the pacs.008, pacs.009 (core and cov) and pacs.004 when they are sent from instructing agents to instructed agents. Messages transmitted over SWIFTNet InterAct contain additional technical headers that are used for routing and other network and security purposes. See Diagram 5 below illustrating this in the context of a SWIFT message.

**DIAGRAM 5 – SWIFTNet InterAct Message Blocks.**

## 4.2  Implementation of ISO 20022 for Lynx

The following sections provide some highlights on the message specification details that are applicable across the portfolio.

<!-- page 19 -->

### 4.2.1  Single payments only in Lynx

The master ISO 20022 messages (pacs.008, pacs.009 and pacs.004) allow for multiple payments to be included in the messages. For Lynx, only a single payment will be allowed in each respective ISO 20022 message. This restriction is already part of the Lynx ISO 20022 Message Specification where the number of transactions is limited to only ‘1’.

### 4.2.2  Character Set

Lynx ISO 20022 messages will support the following Character Set.

- All message elements which are defined (by Data Type) as text are limited to the SWIFT FIN-X Character Set (this is the Character Set that is currently in place for the SWIFT MT messages): A-Z a-z 0-9 / - ? : ( ) . , ‘ + CR LF and SPACE.

- Special characters are additionally allowed in 1) all party (agents and non-agents) Name and Postal Address components/elements, 2) the Related Remittance Information component, 3) the Remittance Information (Structured and Unstructured) component and 4) the Email Address where included as part of a Proxy element. The list of special characters is as follows: ! # % & * = ^ _ ` { | } ~ " ; @ [ \ ] > < $ .

This is aligned with the Character Set that will also be implemented by SWIFT (CBPR+) for their cross-border ISO 20022 messages. It should be noted that while ISO 20022 base standards support non-Latin characters, CBPR+ (and Lynx) will only support Latin characters in the initial service implementation.

### 4.2.3  Use of Local Instrument

Lynx will make use of the Payment Type/Local Instrument/Proprietary element to indicate the settlement mechanism and settlement priority for all Lynx transactions. For this reason, these components and elements have been made mandatory (where possible) and contain the following specific textual rule and proprietary code list for the population of this element:

Lynx_Local_Instrument_TextualRule:

<!-- page 20 -->

Local Instrument is to be used to indicate the settlement mechanism and settlement priority information as defined by Lynx. This is an alphanumeric element (numbers or letters). The first character represents the settlement mechanism and the next 2 characters, if present, represent the settlement priority for the Liquidity Savings Mechanism (LSM). Acceptable values are:

- 1  (definition = Urgent Payment Mechanism - UPM, default priority)

- 2  (definition = LSM, default priority)

- 201  (definition = LSM, priority 1)

- 203  (definition = LSM, priority 3)

- 205  (definition = LSM, priority 5)

- R  (definition = Reserved Collateral Mechanism - RCM, default priority)

### 4.2.4  Agents and parties

There are 16 Agents and 14 Parties in a pacs.008 message (and double this number in a pacs.009 cov and a pacs.004). Agents are defined in the context of ISO 20022 as Financial Institutions (FIs) and Parties are defined as non FIs.

Below is a table containing some definitions of the main Agents and Parties in the pacs.008, pacs.009 and pacs.004 messages. This is not an exhaustive list and is provided here with some alternative terms to familiarize the audience with some of the new ISO 20022 terminology for Agents and Parties in payments.

|Agent/Party|ISO 20022 definition|Alternative terms|
|---|---|---|
|Ultimate Debtor|Ultimate party that owes an<br>amount of money to the<br>(ultimate) creditor.||
|Debtor|Party that owes an amount of<br>money to the (ultimate)<br>creditor.|Originator, Originating<br>Customer, Originating Party,<br>Payor.|
|Ultimate Creditor|Ultimate party to which an||

<!-- page 21 -->

|Agent/Party|ISO 20022 definition|Alternative terms|
|---|---|---|
||amount of money is due.||
|Creditor|Party to which an amount of<br>money is due.|Beneficiary, Beneficiary<br>Customer, Receiving Party,<br>Payee.|
|Initiating Party|Party that initiates the<br>payment. This can be either<br>the debtor or a party that<br>initiates the credit transfer on<br>behalf of the debtor.||
|Debtor Agent|Financial institution servicing<br>an account for the debtor.|Originating<br>Participant/Member|
|Creditor Agent|Financial institution servicing<br>an account for the creditor.|Beneficiary<br>Participant/Member|
|Instructing Agent|Agent that instructs the next<br>party in the chain to carry out<br>the (set of) instruction(s).|Sender (normally, in the old<br>MT terminology)|
|Instructed Agent|Agent that is instructed by the<br>previous party in the chain to<br>carry out the (set of)<br>instruction(s).|Receiver (normally, in the old<br>MT terminology)|
|Previous Instructing Agent|Agent immediately prior to the<br>Instructing Agent.||
|Intermediary Agent|Agent between the Debtor<br>Agent and the Creditor Agent.||

<!-- page 22 -->

Diagram 6 below illustrates where these Agents and Parties fall in a simple credit transfer (pacs.008) flow.

**DIAGRAM 6 – Lynx ISO 20022 Message flow – pacs.008 (black color indicates mandatory Agents/Parties, blue means optional)**

The following is a summary of the rules and restrictions for Agents and Parties in the Lynx ISO 20022 messages. Details of the rules and all detailed content of the Lynx ISO 20022 message elements can be found in the Lynx ISO 20022 Message Specifications. These rules and restrictions are closely aligned with both CBPR+ and HVPS+. Formal rules are validated in the message and will cause a message to be non-compliant (i.e. the message would not pass schema validation and would be NAK’d by SWIFT) if they are not followed. Formal rule names all end with the words ‘FormalRule’ at the end of the rule name. Textual rules are textual and the messages will pass validation without a message being rejected (or NAK’d). However, textual rules should still be followed when formulating any ISO 20022 message for Lynx. Textual rule names all end with the words ‘TextualRule’ at the end of the rule name.

<!-- page 23 -->

Lynx agents Formal rules / restrictions Applicable to all agents (except where noted) Branch ID is removed (except for Creditor Agent where it is left optional for when the Creditor Agent is located in Japan). Financial Institution Identification/other is removed. If Clearing System Member ID is used, Clearing System Identification is mandatory - Code only, Proprietary is removed. Postal Address/Address Type is removed. Lynx_GracePeriod_Structured_FormalRule If Postal Address is used, and if Address Line is absent, then Country and Town Name must be present. This rule is inherited verbatim from CBPR+. Lynx_GracePeriod_Hybrid_FormalRule If AddressLine is present and any other Postal Address element(s) are present, then TownName and Country are mandatory in Postal Address and maximum of two occurrences of Address Line are allowed. Lynx_GracePeriod_Unstructured_FormalRule If Postal Address is present and if no other element than Address Line is present then every occurrence of Address Line must not exceed 35 characters. Postal Address/Address Line is restricted to three lines of 70 characters.

Lynx_Agent_Name_Postal_Address_FormalRule: Name and Postal Address must always be present together. This rule is inherited verbatim from CBPR+. Applicable only to From/To in the BAH (FI ID) and Instructing/Instructed Agents

BICFI is mandatory, Clearing System Member ID and LEI are optional. Name and Postal Address are

<!-- page 24 -->

Lynx agents removed. Lynx_From_To_Instructing_Agent_Instructed_Agent_BICFI_1_FormalRule: BAH/From/BICFI must match Instructing Agent/BICFI, except where BAH Copy Duplicate = COPY or = CODU AND BAH/To/BICFI must match Instructed Agent/BICFI, except where BAH Copy Duplicate = COPY or = CODU. This rule is inherited verbatim from CBPR+. Lynx_From_To_Instructing_Agent_Instructed_Agent_BICFI_2_FormalRule: BAH/From/BICFI must match Instructing Agent/BICFI if Copy Duplicate is absent AND BAH/To/BICFI must match Instructed Agent/BICFI if Copy Duplicate is absent. This rule is inherited verbatim from CBPR+.

## Textual Rules

Applicable to all agents (except From/To in the BAH and Instructing/Instructed Agents)

Lynx_Agent_National_Only_TextualRule:

Whenever Debtor Agent, Creditor Agent and all Agents in between are located within the same country, the Clearing System Member Identification only may be used. This rule is inherited verbatim from CBPR+.

Lynx_Agent_Option_1_TextualRule: BICFI, complemented optionally with LEI (preferred option). This rule is inherited verbatim from CBPR+.

Lynx_Agent_Option_2_TextualRule: (Clearing System Member Identification OR LEI) AND (Name AND (Unstructured Postal Address OR [Structured Postal Address with minimum Town Name AND Country] OR [Hybrid Postal Address with minimum Town Name and Country]). It is recommended to also add the Post Code when available. This rule is inherited verbatim from CBPR+.

#### Lynx_Agent_Option_3_TextualRule:

Name AND (Unstructured OR [Structured Postal Address with minimum Town Name AND Country] OR [Hybrid Postal Address with minimum Town Name and Country]). It is recommended to also add the Post Code when available. This rule is inherited verbatim from CBPR+.

<!-- page 25 -->

## Lynx agents

Textual Rules added at message level applicable to all Agents: If BICFI is present, then (Name AND Postal Address) are NOT allowed (Clearing System Member Identification and LEI may complement) – However, in case of conflicting information, the BIC will always take precedence. If BICFI is absent, (Name AND Postal Address) OR Clearing System Member Identification must be present and both are allowed together. These rules are inherited verbatim from CBPR+.

Lynx parties Formal rules / restrictions **Applicable to all parties (except where noted)** Contact details is removed Identification/Org ID/Other and Identification/Private ID/Other are both limited to 2 repetitions. Postal Address/Address Type is removed. Town Name and Country are mandatory for Structured Postal Address Postal Address/Address Line is restricted to 3 lines of 70 characters. Lynx_Party_Name_Postal_Address_FormalRule: If Postal Address is present, then Name is mandatory (except Parties in Structured Remittance Information component). This rule is inherited verbatim from CBPR+. Applicable only to Debtor and Creditor Lynx_Party_Name_Any_BIC_FormalRule: If AnyBIC is absent, then Name is mandatory and it is also recommended to provide the Postal Address. This rule is inherited verbatim from CBPR+. Lynx_GracePeriod_Structured_FormalRule:

<!-- page 26 -->

## Lynx parties

If Postal Address is used, and if Address Line is absent, then Country and Town Name must be present. This rule is inherited verbatim from CBPR+.

#### Applicable only to Debtor

Identification/Org ID/Other/Scheme Name and Identification/Private ID/Other/Scheme Name are both mandatory (Code only, Proprietary is removed).

Applicable only to From/To in the BAH (Org ID)

Organization Identification (Org ID) component is removed (only FI ID is allowed in From/To)

Applicable only to Ultimate Debtor, Initiating Party, Ultimate Creditor and Structured Remittance Parties

2 Repetition of Address Line is allowed (with Town Name and Country mandatory)

## Textual Rules

Applicable only to Debtor and Creditor

Lynx_Debtor/Creditor_Any_BIC_Presence_TextualRule:

If AnyBIC is present, then Name AND Postal Address are NOT allowed (other elements remain optional) - However, in case of conflicting information, AnyBIC will always take precedence. This rule is inherited verbatim from CBPR+.

Lynx_Debtor/Creditor_Option_1_TextualRule: Identification/Organization Identification/AnyBIC AND (Account Number OR Organization Identification/Other). This rule is inherited verbatim from CBPR+.

#### Lynx_Debtor/Creditor_Option_2_TextualRule:

Name AND (Unstructured OR [Structured Postal Address with Town Name and Country mandatory (+ Post Code when available)] Or [Hybrid Postal Address with minimum Town Name and Country]) AND (Account Number OR Identification/Organization or Private). This rule is inherited verbatim from CBPR+.

Lynx_Debtor/Creditor_JurisdictionsOnly_Option_3_TextualRule: For Jurisdictional transactions, Name is mandatory with either Account OR Identification (that is within a

<!-- page 27 -->

## Lynx parties

country or for regions under same legislations – e.g. EEA). Countries impacted by the Jurisdictional rule:

Belgium, Bulgaria, Czechia, Denmark, Germany, Estonia, Ireland, Greece, Spain, France, Croatia, Italy, Cyprus, Latvia, Lithuania, Luxembourg, Hungary, Malta, Netherlands, Austria, Poland, Portugal, Romania, Slovenia, Slovakia, Finland, Sweden, Iceland, Liechtenstein, Norway.  Note: The jurisdictional rules apply only when all agents in the payment chain underly the same jurisdiction. This rule is inherited verbatim from CBPR+.

Textual Rules added at message level applicable to Debtor and Creditor:

If AnyBIC is present, then (Name AND Postal Address) are NOT allowed (other elements remain optional) However, in case of conflicting information, AnyBIC will always take precedence. If Name is present, it is recommended to use Postal Address. These rules are inherited verbatim from CBPR+.

Applicable only to Ultimate Debtor

Lynx_Ultimate_Debtor_Option_1_TextualRule:

Name AND [(Structured Postal Address) OR (Hybrid Postal Address) with minimum Town Name and Country (+ recommend to add Post Code when available). This rule is inherited verbatim from CBPR+.

Lynx_Ultimate_Debtor_Option_2_TextualRule:

Name AND [(Structured Postal Address) OR (Hybrid Postal Address) with minimum Town Name and Country (+ recommend to add Post Code when available) AND Identification: Organization or Private. This rule is inherited verbatim from CBPR+.

Applicable only to Ultimate Creditor

Lynx_Ultimate_Creditor_Option_1_TextualRule:

Name AND [(Structured Postal Address) OR (Hybrid Postal Address) with minimum Country (other elements are optional, e.g. Identification: Private or Organisation). This rule is inherited verbatim from CBPR+.

Applicable only to Ultimate Debtor and Ultimate Creditor

Lynx_Ultimate_Debtor/Ultimate_Creditor_Option_3/2_Jurisdictions_Only_TextualRule: For Jurisdictional transactions, Name AND/OR Identification (Private or Organisation) (that is within a country or for regions under same legislations – e.g. EEA).

<!-- page 28 -->

## Lynx parties

Countries impacted by the Jurisdictional rule:

Belgium, Bulgaria, Czechia, Denmark, Germany, Estonia, Ireland, Greece, Spain, France, Croatia, Italy, Cyprus, Latvia, Lithuania, Luxembourg, Hungary, Malta, Netherlands, Austria, Poland, Portugal, Romania, Slovenia, Slovakia, Finland, Sweden, Iceland, Liechtenstein, Norway. Note: The jurisdictional rules apply only when all agents in the payment chain underly the same jurisdiction. This rule is inherited verbatim from CBPR+.

Two of the formal rules listed above,

Lynx_From_To_Instructing_Agent_Instructed_Agent_BICFI_Rule_1_FormalRule and

Lynx_From_To_Instructing_Agent_Instructed_Agent_BICFI_Rule_2_FormalRule, mandate that the BICFI elements in the From and To components in the BAH must be the same (identical) as the BICFI elements in the Instructing Agent and Instructed Agent components in the core message (either pacs.008, pacs.009 (core and cov) or pacs.004). It is worth highlighting these formal rules since they create a formal and validate-able link between content/information in the BAH and content/information in the core message. The content of these elements must be identical or the message will be invalid.

A thorough review of all the formal rules and textual rules outlined above will be required in order to ensure proper identification of Agents and Parties in the Lynx core messages.

## **5. Payment returns (pacs.004)**

The pacs.004 payment return message is used to return a single credit transfer (pacs.008 or pacs.009) to the original Debtor. As mentioned at the end of section 3, Payments Canada will be implementing the SR2019 version of the pacs.004 (pacs.004.001.09). It should be noted that changes have been made to both the SR2020 and SR2021 versions of the pacs.004 (versions 10 and 11). For example, one of the changes made in the SR2020 version was the addition of all the Account information components for Agents and Parties in the Return Chain. Other changes may

<!-- page 29 -->

come in the future since pacs.004 is a relatively new message that does not have a direct equivalent in the old ‘MT’ flow. While we will start with the SR2019 version (to align with both CBPR+ and other jurisdictional implementations), it is perhaps important to note that, since the pacs.004 is relatively new, it may continue to evolve in the coming few years to meet the changing needs of the global payments community.

## 5.1  Settlement mechanism and settlement priority for pacs.004

Because the SR2019 version of the pacs.004 does not contain a Payment Type/Local Instrument component, Lynx will use the Original Transaction Reference/Payment Type/Local Instrument/Proprietary element to indicate the settlement mechanism and settlement priority for the pacs.004 payment return message. This is a workaround since this component is normally used to indicate the ORIGINAL information from the pacs.008 or pacs.009. This is documented in detail in the pacs.004 Lynx ISO 20022 Message Specification document.

## 5.2  The use of the related BAH in a pacs.004

When sending a pacs.004 in Lynx, it is recommended to refer to the original pacs.008 BAH or pacs.009 BAH content in the Related component of the pacs.004 BAH.

## 5.3  Return Chain component

The pacs.004 contains a mandatory Return Chain component. This component must contain the Agents and Parties from the perspective of the Payment Return and not from the perspective of the original payment (pacs.008 or pacs.009). Information related to Agents and Parties from the original payment should be provided in the Original Transaction Reference component. It is recommended to provide as much information about the original pacs.008 or pacs.009 as possible in order to help facilitate reconciliation back to the original payment.

<!-- page 30 -->

## **Appendix 1 - Definition of Terms/Glossary**

|Acronym/Term|Definition|
|---|---|
|CBPR+|Cross Border Payments and Reporting plus<br>(CBPR) - a market practice working group<br>formed by SWIFT made up of international<br>payments experts from large global banks<br>representing 17+ countries whose mission is<br>to formulate global market practice and<br>implementation guidelines for the migration to<br>ISO 20022.<br>The specifications developed by the CBPR+<br>group are aligned with the Payments Market<br>Practice Group (PMPG) High-Value Payment<br>System Plus (HVPS+) and with SLAs and<br>market practice for SWIFT gpi, ensuring the<br>consistency of data for payments that include<br>one or more high value payment systems in<br>their end-to-end processing.|
|HVPS+|A market practice group organized by SWIFT<br>made up of high-value system operators and<br>global financial institutions (under the<br>sponsorship of the Payments Market Practice<br>Group (PMPG)) whose mission is to promote<br>harmonization and alignment around the use<br>of ISO 20022 in high-value payment systems.|

<!-- page 31 -->

|Acronym/Term|Definition|
|---|---|
|ISO 20022|The universal financial industry message<br>scheme is the platform, managed under the<br>auspices of ISO (the International Organization<br>for Standardization), to develop all financial<br>messages. It is a “recipe” to develop message<br>standards. The main ingredients of this recipe<br>are a development methodology, a registration<br>process and a central repository. This flexible<br>framework allows communities of users and<br>message development organizations to define<br>message sets according to an internationally<br>agreed approach using internationally agreed<br>business semantics and, whenever desirable,<br>to migrate to the use of a common XML or<br>ASN.1-based syntax.|
|SWIFT FIN Service|SWIFT messaging service for MT messages.|
|SWIFTNet InterAct|SWIFT messaging service for MX (ISO 20022)<br>messages.|

<!-- page 32 -->

## **Appendix 2 - ISO 20022 Message Development Group Information**

## Terms of Reference

### Members

- Recommended for ACSS Direct Clearers as well as Lynx Direct Participants, PSPC, Bank of Canada, and small number of Indirect Clearers/Participants with very good knowledge of their organization’s payment processing as well as a solid understanding of ISO 20022 payment related messages.

- Representative of Payments Canada’s Stakeholder Advisory Council.

- Payments Canada representation (Representative from each Pillar, as required).

### Mandate

- To provide input and advice related to the use of ISO 20022 for the exchange, clearing and settlement of all electronic payments identified in the Modernization plan (including RTR, Lynx and AFT) ensuring consistency in message development across systems while maintaining global best practices.

### Key roles and responsibilities

- To validate the ISO 20022 messages defined by Payments Canada for use by the Real. Time Rail, Lynx and AFT for the purposes of clearing and settlement as well as payment initiation and reporting.

- To ensure consistency in the definition of the messages across systems and global market practices to facilitate domestic and global interoperability.

- To provide feedback into the work of international global practice organizations as they relate to the definition of ISO 20022 messages for the aforementioned system.

### Engagement and meeting structure

- Co-Chairs: Member rep and Payments Canada rep.

- Meeting Frequency: Every 3-4 weeks as needed.

<!-- page 33 -->

- Circulation of Papers: Materials to be available 5 business days prior to each meeting.

- Meeting Minutes: Decision Log, Action Items and Highlights to be tabled at each meeting.

- Quorum: Since these are working groups, the Co-chairs may determine if there is sufficient participation. Quorum is not necessary.

### Current Members

|ADP|CIBC|National Bank of Canada|
|---|---|---|
|ATB|Central One|Payments Canada|
|Bank of America|Citibank|PSPC|
|Bank of Canada|Desjardins|Royal Bank of Canada|
|Bank of Montreal|Laurentian Bank|State Street|
|Bank of Nova Scotia|ICICI Bank|TD Bank|
|BNP Paribas|J.P. Morgan Canada|Wells Fargo|

<!-- page 34 -->

## **Appendix 3 - Summary of Differences Between CBPR+ and Lynx ISO 20022 Messages**

Most of the differences between the published CBPR+ guidelines/messages and the Lynx guidelines/messages are related to the fact that the CBPR+ guidelines are designed for payments that settle between cross-border correspondents and not payments that are domestically centrally-cleared and settled through a central bank or central-payment-processing infrastructure.

|Lynx|CBPR+|
|---|---|
|Differences in BAH||
|Character Set (element) is removed|Character Set (element) is left optional|
|Business Service must contain<br>paymentsca.lynx.02 for pacs.008, pacs.009<br>core and pacs.004, and must contain<br>paymentsca.lynx.cov.02 for pacs.009 cov|Business Service must contain<br>swift.cbprplus.02 for pacs.008, pacs.009 core<br>and pacs.004, and must contain<br>swift.cbprplus.cov.02 for pacs.009 cov|
|Related BAH is left unrestricted to allow<br>maximum flexibility to provide details from<br>any related message.|Related BAH has similar restrictions to the main<br>BAH (OrgID is removed from From/To,<br>Character Set (element), Possible Duplicate,<br>Signature are also removed.|
|Differences in pacs.008 and pacs.009||
|Allows only CLRG (Clearing) as Settlement<br>Method (INDA, INGA and COVE removed) in<br>the Group Header. Given this, Clearing System<br>is mandatory (Code only) and Settlement<br>Account and all three Reimbursement Agents<br>are removed.|Allows only INDA, INGA and COVE as<br>Settlement Method (CLRG removed, COVE<br>allowed for pacs.008 only) in the Group Header.<br>Given this, Clearing System is removed and<br>Settlement Account is left optional (all three<br>Reimbursement Agents are also left optional in<br>pacs.008 only).|
|Payment Type/Clearing Channel is removed.|Payment Type/Clearing Channel is left optional.|
|Payment Type/Local Instrument is mandatory.|Payment Type/Local Instrument is left optional.|

<!-- page 35 -->

|Lynx|CBPR+|
|---|---|
|Interbank Settlement Amount is CAD only.|Interbank Settlement Amount allows any<br>currency.|
|Differences in pacs.004||
|Allows only CLRG (Clearing) as Settlement<br>Method (INDA, INGA and COVE removed) in<br>the Group Header. Given this, Clearing System<br>is mandatory (Code only) and Settlement<br>Account is removed.|Allows only INDA and INGA Settlement<br>methods (CLRG and COVE removed) in the<br>Group Header. Given this, Clearing System is<br>removed and Settlement Account is optional.|
|Return Identification is made mandatory and<br>restricted to Max16Text.|Return Identification is left optional and<br>unrestricted as Max35Text.|
|Returned Interbank Settlement Amount is CAD<br>only.|Returned Interbank Settlement Amount allows<br>any currency.|
|Original Transaction Reference/Payment<br>Type/Local Instrument is made mandatory.|Original Transaction Reference/Payment<br>Type/Local Instrument is left optional.|
|In Original Transaction Reference, all options<br>are allowed for Settlement Method (CLRG<br>recommended for Lynx Payment Return).<br>Given this, Clearing System and Settlement<br>Account are both left optional.|In Original Transaction Reference, only INDA,<br>INGA and COVE are allowed for Settlement<br>Method (CLRG is removed). Given this, Clearing<br>System is removed and Settlement Account is<br>left optional.|
|In Original Transaction Reference, Creditor<br>Scheme ID, Mandate Related Information and<br>Payment Type Information/Sequence Type are<br>removed (no Direct Debits in Lynx).|In Original Transaction Reference, Creditor<br>Scheme ID, Mandate Related Information and<br>Payment Type Information/Sequence Type are<br>left optional.|
|Lynx does not include any wording in their<br>Structured Remittance Textual Rule related to<br>the use of this component being subject to<br>any bilateral or multilateral agreement (use of<br>this component is already implied in the Lynx|CBPR+ includes wording in their Structured<br>Remittance Textual Rule to say that the use of<br>Structured Remittance Information must be<br>bilaterally or multilaterally agreed.|

<!-- page 36 -->

|Lynx|CBPR+|
|---|---|
|Rules).||

## **Appendix 4 – Sample Messages**

pacs.008.001.08

<?xml version="1.0" encoding="UTF-8"?> <AppHdr xmlns="urn:iso:std:iso:20022:tech:xsd:head.001.001.02" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"> <Fr> <FIId> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </FIId> </Fr> <To> <FIId> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </FIId> </To> <BizMsgIdr>1234567890</BizMsgIdr> <MsgDefIdr>pacs.008.001.08</MsgDefIdr> <BizSvc>paymentsca.lynx.02</BizSvc> <CreDt>2020-02-02T14:02:02.004-05:00</CreDt> </AppHdr> <Document xmlns="urn:iso:std:iso:20022:tech:xsd:pacs.008.001.08" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"> <FIToFICstmrCdtTrf>

<!-- page 37 -->

<GrpHdr> <MsgId>1234567890</MsgId> <CreDtTm>2020-02-02T14:02:02.002-05:00</CreDtTm> <NbOfTxs>1</NbOfTxs> <SttlmInf> <SttlmMtd>CLRG</SttlmMtd> <ClrSys> <Cd>LYX</Cd> </ClrSys> </SttlmInf> </GrpHdr> <CdtTrfTxInf> <PmtId> <InstrId>reference1</InstrId> <EndToEndId>EndToEndRef1</EndToEndId> <TxId>TransactionRef1</TxId> <UETR>eb6305c9-1f7f-49de-aed0-16487c27b42d</UETR> </PmtId> <PmtTpInf> <InstrPrty>HIGH</InstrPrty> <SvcLvl> <Cd>URGP</Cd> </SvcLvl> <LclInstrm> <Prtry>201</Prtry> </LclInstrm> <CtgyPurp> <Cd>CASH</Cd> </CtgyPurp> </PmtTpInf> <IntrBkSttlmAmt Ccy="CAD">100</IntrBkSttlmAmt> <IntrBkSttlmDt>2020-02-02</IntrBkSttlmDt> <SttlmPrty>URGT</SttlmPrty> <SttlmTmReq> <FrTm>20:03:02.002-05:00</FrTm> </SttlmTmReq> <InstdAmt Ccy="USD">70</InstdAmt> <XchgRate>0.7</XchgRate> <ChrgBr>SHAR</ChrgBr> <InstgAgt> <FinInstnId>

<!-- page 38 -->

<BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </InstgAgt> <InstdAgt> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </InstdAgt> <Dbtr> <Nm>Mr. Debtor Name</Nm> <PstlAdr> <StrtNm>Laurier</StrtNm> <BldgNb>250</BldgNb> <PstCd>K1R0A1</PstCd> <TwnNm>Ottawa</TwnNm> <CtrySubDvsn>ON</CtrySubDvsn> <Ctry>CA</Ctry> <PstlAdr> </Dbtr> <DbtrAcct> <Id> <Othr> <Id>123456789</Id> </Othr> </Id> </DbtrAcct> <DbtrAgt> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </DbtrAgt> <CdtrAgt> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </CdtrAgt> <Cdtr> <Nm>Creditor Name INC</Nm> <PstlAdr> <StrtNm>Toronto Street</StrtNm> <BldgNb>250</BldgNb>

<!-- page 39 -->

<PstCd>K1R0A1</PstCd> <TwnNm>Ottawa</TwnNm> <CtrySubDvsn>ON</CtrySubDvsn> <Ctry>CA</Ctry> </PstlAdr> <Id> <OrgId> <Othr> <Id>999888777</Id> </Othr> </OrgId> </Id> </Cdtr> <CdtrAcct> <Id>

<Othr> <Id>987654321</Id> </Othr> </Id> <Prxy> <Tp> <Cd>EMAL</Cd> </Tp> <Id>Sam.Ple@gmail.com</Id>

</Prxy> </CdtrAcct> <RmtInf> <Ustrd>This is a sample payment</Ustrd> </RmtInf> </CdtTrfTxInf>

</FIToFICstmrCdtTrf> </Document>

<!-- page 40 -->

pacs.009.001.08 cov <?xml version="1.0" encoding="UTF-8"?> <AppHdr xmlns="urn:iso:std:iso:20022:tech:xsd:head.001.001.02" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"> <Fr> <FIId> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </FIId> </Fr> <To> <FIId> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </FIId> </To> <BizMsgIdr>1234567890A</BizMsgIdr> <MsgDefIdr>pacs.009.001.08</MsgDefIdr> <BizSvc>paymentsca.lynx.cov.02</BizSvc> <CreDt>2020-02-02T14:02:02.004-05:00</CreDt> </AppHdr> <Document xmlns="urn:iso:std:iso:20022:tech:xsd:pacs.009.001.08" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"> <FICdtTrf> <GrpHdr> <MsgId>1234567890A</MsgId> <CreDtTm>2020-02-02T14:02:02.002-05:00</CreDtTm> <NbOfTxs>1</NbOfTxs> <SttlmInf> <SttlmMtd>CLRG</SttlmMtd> <ClrSys> <Cd>LYX</Cd> </ClrSys> </SttlmInf> </GrpHdr> <CdtTrfTxInf> <PmtId> <InstrId>reference2</InstrId>

<!-- page 41 -->

<EndToEndId>reference1</EndToEndId> <TxId>TransactionRef2</TxId> <UETR>eb6305c9-1f7f-49de-aed0-16487c27b42e</UETR> </PmtId> <PmtTpInf> <LclInstrm> <Prtry>2</Prtry> </LclInstrm> </PmtTpInf> <IntrBkSttlmAmt Ccy="CAD">100</IntrBkSttlmAmt> <IntrBkSttlmDt>2020-02-02</IntrBkSttlmDt> <InstgAgt> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </InstgAgt> <InstdAgt> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </InstdAgt> <Dbtr> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </Dbtr> <Cdtr> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </Cdtr> <UndrlygCstmrCdtTrf> <Dbtr> <Nm>Mr. Debtor Name</Nm> <PstlAdr> <StrtNm>Laurier</StrtNm> <BldgNb>250</BldgNb> <PstCd>K1R0A1</PstCd> <TwnNm>Ottawa</TwnNm> <CtrySubDvsn>ON</CtrySubDvsn> <Ctry>CA</Ctry>

<!-- page 42 -->

<PstlAdr> </Dbtr> <DbtrAgt> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </DbtrAgt> <CdtrAgt> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </CdtrAgt> <Cdtr> <Nm>Creditor Name INC</Nm> <PstlAdr> <StrtNm>Toronto Street</StrtNm> <BldgNb>250</BldgNb> <PstCd>K1R0A1</PstCd> <TwnNm>Ottawa</TwnNm> <CtrySubDvsn>ON</CtrySubDvsn> <Ctry>CA</Ctry> </PstlAdr> <Id> <OrgId> <Othr> <Id>999888777</Id> </Othr> </OrgId>

</Id> </Cdtr> </UndrlygCstmrCdtTrf>

</CdtTrfTxInf> </FICdtTrf>

</Document>

<!-- page 43 -->

pacs.004.001.09

<?xml version="1.0" encoding="UTF-8"?> <AppHdr xmlns="urn:iso:std:iso:20022:tech:xsd:head.001.001.02"> <Fr> <FIId> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </FIId> </Fr> <To> <FIId> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </FIId> </To> <BizMsgIdr>1234567890B</BizMsgIdr> <MsgDefIdr>pac.004.001.09</MsgDefIdr> <BizSvc>paymentsca.lynx.02</BizSvc> <CreDt>2020-06-23T09:10:09.999-05:00</CreDt> <Rltd> <Fr> <FIId> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </FIId> </Fr> <To> <FIId> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </FIId> </To> <BizMsgIdr>1234567890</BizMsgIdr> <MsgDefIdr>pacs.008.001.08</MsgDefIdr> <BizSvc>paymentsca.lynx.02</BizSvc> <CreDt>2020-02-02T14:02:02.004-05:00</CreDt>

<!-- page 44 -->

</Rltd> </AppHdr> <Document> xmlns="urn:iso:std:iso:20022:tech:xsd:pacs.004.001.09"> <PmtRtr> <GrpHdr> <MsgId>1234567890B</MsgId> <CreDtTm>2020-06-23T09:09:09.999-05:00</CreDtTm> <NbOfTxs>1</NbOfTxs> <SttlmInf> <SttlmMtd>CLRG</SttlmMtd> <ClrSys> <Cd>LYX</Cd> </ClrSys> </SttlmInf> </GrpHdr> <TxInf> <RtrId>RTRID12345</RtrId> <OrgnlGrpInf> <OrgnlMsgId>1234567890</OrgnlMsgId> <OrgnlMsgNmId>pacs.008.001.08</OrgnlMsgNmId> <OrgnlCreDtTm>2020-02-02T14:02:02.002-05:00</OrgnlCreDtTm> </OrgnlGrpInf> <OrgnlInstrId>reference1</OrgnlInstrId> <OrgnlEndToEndId>EndToEndRef1</OrgnlEndToEndId> <OrgnlUETR>eb6305c9-1f7f-49de-aed0-16487c27b42d</OrgnlUETR> <OrgnlClrSysRef>ORIGPCRNfrompacs.008</OrgnlClrSysRef> <OrgnlIntrBkSttlmAmt Ccy="CAD">100</OrgnlIntrBkSttlmAmt> <OrgnlIntrBkSttlmDt>2020-02-02</OrgnlIntrBkSttlmDt> <RtrdIntrBkSttlmAmt Ccy="CAD">100</RtrdIntrBkSttlmAmt> <IntrBkSttlmDt>2020-06-23</IntrBkSttlmDt> <SttlmPrty>NORM</SttlmPrty> <RtrdInstdAmt Ccy="CAD">100</RtrdInstdAmt> <ChrgBr>SHAR</ChrgBr> <InstgAgt> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </InstgAgt> <InstdAgt> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI>

<!-- page 45 -->

</FinInstnId> </InstdAgt> <RtrChain> <Dbtr> <Pty> <Nm>Creditor Name INC</Nm> <PstlAdr> <StrtNm>Toronto Street</StrtNm> <BldgNb>250</BldgNb> <PstCd>K1R0A1</PstCd> <TwnNm>Ottawa</TwnNm> <CtrySubDvsn>ON</CtrySubDvsn> <Ctry>CA</Ctry> </PstlAdr> <Id> <OrgId> <Othr> <Id>999888777</Id> </Othr> </OrgId> </Id> </Pty> </Dbtr> <DbtrAgt> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </DbtrAgt> <CdtrAgt> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </CdtrAgt> <Cdtr> <Pty> <Nm>Mr. Debtor Name</Nm> </Pty> </Cdtr> </RtrChain> <RtrRsnInf> <Rsn>

<!-- page 46 -->

<Cd>AC04</Cd> </Rsn> <AddtlInf>Additional return info here</AddtlInf> </RtrRsnInf> <OrgnlTxRef> <IntrBkSttlmAmt Ccy="CAD">100</IntrBkSttlmAmt> <Amt> <InstdAmt Ccy="USD">70</InstdAmt> </Amt> <IntrBkSttlmDt>2020-02-02</IntrBkSttlmDt> <SttlmInf> <SttlmMtd>CLRG</SttlmMtd> <ClrSys> <Cd>LYX</Cd> </ClrSys> </SttlmInf> <PmtTpInf> <InstrPrty>HIGH</InstrPrty> <SvcLvl> <Cd>URGP</Cd> </SvcLvl> <LclInstrm> <Prtry>2</Prtry> </LclInstrm> <CtgyPurp> <Cd>CASH</Cd> </CtgyPurp> </PmtTpInf> <RmtInf> <Ustrd>This is a sample payment</Ustrd> <Dbtr> <Nm>Mr. Debtor Name</Nm> <PstlAdr> <StrtNm>Laurier</StrtNm> <BldgNb>250</BldgNb> <PstCd>K1R0A1</PstCd> <TwnNm>Ottawa</TwnNm> <CtrySubDvsn>ON</CtrySubDvsn> <Ctry>CA</Ctry> <PstlAdr> </Dbtr>

<!-- page 47 -->

<DbtrAcct> <Id> <Othr> <Id>123456789</Id> </Othr> </Id> </DbtrAcct> <DbtrAgt> <FinInstnId> <BICFI>SNDRCATTXXX</BICFI> </FinInstnId> </DbtrAgt> <CdtrAgt> <FinInstnId> <BICFI>RCVRCATTXXX</BICFI> </FinInstnId> </CdtrAgt> <Cdtr> <Pty> <Nm>Creditor Name INC</Nm> <PstlAdr> <StrtNm>Toronto Street</StrtNm> <BldgNb>250</BldgNb> <PstCd>K1R0A1</PstCd> <TwnNm>Ottawa</TwnNm> <CtrySubDvsn>ON</CtrySubDvsn> <Ctry>CA</Ctry> </PstlAdr> <Id> <OrgId> <Othr> <Id>999888777</Id> </Othr> </OrgId> </Id> </Pty> </Cdtr> <CdtrAcct> <Id> <Othr> <Id>987654321</Id>

<!-- page 48 -->

<!-- Start of picture text -->
</Othr><br></Id><br><Prxy><br><Tp><br><Cd>EMAL</Cd><br></Tp><br><Id>Sam.Ple@gmail.com</Id><br></Prxy><br></CdtrAcct><br></OrgnlTxRef><br></TxInf><br></PmtRtr><br></Document><br><!-- End of picture text -->

END OF DOCUMENT
