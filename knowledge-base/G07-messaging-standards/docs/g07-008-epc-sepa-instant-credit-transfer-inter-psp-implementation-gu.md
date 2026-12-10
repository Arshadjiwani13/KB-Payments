---
document_id: g07-008
title: EPC — SEPA Instant Credit Transfer Inter-PSP Implementation Guidelines (EPC122-16, 2025 v1.0)
group: G07
group_title: Payment Messaging Standards
also_in:
- G01
- G02
source: European Payments Council
regulator: EPC
jurisdiction: EU
doc_type: specification
tier: 1A
status: in-force
effective_date: '2025-10-05'
licence: public
source_url: https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC122-16%20SCT%20Inst%20Inter-PSP%20IG%202025%20V1.0.pdf
format: pdf
page_count: 163
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 13e2df731abd9ba62d63c033d63db0df69f971b4031f5346d0c1756a776c19ad
converter: pymupdf4llm/2.0
tags:
- epc
- eu
- g07
- instant-payments
- iso20022
- sepa
- specification
---

# EPC — SEPA Instant Credit Transfer Inter-PSP Implementation Guidelines (EPC122-16, 2025 v1.0)

> **Publisher:** European Payments Council · **Jurisdiction:** EU · **Type:** specification · **Tier:** 1A · **Status:** in-force · **Date:** 2025-10-05  
> **Source:** <https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC122-16%20SCT%20Inst%20Inter-PSP%20IG%202025%20V1.0.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 163 · **Original:** [g07-008-epc-sepa-instant-credit-transfer-inter-psp-implementation-gu.pdf](../originals/g07-008-epc-sepa-instant-credit-transfer-inter-psp-implementation-gu.pdf)  
> ISO 20022 message rules for SCT Inst (10-second instant payments) incl. VoP-era 2025 rulebook changes

---

<!-- page 1 -->

**Published on 30 September 2026**

#### **<u>Important update</u>**

**The EPC has decided to delay the end date for the unstructured address format, from 15 November 2026 (initially 22 November 2026) to a future still to be defined date. The new end date will be determined in due course based on market and payment industry developments. Accordingly, the EPC will continue to support unstructured addresses beyond the previously announced deadline, and any reference to the 22 November 2026 deadline in this document should be disregarded.**

# **SEPA Instant Credit Transfer Scheme Inter-PSP Implementation Guidelines**

**EPC122-16 / 2025 Version 1.0  / Date issued: 28 November 2024 / Date effective: 5 October 2025 / Effective time: 03:30:00.000 CET**

## **Public**

#### **Abstract**

This document sets out the rules for implementing Version 1.1 of the 2025 SEPA Instant Credit Transfer Scheme

- Rulebook, based on the 2019 message version of the ISO 20022 standard.

<!-- page 2 -->

### **TABLE OF CONTENTS**

|**0**<br>**DOCUMENT INFORMATION  … 2**|
|---|
|0.1 REFERENCES … 2|
|0.2 CHANGEHISTORY … 2|
|0.3 PURPOSE OFDOCUMENT … 3|
|**1**<br>**INTRODUCTION  … 3**|
|1.1 COVERAGE OF THESEPA IMPLEMENTATIONGUIDELINES … 4|
|1.2 USE OF THESEGUIDELINES BY THE INSTRUCTING AND INSTRUCTED PARTIES … 6|
|1.3 NOTATIONCONVENTIONS … 7|
|1.4 CHARACTERSET … 8|
|1.5 GENERALMESSAGEELEMENTSPECIFICATIONS … 9|
|_1.5.1_<br>_BIC  … 9_|
|_1.5.2_<br>_Timestamps  … 9_|
|1.6 IMPLEMENTATION OFISO 20022 XMLRULES … 9|
|1.7 CHANGEOVERDATE … 9|
|**2**<br>**MANDATORY PSP-TO-PSP MESSAGES  … 10**|
|2.1 INTER-PSP PAYMENTDATASET(DS-02)  … 10|
|_2.1.1_<br>_Use of FI to FI Customer Credit Transfer (pacs.008.001.08)  … 10_|
|2.2 NEGATIVECONFIRMATIONMESSAGE(DS-03)  … 38|
|_2.2.1_<br>_Use of the FI to FI Payment Status Report (pacs.002.001.10)  … 38_|
|_2.2.2_<br>_Message Element Specifications  … 48_|
|2.3 POSITIVECONFIRMATIONMESSAGE(DS-03)  … 50|
|_2.3.1_<br>_Use of the FI to FI Payment Status Report (pacs.002.001.10)  … 50_|
|2.4 RECALL OF ANSCT INSTDATASET(DS-05)  … 59|
|_2.4.1_<br>_Use of FI-to-FI Payment Cancellation Request (camt.056.001.08)  … 59_|
|2.5 INTER-PSP NEGATIVERESPONSE TO ARECALL OF ANSCT INSTDATASET(DS-06)  … 69|
|_2.5.1_<br>_Use of Resolution of Investigation (camt.029.001.09)  … 69_|
|2.6 INTER-PSP POSITIVERESPONSE TO ARECALL OF ANSCT INSTDATASET(DS-06)  … 80|
|_2.6.1_<br>_Use of the Payment Return (pacs.004.001.09)  … 80_|
|2.7 REQUEST FORSTATUSUPDATE ON ARECALL OF ANSCT INST … 95|
|_2.7.1_<br>_Use of the FI to FI Payment Status Request (pacs.028.001.03)  … 95_|
|2.8 DATASET FOR THESCT INSTTRANSACTIONSTATUSINVESTIGATIONMESSAGESENT BY THE|
|ORIGINATORPSP (DS-07)  … 103|
|_2.8.1_<br>_Use of FI To FI Payment Status Request (pacs.028.001.03)  … 103_|
|2.9 REQUEST FORRECALL BY THEORIGINATORDATASET(DS-08)  … 111|
|_2.9.1_<br>_Use of FI To FI Payment Cancellation Request (camt.056.001.08)  … 111_|
|2.10<br>INTER-PSP NEGATIVERESPONSE TO THEREQUEST FORRECALL BY THEORIGINATORDATASET|
|<br>(DS-09) 121|
|_2.10.1_<br>_Use of Resolution of Investigation (camt.029.001.09)  … 121_|
|2.11<br>INTER-PSP POSITIVERESPONSE TO THEREQUEST FORRECALL BY THEORIGINATOR(DS-09)<br>132|
|_2.11.1_<br>_Use of inter-PSP return credit transfer message (pacs.004.001.09)  … 132_|
|2.12<br>REQUEST FORSTATUSUPDATE ON AREQUEST FORRECALL BY THEORIGINATOR … 147|
|_2.12.1_<br>_Use of FI To FI Payment Status Request (pacs.028.001.03)  … 147_|
|**3**<br>**LIST OF CHANGES IN THE SCT INST INTER-PSP IMPLEMENTATION GUIDELINES**|
|<br>**- RELATIVE TO 2023 VERSION V1.2  … 155**|

<!-- page 3 -->

#### **0** **<u>Document Information</u>**

#### **0.1 References**

This section lists relevant documents of interest.

||**Document**<br>**Number**|**Title**|**Issued by:**|
|---|---|---|---|
|[1]|EPC004-16|SEPA Instant Credit Transfer Scheme<br>Rulebook 2025 Version 1.1|EPC|
|[2]|-|ISO 20022 XML Credit Transfers and<br>Related Messages<br>Note: The 2025 IGs are based on the<br>2019 message version of ISO 20022.|ISO 20022|
|[3]|ISO 3166|Country Codes|ISO|
|[4]|ISO 4217|Currency Code List|ISO|
|[5]|ISO 9362|Business Identifier Codes (BIC)|ISO|
|[6]|ISO 13616|IBAN: International Bank Account<br>Number|ISO<sup>1</sup>|
|[7]|ISO 11649|Structured creditor reference to<br>remittance information|ISO|
|[8]|EPC217-08|SEPA Requirements for an Extended<br>Character Set|EPC|
|[9]|EPC230-15|Clarification Paper on the Use of Slashes<br>in References, Identifications and<br>Identifiers|EPC|
|[10]|-|XML Schema Part 2: Datatypes Second<br>Edition - W3C Recommendation 28<br>October 2004|W3C|
|[11]|EPC153-22|EPC Guidance Document: Provision of<br>Addresses under the EPC Payment<br>Schemes|EPC|
|[12]|EPC088-22|EPC Guidance Document – Improve<br>Transparency for Retail Payment End-<br>Users|EPC|

#### **0.2 Change History**

|**Issue**<br>**number**|**Dated**|**Reason for revision**|
|---|---|---|
|2017 V1.0|20161124|EPC Board approval November 2016|

> 1 See also <u>https://www.swift.com/standards/data-standards/iban-international-bank-accountnumber</u>

<!-- page 4 -->

|2017 V1.1|20170719|Scheme Management Board approval July 2017|
|---|---|---|
|2017 V1.2|20171114|Scheme Management Board approval October 2017|
|2019 V1.0|20181031|Scheme Management Board approval October 2018|
|2021 V1.0|20201029|Scheme Management Board approval October 2020|
|2023 V1.0|20220428|Scheme Management Board approval April 2022|
|2025 V1.0|20241031|Approval by the October 2024 Payment Scheme<br>Management Board (PSMB)|

#### **0.3 Purpose of Document**

The objective of these Guidelines is to define the rules to be applied to the interPayment Service Provider (PSP) ISO 20022 XML message standards for the implementation of the SEPA Instant credit transfers (SCT Inst) as defined in the SEPA Instant Credit Transfer Scheme Rulebook.

**Note:** In section 4.2.3. B of the SCT Inst Rulebook it is stated that “Participants are free to agree on a bilateral or multilateral basis with other Participants on a target maximum execution time of less than 5 seconds. This lower target maximum execution time only applies to those Participants that have concluded such agreement”. In this context it is advised to use data elements ‘Local Instrument’, ‘Category Purpose’ or a combination of these data elements to uniquely identify transactions falling under such agreements.

**Note:** The term “bank” has been replaced by “PSP” in all the EPC SEPA payment scheme rulebooks and associated implementation guidelines to formally reflect the changes introduced by the Payment Services Directive (PSD) to the categories of institutions that can offer payment services, and the variety in PSP categories that are eligible to adhere to the EPC SEPA payment schemes. However, please note that in the context of ISO, the term “bank” is still used.

**Note:** The term ‘Customer’ is to be understood as ‘Payment Service User’ (PSU), meaning a natural or legal person making use of a payment service in the capacity of payer, payee, or both. Such person can take up the role of Originator and/or Beneficiary under the Scheme.

#### **1** **<u>Introduction</u>**

This document sets out the SEPA rules for implementing the inter-PSP credit transfer ISO 20022 XML message standards. The SEPA Instant Credit Transfer Scheme Rulebook defines data sets which are implemented in the relevant ISO 20022 XML message standard as follows:

|**SEPA Instant Credit Transfer Scheme**<br>**Rulebook**|**ISO 20022 XML Message Standards**|
|---|---|
|DS-02_Inter-PSP Payment Dataset_|FI to FI Customer Credit Transfer<br>(pacs.008.001.08)|
|DS-03_Confirmation Message_|Negative confirmation (RJCT) – FI to FI<br>Payment Status Report<br>(pacs.002.001.10)|

<!-- page 5 -->

||Positive confirmation (ACCP) – FI to FI<br>Payment Status Report<br>(pacs.002.001.10)|
|---|---|
|_DS-05 The Recall of an SCT Inst Dataset_|FI to FI Payment Cancellation Request<br>(camt.056.001.08)|
|_DS-06 Response to a Recall of an SCT_<br>_Inst Dataset_|Negative Response: Resolution of<br>Investigation (camt.029.001.09)<br>Positive Response: Payment Return<br>(pacs.004.001.09)|
|_DS-07 Dataset for the SCT Inst_<br>_Transaction status investigation message_<br>_sent by the Originator PSP_|FI To FI Payment Status Request<br>(pacs.028.001.03)|
|_DS-08 Request for Recall by the_<br>_Originator Dataset_|FI to FI Payment Cancellation Request<br>(camt.056.001.08)|
|_DS-09 Response to the Request for Recall_<br>_by the Originator Dataset_|Negative Response: Resolution of<br>Investigation (camt.029.001.09)<br>Positive Response: Payment Return<br>(pacs.004.001.09)|
|_Request for Status Update on a Request_<br>_for Recall (step CT-02.07 under 4.3.2.2)_<br>_Request for Status Update on a Request_<br>_for Recall by the Originator (step 4C_<br>_under 4.3.2.3)_|FI To FI Payment Status Request<br>(pacs.028.001.03)|

The Guidelines for the inter-PSP instant credit transfer message standards are mandatory.

#### **1.1 Coverage of the SEPA Implementation Guidelines**

The purpose of the SEPA Implementation Guidelines, hereafter referred to as the Guidelines, is to provide guidance on the use of the Global ISO 20022 XML standards in making SEPA core payments as defined in the SEPA scheme rulebooks and supplemented by processing requirements.

<!-- page 6 -->

The Guidelines are fully aligned to the SEPA core requirements as defined in the Rulebook and identify message elements needed for inter-PSP processing while recognising message elements that may be available for use in Additional Optional Services (AOS), as shown below.

|**Glo**<br>**Message**<br>**elements from**<br>**the ISO**<br>**messages**<br>**corresponding to**<br>**Rulebook**<br>**requirements**<br>**EPC Implementa**<br>**Core Mandato**<br>**e**<br>-<br>**to be used a**<br>-<br>**to be used**<br>**(from or co**<br>**Note: yellow f**<br>**specific**|**bal ISO 20022 XML Mes**<br>**Message elements that**<br>**are mandatory in the**<br>**ISO messages or**<br>**needed for Inter-PSP**<br>**Processing**<br>**tion Guidelines for SEPA**<br>**ry subset, identifying**<br>**lements**<br>**s defined in ISO**<br>**with SEPA usage rules**<br>**mpleting the Rulebook)**<br>**ields can be used in a**<br>**way for an AOS.**|**sage Standards**<br>**Message**<br>**elements from**<br>**the ISO**<br>**messages**<br>**available for**<br>**use by AOS**<br>**within an EPC**<br>**Governance**<br>**framework**<br>**To be**<br>**developed and**<br>**documented**<br>**by AOS**<br>**Communities**|<br>**Message**<br>**elements**<br>**from ISO**<br>**messages not**<br>**applicable to**<br>**SEPA**<br>**Not available**<br>**for use in**<br>**SEPA**<br>**payments**|
|---|---|---|---|
||**SEPA Payments**|||

Figure 1

These Guidelines define the SEPA Core Mandatory Subset<sup>2</sup> of the Global ISO 20022 XML standard that consists of message elements:

- required in the Rulebook as business requirements

- needed for processing by PSPs and clearing and settlement mechanisms

These message elements define the **SEPA core service** and are denoted by yellow shading in the message structures given in the following chapters. Only these elements are further detailed with relevant SEPA core requirements, such as the use of the message element, its components or the values that must be used. Usage rules, for example, may indicate limits on the number of repetitions, or code value restrictions, while format rules may be used to indicate the allowable combinations of components of a message element.

These Guidelines also recognise message elements and the usage rules in the ISO 20022 XML standard that may be available for use in an AOS, subject to a governance framework to be defined by the EPC. The definition and documentation of these message elements are a matter for the AOS communities involved. These message elements are denoted by white shading.

Where there are message elements that do not apply to SEPA payments, these are denoted with red shading in the right-most column of the message structures. To date, few such message elements have been identified.

> 2 The SEPA Core Mandatory Subset is hereafter known as the SEPA core service.

<!-- page 7 -->

- **1.2 Use of these Guidelines by the instructing and instructed parties**<sup>**3**</sup>

   - SEPA core payments are executed using messages only containing message elements defined as part of the SEPA Core Mandatory Subset (shaded yellow in Figure 2).

   - Payments that include message elements that are defined and documented by AOS communities (shaded white/yellow in Figure 2) are considered as SEPA payments, but not as SEPA core payments.

   - It is the responsibility of the instructing PSP of the message to ensure that message elements defined for use in an AOS are only included in messages sent to AOS community members.

   - The instructed PSP receiving a message containing AOS-related message elements, but which is not a member of the AOS community, may ignore the information, that is, not use it for processing, nor forward it to the next party in the chain. The instructed PSP, however, may reject the message for this reason.

<!-- page 8 -->

#### **1.3 Notation Conventions**

The Guidelines are presented in a similar format than the one used in the ISO 20022 XML standard.

|**#**|**SEPA**<br>**Mul**|**Message Element**|**SEPA Core Requirements**|
|---|---|---|---|
|1.00|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2|**_SEPA Usage Rule(s)_** _(e.g. Mandatory)_<br>**_SEPA Format Rule(s)_**<br>**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>(Yellow: Message Element that is part of the SEPA<br>Core Service)|
||1..1||**XML Tag**<br>xs:choice|
|1.01|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2<br>++++Sublevel 3|**_SEPA Rulebook_** _(Attribute used in Rulebook)_<br>**_SEPA Usage Rule(s)_**(_e.g. Only ‘SEPA’ is allowed.)_<br>**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>(Yellow: Message Element that is part of the SEPA<br>Core Service)|
||||**_SEPA Code restrictions_**|
||||**_SEPA_**<br>_SingleEuroPaymentsArea_<br>_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|1.02|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2<br>++++Sublevel 3|**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>(White: Message Element that is not part of the Core<br>Service but is available for use in a SEPA AOS)|
|1.0n|0..1|Message root<br>+Group Header<br>++Sublevel 1|**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>(Red: Message Element that is not to be used in<br>SEPA Payments)|

Figure 2

#### Where:

- Column 1 indicates the message element Index number specific to these Implementation Guidelines.. Components of message elements that are not allowed in SEPA payments or where no SEPA requirements are defined are not displayed in full as the ISO 20022 XML standard applies.

- Column 2 indicates the mandatory or optional status and the number of repetitions defined by the SEPA Core Requirements, e.g.:

   - 0..1 element is optional and may only be present once

   - 0..n element is optional with unlimited repetition

   - 1..1 element is mandatory and must be present exactly once

   - 1..n element is mandatory with unlimited repetition

<!-- page 9 -->

The displayed SEPA multiplicity may thus differ from the one of the ISO 20022 XML standard. When an element is shaded yellow, possible remaining ISO 20022 occurrences are available for use in an AOS.

Empty elements are not allowed (i.e. a message shall not contain elements without content).

- Column 3 indicates the full path of an element where the last line contains the name of the message element as defined in the ISO 20022 XML standard. When an element contains sub-elements these are indented to the right and noted with a plus sign (+) per level.

- Column 4 specifies in italic characters the SEPA Core Requirements as additional rules to those specified in the ISO 20022 XML standard, which are shown in nonitalic characters.

   - When defined in the Rulebook, the attribute is indicated by the attribute name and where applicable, the number, i.e., AT-XXXX. Those message elements are shaded yellow.

   - When the message element relates to inter-PSP processing requirements, it is shaded yellow.

   - When the message element specified in the ISO 20022 XML standard is used for SEPA payments without change (regarding the definition and any usage rules), no specific SEPA Core requirements are provided and is shaded yellow.

   - When the message element is specified in the ISO 20022 XML standard as optional, but is mandatory in SEPA Core requirements, this is specified as ‘Mandatory’ and is shaded yellow.

   - When the message element is not available for use in SEPA payments, this is indicated with red shading. Note that these message elements are similarly not available for use in an AOS.

   - The SEPA length is indicated for every message element (if applicable), even if it is the same length as in the ISO 20022 XML standard.

Column 4 may also indicate conditional relations between message components or elements, e.g. either component 1 or component 2 must be present, component 1 and component 2 are mutually exclusive. For XML Tag “xs:choice” (containing just one subsequent component or element due to applied restrictions on subsequent components or elements) column 4 may indicate, that the “choice” nature is lost due to applied restrictions i.e. only one element is shaded yellow.

#### **1.4 Character Set**

The character set issue centres on the use of the full set characters in the message elements. Two considerations are:

- While PSPs must be allowed to use the character set currently in use at national level,

- PSPs throughout SEPA cannot be required to support the full character set used in SEPA countries.

Therefore:

- The ISO 20022 XML messages allow for the full range of global language requirements (UTF-8).

<!-- page 10 -->

- PSPs must be able to support the Latin character set commonly used in international communication, as follows:

a b c d e f g h i j k l m n o p q r s t u v w x y z A B C D E F G H I J K L M N O P Q R S T U V W X Y Z 0 1 2 3 4 5 6 7 8 9 / - ? : ( ) . , '  + Space

- References, identifications and identifiers must respect the following [9]:

   - Content is restricted to the Latin character set as defined above

   - Content must not start or end with a ‘/’

   - Content must not contain ‘//’s

Note: When a slash is used as delimiter between the attribute number (AT-XXXX) or code (ABCD) and the data content, no space is allowed directly after this slash.

However, there may be bilateral or multilateral agreements to support one or more sets of characters beyond the Latin character set referred to above.

#### **1.5 General Message Element Specifications**

#### **1.5.1 BIC**

The BIC used to identify financial institutions (Agents in the ISO 20022 XML standards) may be either BIC 11 or BIC 8.

Depending on the version of the ISO 20022 message used, the BIC of a financial institution may be populated either in a <BIC> or in a <BICFI> element (for the pacs.028 message).

#### **1.5.2 Timestamps**

Timestamps must be unambiguous and include milliseconds. The representation of milliseconds must follow the W3C recommendation” [10].

The Timestamp pattern included in the XSD is the following:

[0-9]{4}(-[0-9]{2}){2}T[0-9]{2}(:[0-9]{2}){2}(\.[0-9]{0,2}[1-9])?(Z|([-+][09]{2}(:[0-9]{2})?))

#### **1.6 Implementation of ISO 20022 XML rules**

This document should be read in conjunction with the ISO 20022 XML message standards.

#### **1.7 Change Over Date**

As from the change-over date, receiving PSPs may only receive messages, including the r-messages, in the new version.

**Note: As of 22 November 2026 at 03:30 CET only the use of structured and hybrid addresses will be allowed (i.e. the provision of unstructured addresses is no longer allowed as from this date). For further details, please see EPC Guidance Document “Provision of Addresses under the EPC Payment Schemes” [11].**

<!-- page 11 -->

#### **2** **<u>Mandatory PSP-to-PSP Messages</u>**

- **2.1 Inter-PSP Payment Dataset (DS-02)**

#### **2.1.1 Use of FI to FI Customer Credit Transfer (pacs.008.001.08)**

The message is used to transport the SCT Inst payment instruction from the Originator PSP to the Beneficiary PSP, directly or through intermediaries.

The message caters for a single payment instruction.

**Note:** The use of SCT Inst is implied by element ‘Local Instrument’ being mandatory and ‘Code’ set to “INST” (Instant Credit Transfer) only.

<!-- page 12 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FICustomer Credit Transfer V08|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|FITo FICustomer Credit Transfer V08<br>Scope<br>The<br>FinancialInstitutionToFinancialInstitutionCustom<br>erCreditTransfer message is sent by the debtor<br>agent to the creditor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system. It is used to move funds from a<br>debtor account to a creditor.<br>FIToFICstmrCdtTrf|
||||**Type**|FIToFICustomerCreditTransferV08|
|1.0|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr|
||||**Type**|GroupHeader93|
|1.1|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg<br>|
||||**Type**|BatchBookingIndicator|
|1.4|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Number Of Transactions|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _The number of transactions is limited to one._<br>Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText|
||||**Pattern**|[0-9]{1,15}|
|1.5|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>18|

<!-- page 13 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.6|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Total Interbank Settlement Amount|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**|**_le(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>_The fractional part has a maximum of two digits._<br>Total Interbank Settlement Amount<br>Total amount of money moved between the<br>instructing agent and the instructed agent.<br>TtlIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>**_ts_**<br>_2_<br>18|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999999999.99_|
|1.7|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the SCT Inst_<br>_Transaction._<br>**_le(s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|1.8|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Information<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>SttlmInf|
||||**Type**|SettlementInstruction7|
|1.9|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**|**_le(s)_** _Only "CLRG", "INGA" and "INDA" are allowed._<br>Settlement Method<br>Method used to settle the (batch of) payment<br>|
|||+++Settlement Method|**XML Tag**<br>|instructions.<br>SttlmMtd<br>|
||||**Type**|SettlementMethod1Code|
||||**_SEPA Code Res_**|**_trictions_**|
||||**_CLRG_**|_ClearingSystem_|
|||||_Settlement is done through a payment clearing_<br>_system._|
||||**_INDA_**|_InstructedAgent_<br>_Settlement is done by the agent instructed to_<br>_execute a payment instruction._|
||||**_INGA_**|_InstructingAgent_<br>_Settlement is done by the agent instructing and_<br>_forwarding the payment to the next party in the_<br>_payment chain._|
|1.10|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct|
||||<br>**Type**|CashAccount38|
|1.11|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys|
||||**Type**|ClearingSystemIdentification3Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 14 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.12|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Infrastructure through which the payment<br>instruction is processed, as published in an<br>external clearing system identification code list.<br>Cd<br>ExternalCashClearingSystem1Code<br>1<br>**..** 3<br>_1_<br>_.._ _3_|
|1.13|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Clearing system identification in a proprietary<br>form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.14|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Instructing Reimbursement Agent<br>Agent through which the instructing agent will<br>reimburse the instructed agent.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstgRmbrsmntAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.15|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructing reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstgRmbrsmntAgtAcct<br>CashAccount38|
|1.16|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Instructed Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If InstructedReimbursementAgent<br>contains a branch of the InstructedAgent, then the<br>party in InstructedAgent will claim<br>reimbursement from that branch/will be paid by<br>that branch.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstdRmbrsmntAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.17|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructed reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstdRmbrsmntAgtAcct<br>CashAccount38|
|1.18|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If ThirdReimbursementAgent contains a<br>branch of the InstructedAgent, then the party in<br>InstructedAgent will claim reimbursement from<br>that branch/will be paid by that branch.<br>ThrdRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 15 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.19|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct<br>CashAccount38|
|1.20|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation28|
|1.21|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>Priority2Code|
|1.22|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl|
||||**Type**|ClearingChannel2Code|
|1.23|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Mandatory._<br>_Only one occurence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.|
||||**XML Tag**<br>**Type**|<br>SvcLvl<br>ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|1.24|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the SCT Inst_<br>_Scheme._<br>**_e(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_SEPA_**|_SinleEuroPamentsArea_|
|||||_gy_<br>_Payment must be executed following the Single_<br>_Euro Payments Areascheme._|
|1.25|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|<br>Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
|1.26|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Length_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_1_<br>_.._ _35_<br>**_e(s)_** _Mandatory._<br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm<br>LocalInstrument2Choice|

<!-- page 16 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
||1..1||**XML Tag**|xs:choice|
|1.27|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the SCT Inst_<br>_Scheme_<br>**_le(s)_** _Only "INST" is allowed._<br>Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
||||**_SEPA Code Res_**|**_trictions_**|
||||**_INST_**|_InstantCreditTransfer_<br>_Transaction is related to an Instant Credit_<br>_Transfer._<br>_Use case example: SEPA Instant Credit Transfer_<br>_(SCT Inst)_|
|1.28|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br><br>|
|1.29|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Length_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_1_<br>_.._ _35_<br>_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>**_le(s)_** _Depending on the agreement between the_<br>_Originator and the Originator PSP, ‘Category_<br>_Purpose’ may be forwarded to the Beneficiary_<br>_PSP._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp<br>|
||||**Type**|CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|
|1.30|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|1.31|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|1.32|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Instructing Agent|<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>**_le(s)_** _Only 'BICFI' is allowed_<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 17 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.33|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only one occurence is allowed._<br>Credit Transfer Transaction Information<br>Set of elements providing information specific to<br>the individual credit transfer(s).<br>CdtTrfTxInf<br>CreditTransferTransaction39|
|2.1|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Payment Identification<br>Set of elements used to reference a payment<br>instruction.<br>PmtId<br>|
||||**Type**|PaymentIdentification7|
|2.2|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Instruction Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the instruction.<br>Usage: The instruction identification is a point to<br>point reference that can be used between the<br>instructing party and the instructed party to refer<br>to the individual instruction. It can be included in<br>several messages related to the instruction.<br>InstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|2.3|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>_AT-T014 Originator’s Reference to the SCT Inst_<br>_Transaction._<br>**_e(s)_** _A customer reference that must be passed on in_<br>_the end-to-end chain. In the event that no_<br>_reference was given, "NOTPROVIDED" must be_<br>_used._<br>End To End Identification<br>Unique identification, as assigned by the<br>initiating party, to unambiguously identify the<br>transaction. This identification is passed on,<br>unchanged, throughout the entire end-to-end<br>chain.<br>Usage: The end-to-end identification can be used<br>for reconciliation or to link tasks relating to the<br>transaction. It can be included in several<br>messages related to the transaction.<br>Usage: In case there are technical limitations to<br>pass on multiple references, the end-to-end<br>identification must be passed on throughout the<br>entire end-to-end chain.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 18 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.4|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T054 The Originator PSP’s reference number_<br>_of the SCT Inst Transaction message._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Originator’s PSP and is unique over time._<br>Transaction Identification<br>Unique identification, as assigned by the first<br>instructing agent, to unambiguously identify the<br>transaction that is passed on, unchanged,<br>throughout the entire interbank chain.<br>Usage: The transaction identification can be used<br>for reconciliation, tracking or to link tasks<br>relating to the transaction on the interbank level.<br>Usage: The instructing agent has to make sure<br>that the transaction identification is unique for a<br>pre-agreed period.<br>TxId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|2.5|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++UETR|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_.._ <br>UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|2.6|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.7|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation28|
|2.8|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the SCT Inst in Euro._<br>**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|2.9|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 19 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.10|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.<br>SttlmPrty<br>Priority3Code|
|2.11|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn<br>SettlementDateTimeIndication1|
|2.12|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Time Request|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Time Request<br>Provides information on the requested settlement<br>time(s) of the payment instruction.<br>SttlmTmReq|
||||**Type**|SettlementTimeRequest2|
|2.13|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Acceptance Date Time|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-T056 Timestamp of the SCT Inst Transaction._<br>**_s)_** _Mandatory._<br>_Timestamps must be unambiguous and include_<br>_milliseconds. The representation of milliseconds_<br>_must follow the W3C recommendation._<br>_Only UTC time format or local time with UTC_<br>_offset format can be used._<br>Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime<br>[0-9]{4}(-[0-9]{2}){2}T[0-9]{2}(:[0-9]{2}){2}|
|||||(\.[0-9]{0,2}[1-9])?(Z|([-+][0-9]{2}(:[0-9]{2})?))|
|2.14|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Pooling Adjustment Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Pooling Adjustment Date<br>Date used for the correction of the value date of a<br>cash pool movement that has been posted with a<br>different value date.<br>PoolgAdjstmntDt<br>ISODate|
|2.15|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructed Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>|Instructed Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>InstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>|
|2.16|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Exchange Rate|**_SEPA Inclusive_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|_0_<br>**..**<br>Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_<br>11|

<!-- page 20 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.17|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Charge Bearer|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only "SLEV" is allowed._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>ChrgBr<br>ChargeBearerType1Code|
||||**_SEPA Code Restr_**<br>|**_ictions_**<br>|
||||**_SLEV_**|_FollowingServiceLevel_<br>_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|2.18|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Charges Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the payment<br>transaction.<br>ChrgsInf|
||||**Type**|Charges7|
|2.19|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 1|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 1<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt1<br>BranchAndFinancialInstitutionIdentification6|
|2.20|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Previous Instructing Agent 1Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt1Acct<br>|
||||**Type**|CashAccount38|
|2.21|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 2|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 2<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt2<br>BranchAndFinancialInstitutionIdentification6|
|2.22|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Previous Instructing Agent 2Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt2Acct|
||||<br>**Type**|CashAccount38|
|2.23|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 3<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt3<br>BranchAndFinancialInstitutionIdentification6|
|2.24|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 3Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt3Acct<br>CashAccount38|
|2.25|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructing Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt|
||||**Te**|BranchAndFinancialInstitutionIdentification6|
|2.26|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructed Agent|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 21 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.27|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 1|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 1<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If more than one intermediary agent is<br>present, then IntermediaryAgent1 identifies the<br>agent between the DebtorAgent and the<br>IntermediaryAgent2.<br>IntrmyAgt1<br>BranchAndFinancialInstitutionIdentification6|
|2.28|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 1Account<br>Unambiguous identification of the account of the<br>intermediary agent 1 at its servicing agent in the<br>payment chain.<br>IntrmyAgt1Acct<br>CashAccount38|
|2.29|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 2|**ISO Name**<br>**ISO Definition**|Intermediary Agent 2<br>Agent between the debtor's agent and the<br>creditor's agent.|
||||**XML Tag**|Usage: If more than two intermediary agents are<br>present, then IntermediaryAgent2 identifies the<br>agent between the IntermediaryAgent1 and the<br>IntermediaryAgent3.<br>IntrmyAgt2|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.30|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 2Account<br>Unambiguous identification of the account of the<br>intermediary agent 2 at its servicing agent in the<br>payment chain.<br>IntrmyAgt2Acct|
||||**Type**|CashAccount38|
|2.31|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 3|**ISO Name**<br>**ISO Definition**|Intermediary Agent 3<br>Agent between the debtor's agent and the<br>creditor's agent.|
||||**XML Tag**<br>**Type**|Usage: If IntermediaryAgent3 is present, then it<br>identifies the agent between the<br>IntermediaryAgent 2 and the CreditorAgent.<br>IntrmyAgt3<br>BranchAndFinancialInstitutionIdentification6|
|2.32|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 3Account<br>Unambiguous identification of the account of the<br>intermediary agent 3 at its servicing agent in the<br>payment chain.<br>IntrmyAgt3Acct|
||||<br>**Type**|CashAccount38|
|2.33|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||**Type**|PartyIdentification135|
|2.34|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P006 Name of the Originator Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|

<!-- page 22 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.35|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.36|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**|_AT-P007 Identification code of the Originator_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>|
||||**XML Tag**|Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.37|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|2.38|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||<br>**Type**|PersonIdentification13|
|2.39|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode|
||||**Pattern**|[A-Z]{2,2}|
|2.40|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>|
||||**Type**|Contact4|
|2.41|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Initiating Party<br>Party that initiates the payment.<br>Usage: This can be either the debtor or a party<br>that initiates the credit transfer on behalf of the<br>debtor.<br>InitgPty<br>PartyIdentification135|
|2.42|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||<br>**Te**|PartIdentification135|
|2.43|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Name|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|y<br>_AT-P001 Name of the Originator._<br>**_e(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|

<!-- page 23 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.44|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P005 The address of the Originator (only_<br>_mandatory when the Originator PSP or the_<br>_Beneficiary PSP is located in a non-EEA SEPA_<br>_country or territory)_<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026 at 03:30 CET only the use of_<br>_structured and hybrid addresses will be allowed -_<br>_based on available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden. The use of ‘Country’ is_<br>_mandatory when either the Debtor Agent or_<br>_Creditor Agent is located in a non-EEA SEPA_<br>_country or territory._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.45|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.46|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.47|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.48|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lth_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_70_|
|2.49|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Building Number|**_eng_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|

<!-- page 24 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.50|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Building Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.51|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.52|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.53|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Room|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.54|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.55|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.56|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Town Location Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.57|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.58|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 25 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.59|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|
|2.60|0..2|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.61|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P004 Originator’s Identification Code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice<br>|
||1..1||**XML Tag**|xs:choice|
|2.62|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|2.63|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||**Type**|PersonIdentification13|
|2.64|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode|
||||**Pattern**|[A-Z]{22}|
|2.65|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|,<br>Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.66|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Mandatory._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||<br>**T**|ChAt38|
|2.67|1..1<br>1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Identification|**ype**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**XML Tag**|asccoun<br>**_le(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id<br>AccountIdentification4Choice<br>xs:choice|

<!-- page 26 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.68|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Identification<br>++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier<br>|
||||**Pattern**|[A-Z]{2,2}[0-9]{2,2}[a-zA-Z0-9]{1,30}|
|2.69|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr|
||||**Type**|GenericAccountIdentification1|
|2.70|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Type<br>Specifies the nature, or use of the account.<br>Tp<br>CashAccountType2Choice|
|2.71|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode|
||||**Pattern**|[A-Z]{3,3}|
|2.72|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 27 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.73|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Proxy|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>**_e(s)_** _AT-P003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned._<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.<br>Prxy|
||||<br>**Type**|ProxyAccountIdentification1|
|2.74|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-D002 The BIC code of the Originator PSP._<br>**_e(s)_** _Only 'BICFI' is allowed._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.75|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>|
||||**Type**|CashAccount38|
|2.76|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_e(s)_** _Only 'BICFI' is allowed._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.77|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|2.78|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>PartyIdentification135|

<!-- page 28 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.79|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-E001 The name of the Beneficiary._<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.80|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E004 The address of the Beneficiary._<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026 at 03:30 CET only the use of_<br>_structured and hybrid addresses will be allowed -_<br>_based on available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.81|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.82|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.83|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.84|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 29 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.85|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.86|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Building Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.87|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.88|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.89|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Room|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.90|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_..16_|
|2.91|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Town Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.92|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Town Location Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|2.93|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++District Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 30 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.94|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.95|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|
|2.96|0..2|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_le(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70|
||||**_SEPA Lenth_**|_1_<br>_70_|
|2.97|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification|**_g_**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>_AT-E005 The Beneficiary identification code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.98|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|2.99|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_le(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>|
||||**Type**|PersonIdentification13|
|2.100|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode|
||||**Pattern**|[A-Z]{22}|
|2.101|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|,<br>Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.102|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 31 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.103|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id|
||||**Type**|AccountIdentification4Choice<br>|
||1..1||**XML Tag**|xs:choice|
|2.104|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Identification<br>++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier|
||||**Pattern**|[A-Z]{22}[0-9]{22}[a-zA-Z0-9]{130}|
|2.105|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|,,,<br>Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr<br>|
||||**Type**|GenericAccountIdentification1|
|2.106|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Type<br>Specifies the nature, or use of the account.<br>Tp|
|||+++Type|**Type**|CashAccountType2Choice|
|2.107|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|
|2.108|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 32 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.109|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Proxy|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E003 The Proxy/alias of the account of the_<br>_Beneficiary._<br>**_e(s)_** _AT-E003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned._<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.<br>Prxy<br>ProxyAccountIdentification1|
|2.110|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>PartyIdentification135|
|2.111|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.112|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.113|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.114|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|

<!-- page 33 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.115|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||**Type**|PersonIdentification13|
|2.116|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>|
||||**Pattern**|[A-Z]{2,2}|
|2.117|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
||||**Type**|Contact4|
|2.118|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instruction For Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instruction For Creditor Agent<br>Further information related to the processing of<br>the payment instruction, provided by the<br>initiating party, and intended for the creditor<br>agent.<br>InstrForCdtrAgt|
||||**Type**|InstructionForCreditorAgent1|
|2.119|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instruction For Next Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Instruction For Next Agent<br>Further information related to the processing of<br>the payment instruction that may need to be acted<br>upon by the next agent.<br>Usage: The next agent may not be the creditor<br>agent.<br>The instruction can relate to a level of service,<br>can be an instruction that has to be executed by<br>the agent, or can be information required by the<br>next agent.<br>InstrForNxtAgt<br>|
||||**Type**|InstructionForNextAgent1|
|2.120|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Ta**|_AT-T007 The purpose of the SCT Inst Instruction._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers,<br>that is initiating party, (ultimate) debtor,<br>(ultimate) creditor to provide information<br>concerning the nature of the payment. Purpose is<br>a content element, which is not used for<br>processing by any of the agents involved in the<br>payment chain.<br>Pur|
||||**g**<br>**Type**|p<br>Purpose2Choice|
||1..1||**XML Tag**|xs:choice|
|2.121|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Purpose<br>+++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Underlying reason for the payment transaction, as<br>published in an external purpose code list.<br>Cd<br>ExternalPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|

<!-- page 34 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.122|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Purpose<br>+++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.123|0..<br>10|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Regulatory Reporting|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Regulatory Reporting<br>Information needed due to regulatory and<br>statutory requirements.<br>RgltryRptg<br>RegulatoryReporting3|
|2.124|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Tax|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax<br>Provides details on the tax.<br>Tax<br>TaxInformation8|
|2.125|0..<br>10|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Related Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Related Remittance Information<br>Provides information related to the handling of<br>the remittance information by any of the agents in<br>the transaction processing chain.<br>RltdRmtInf<br>RemittanceLocation7|
|2.126|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance Information._<br>**_(s)_** _Either ‘Structured’ or ‘Unstructured’ may be_<br>_present._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|

<!-- page 35 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.127|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Unstructured|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|**_(s)_** _‘Unstructured’ may carry structured remittance_<br>_information, as agreed between the Originator_<br>_and the Beneficiary._<br>_Only one occurrence of ‘Unstructured’ is_<br>_allowed._<br>_If the commercial trade name of the payee is_<br>_different from its legal name (AT-E001 The name_<br>_of the Beneficiary), then the commercial trade_<br>_name must be provided here. The location of_<br>_where the transaction took place (if different_<br>_from AT-E004 The address of the Beneficiary) as_<br>_well as the transaction date and time can also be_<br>_provided here. Each piece of information must be_<br>_followed by a slash to clearly differentiate from_<br>_the other information included under this data_<br>_element (a special character other than a slash_<br>_can be used instead (e.g., “+”) in case the slash_<br>_is used for other purposes). [Example: The_<br>_Shopping Paradise/Boulevard des Marchands_<br>_123/2020-12-24T11:37/Purchase Nr_<br>_1234567890AZ - Merry Christmas.] For further_<br>_information, please refer to “EPC088-22 EPC_<br>_Guidance Document – Improve Transparency for_<br>_Retail Payment End-Users”._<br>Unstructured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in an<br>unstructured form.<br>Ustrd<br>Max140Text<br>1<br>**..** 140<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _140_|
|2.128|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only one occurrence of ‘Structured’ is allowed._<br>_‘Structured’ can be used, provided the tags and_<br>_the data within the ‘Structured’ element (i.e._<br>_excluding <Strd> and </Strd>) do not exceed_<br>_140 characters in length._<br>Structured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in a<br>structured form.<br>Strd<br>StructuredRemittanceInformation16|
|2.129|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Referred Document Information<br>Provides the identification and the content of the<br>referred document.<br>RfrdDocInf|
|||++++ReferredDocumentInformation|**Type**|ReferredDocumentInformation7|
|2.130|0..1|<br>FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++ReferredDocumentAmount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Amount<br>Provides details on the amounts of the referred<br>document.<br>RfrdDocAmt<br>RemittanceAmount2|

<!-- page 36 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.131|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _When present, the Creditor PSP is not obliged to_<br>_validate the reference information._<br>_When used both ‘Type’ and ‘Reference’ must be_<br>_present._<br>Creditor Reference Information<br>Reference information provided by the creditor to<br>allow the identification of the underlying<br>documents.<br>CdtrRefInf<br>CreditorReferenceInformation2|
|2.132|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>Type<br>Specifies the type of creditor reference.<br>Tp|
|||+++++Type|**Type**|CreditorReferenceType2|
|2.133|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Code Or Proprietary<br>Coded or proprietary format creditor reference<br>type.<br>CdOrPrtry<br>CreditorReferenceType1Choice|
||1..1||**XML Tag**|xs:choice|
|2.134|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary<br>+++++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only "SCOR" is allowed._<br>Code<br>Type of creditor reference, in a coded form.<br>Cd<br>DocumentType3Code|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SCOR_**|_StructuredCommunicationReference_<br>_Document is a structured communication_<br>_reference provided by the creditor to identify the_<br>_referred transaction._|
|2.135|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary<br>+++++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Creditor reference type, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.136|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Issuer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if ‘Reference’ is populated with an_<br>_identifier issued or governed by a known_<br>_institution. E.g. “ISO” should be mentioned here_<br>_if ‘Reference’ is populated with a RF Creditor_<br>_Reference (ISO 11649)._<br>Issuer<br>Entity that assigns the credit reference type.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 37 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.137|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>_If a Creditor Reference contains a check digit,_<br>_the receiving PSP is not required to validate this._<br>_If the receiving PSP validates the check digit and_<br>_if this validation fails, the PSP may continue its_<br>_processing and send the transaction to the next_<br>_party in the chain._<br>_RF Creditor Reference must be used (ISO 11649)_<br>_in case "ISO" is mentioned under 'Issuer'._<br>Reference<br>Unique reference, as assigned by the creditor, to<br>unambiguously refer to the payment transaction.<br>Usage: If available, the initiating party should<br>provide this reference in the structured remittance<br>information, to enable reconciliation by the<br>creditor upon receipt of the amount of money.<br>If the business context requires the use of a<br>creditor reference or a payment remit<br>identification, and only one identifier can be<br>passed through the end-to-end chain, the<br>creditor's reference or payment remittance<br>identification should be quoted in the end-to-end<br>transaction identification.<br>Ref<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.138|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Invoicer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Invoicer<br>Identification of the organisation issuing the<br>invoice, when it is different from the creditor or<br>ultimate creditor.<br>Invcr|
||||**Type**|PartyIdentification135|
|2.139|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Invoicee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Invoicee<br>Identification of the party to whom an invoice is<br>issued, when it is different from the debtor or<br>ultimate debtor.<br>Invcee<br>|
||||**Type**|PartyIdentification135|
|2.140|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Tax Remittance<br>Provides remittance information about a payment<br>made for tax-related purposes.<br>TaxRmt<br>|
|||++++Tax Remittance|**Type**|TaxInformation7|
|2.141|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++GarnishmentRemittance|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Garnishment Remittance<br>Provides remittance information about a payment<br>for garnishment-related purposes.<br>GrnshmtRmt<br>Garnishment3|
|2.142|0..3|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Additional Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Remittance Information<br>Additional information, in free text form, to<br>complement the structured remittance<br>information.<br>AddtlRmtInf<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|

<!-- page 38 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.143|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|3.0|0..n|FITo FICustomer Credit Transfer V08<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 39 -->

#### **2.2 Negative Confirmation Message (DS-03)**

#### **2.2.1 Use of the FI to FI Payment Status Report (pacs.002.001.10)**

When the code “RJCT” (Rejected) is used in the ‘Group Status’ or ‘Transaction Status’, the message transports the negative confirmation between PSPs, directly or through intermediaries.

Reason code “TM01” (Invalid Cut-off Time) is the only reason code that can be used in a negative confirmation message to the Beneficiary PSP. Reason code “TM01” is not allowed in a negative confirmation message to the Originator PSP. Instead the code “AB05” (Time-out Creditor Agent) or “AB06” (Time-out Instructed Agent) can be used.

The message caters for a single negative confirmation instruction.

**Note:** Attribute AT-R001 ‘The type of R-message’ is implied by the ‘Message Name’, ‘pacs.002.001.10’, the ‘Original Message Name Identification’ must begin with ‘pacs.008’ (the addition of a variant number and version number is optional), ‘Group Status’ or ‘Transaction Status’  set to “RJCT” and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’.

**Note:** Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.”

<!-- page 40 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Negative Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FIPayment Status Report V10|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FIPayment Status Report V10<br>Scope<br>The FIToFIPaymentStatusReport message is sent<br>by an instructed agent to the previous party in the<br>payment chain. It is used to inform this party<br>about the positive or negative status of an<br>instruction (either single or file). It is also used to<br>report on a pending instruction.<br>FIToFIPmtStsRpt<br>FIToFIPaymentStatusReportV10|
|1.0|1..1|FITo FIPayment Status Report V10<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the status report<br>message.<br>GrpHdr<br>GroupHeader91|
|1.1|1..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>|
||||**Type**|ISODateTime|
|1.3|0..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.4|0..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>_Only one occurence is allowed._<br>Original Group Information And Status<br>Original group information concerning the group<br>of transactions, to which the status report<br>message refers to.<br>OrgnlGrpInfAndSts<br>OriginalGroupHeader17|

<!-- page 41 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Negative Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Message Name Identification|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.3|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Creation Date Time|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|2.4|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original message.<br>OrgnlNbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|2.5|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Original Control Sum<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>_17_<br>18|
|2.6|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Group Status|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R001 The type of R Message._<br>**_s)_** _Only "RJCT" is allowed._<br>_Either 'Group Status' or 'Transaction Status'_<br>_must be used._<br>Group Status<br>Specifies the status of a group of transactions.<br>GrpSts<br>ExternalPaymentGroupStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restri_**|**_ctions_**|
||||**_RJCT_**|_Rejected_<br>_Payment initiation or individual transaction_<br>_included in the payment initiation has been_<br>_rejected_|
|2.7|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_._<br>**_s)_** _Only one occurrence is allowed._<br>_Must be used when 'Group Status' is present._<br>Status Reason Information<br>Provides detailed information on the status<br>reason.<br>StsRsnInf<br>StatusReasonInformation12|

<!-- page 42 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Negative Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.8|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R002 The identification of the type of party_<br>_initiating the "R" message._<br>**_e(s)_** _Mandatory_<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_originating the status or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Orgtr|
||||<br>**Type**|PartyIdentification135|
|2.9|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Ta**|_AT-R004 The reason code for non-acceptance of_<br>_the SCT Inst Transaction._<br>**_e(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.<br>Rn|
||||**g**|s<br>|
||||**Type**|StatusReason6Choice|
||1..1||**XML Tag**|xs:choice|
|2.10|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Code|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Only "FF01" is allowed._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_FF01_**|_InvalidFileFormat_<br>|
|||||_File Format incomplete or invalid_|
|2.11|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.12|0..n|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105|
||||<br>**_SEPA Length_**|_1_<br>_.._ _105_|
|2.13|0..n|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Number Of Transactions Per Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Number Of Transactions Per Status<br>Detailed information on the number of<br>transactions for each identical transaction status.<br>NbOfTxsPerSts<br>NumberOfTransactionsPerStatus5|
|3.0|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only one occurence is allowed._<br>Transaction Information And Status<br>Information concerning the original transactions,<br>to which the status report message refers.<br>TxInfAndSts<br>PaymentTransaction110|

<!-- page 43 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Negative Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.1|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R003 The specific reference of the party_<br>_initiating the Reject._<br>**_e(s)_** _Mandatory._<br>_This ID must be forwarded to the Originator PSP_<br>_and optionally to the Originator (and therefore it_<br>_is not a point-to-point reference)._<br>Status Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the reported status.<br>Usage: The instructing party is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>StsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.2|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Original Group Information<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlGrpInf<br>|
||||**Type**|OriginalGroupInformation29|
|3.3|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Instruction Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.4|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SCT_<br>_Inst Instruction._<br>**_e(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.5|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lh_**|_AT-T054 The Originator PSP’s reference of the_<br>_SCT Inst Transaction message._<br>**_e(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.6|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original UETR|**_engt_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_.._ <br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|

<!-- page 44 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Negative Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.7|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Transaction Status|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R001 Type of R-message._<br>**_e(s)_** _Only "RJCT" is allowed._<br>_Either 'Group Status' or 'Transaction Status'_<br>_must be used._<br>Transaction Status<br>Specifies the status of a transaction, in a coded<br>form.<br>TxSts<br>ExternalPaymentTransactionStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_RJCT_**|_Rejected_<br>_Payment instruction has been rejected._|
|3.8|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Only one occurrence is allowed._<br>_Must be used when ‘Transaction Status’ is_<br>_present._<br>Status Reason Information<br>Provides detailed information on the status<br>reason.|
||||**XML Tag**<br>|StsRsnInf<br>|
||||**Type**|StatusReasonInformation12|
|3.9|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R002 The identification of the type of party_<br>_initiating the "R" message._<br>**_e(s)_** _Mandatory_<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_originating the status or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Orgtr<br>PartyIdentification135|
|3.10|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-R004 The reason code for non-acceptance of_<br>_the SCT Inst._<br>**_e(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.<br>Rsn<br>|
||||**Type**|StatusReason6Choice|
||1..1||**XML Tag**|xs:choice|
|3.11|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_See Message Element Specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4<br>_1_<br>_4_|
|3.12|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Proprietary|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 45 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Negative Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.13|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|3.14|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Charges Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Charges Information<br>Provides information on the charges related to the<br>processing of the rejection of the instruction.<br>Usage: This is passed on for information<br>purposes only. Settlement of the charges will be<br>done separately.<br>ChrgsInf<br>Charges7|
|3.15|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Acceptance Date Time|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T056 Timestamp of the SCT Inst Transaction._<br>**_(s)_** _Mandatory._<br>Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime|
|3.16|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Effective Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Effective Interbank Settlement Date<br>Date and time at which a transaction is completed<br>and cleared, that is, payment is effected.<br>FctvIntrBkSttlmDt<br>DateAndDateTime2Choice|
|3.17|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Account Servicer Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Account Servicer Reference<br>Unique reference, as assigned by the account<br>servicing institution, to unambiguously identify<br>the instruction.<br>AcctSvcrRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.18|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Lenth_**|_1_<br>_35_|
|3.19|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Instructing Agent|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 46 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Negative Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.20|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Instructed Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.21|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.22|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.23|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||**Type**|AmountType4Choice|
|3.24|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.25|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>|
|3.26|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.27|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Scheme Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|

<!-- page 47 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Negative Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.28|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.29|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|_AT-T001 The identification code of the SCT Inst_<br>_Scheme._<br>_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>**_e(s)_** _Mandatory._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PTIfi27|
|3.30|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Payment Method|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|aymentypenormaton<br>Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.31|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.32|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Remittance Information|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.33|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|3.34|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||<br>**Te**|Part40Choice|
|3.35|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Account|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|y<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||<br>**Type**|CashAccount38|
|3.36|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|_AT-D002 The BIC code of the Originator PSP._<br>**_e(s)_** _Mandatory._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BhAdFiilIiiIdifii6|
|3.37|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|rancnnancansttutonentcaton<br>Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|

<!-- page 48 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Negative Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.38|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.39|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>CashAccount38|
|3.40|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|3.41|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|3.42|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr|
||||**Type**|Party40Choice|
|3.43|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Purpose|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp|
||||**Type**|Purpose2Choice|
|3.44|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.|
||||**XML Tag**|SplmtryData|
||||<br>**Type**|SupplementaryData1|
|4.0|0..n|FITo FIPayment Status Report V10<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 49 -->

#### **2.2.2 Message Element Specifications**

The reasons for a negative confirmation of the SCT Inst present in the Rulebook are mapped to ISO codes as follows (applies only to ‘Transaction Information And Status’):

|**ISO Code**|**ISO Name**|**SEPA Core Reason as specified in**<br>**the Rulebook**|
|---|---|---|
|AB05|TimeoutCreditorAgent|Transaction stopped due to timeout at<br>the Creditor Agent.|
|AB06|TimeoutInstructedAgent|Transaction stopped due to timeout at<br>the Instructed Agent.|
|AB07|OfflineAgent|Agent of message is not online.<br>Generic usage if it cannot be<br>determined who exactly is not online.|
|AB08|OfflineCreditorAgent|Creditor Agent is not online.|
|AB09|ErrorCreditorAgent|Transaction stopped due to error at the<br>Creditor Agent.|
|AB10|ErrorInstructedAgent|Transaction stopped due to error at the<br>Instructed Agent.|
|AC01|IncorrectAccountNumber|Account identifier incorrect (i.e.<br>invalid IBAN)|
|AC04|ClosedAccountNumber|Account closed|
|AC06|BlockedAccount|Account blocked, reason not specified|
|AG01|TransactionForbidden|Credit transfer forbidden on this type<br>of account.|
|AG02|InvalidBankOperationCode|Operation/transaction code incorrect,<br>invalid file format<br>_Usage Rule_: To be used for incorrect<br>‘operation/transaction’ code.|
|AG09|PaymentNotReceived|Original payment never received.|
|AG10|AgentSuspended|Agent of message is suspended from<br>the Real Time Payment system.<br>Generic usage if it cannot be<br>determined who exactly is suspended.|
|AG11|CreditorAgentSuspended|Creditor Agent of message is<br>suspended from the Real Time<br>Payment system.|
|AM05|Duplication|Duplicate payment|
|AM23|AmountExceedsSettlementLimit|Transaction amount exceeds<br>settlement limit.|
|BE04|MissingCreditorAddress|Account address is invalid|
|MD07|EndCustomerDeceased|Beneficiary deceased|

SEPA Instant Credit Transfer Inter-PSP IGs 2025 Version 1.0 Approved                   Page 48

<!-- page 50 -->

|**ISO Code**|**ISO Name**|**SEPA Core Reason as specified in**<br>**the Rulebook**|
|---|---|---|
|MS02|NotSpecifiedReasonCustomer<br>Generated|By order of the Beneficiary|
|MS03|NotSpecifiedReasonAgentGenerated|Reason not specified|
|RC01|BankIdentifierIncorrect|PSP identifier incorrect (i.e. invalid<br>BIC)|
|RR01|MissingDebtorAccountOrIdentification|Regulatory Reason|
|RR02|MissingDebtorsNameOrAddress|Regulatory Reason|
|RR03|MissingCreditorsNameOrAddress|Regulatory Reason|
|RR04|RegulatoryReason|Regulatory Reason|
|DNOR|Debtor bank is not registered|Originator PSP is not registered under<br>this BIC in the CSM|
|CNOR|Creditor bank is not registered|Beneficiary PSP is not registered<br>under this BIC in the CSM|

Following code describes the only reason that can be used in a negative confirmation message to the Beneficiary PSP:

|**ISO Code**|**ISO Name**|**SEPA Core Reason as specified in**|
|---|---|---|
|||**the Rulebook**|
|TM01|InvalidCutOffTime|Time-out – maximum execution time<br>has been exceeded|

<!-- page 51 -->

#### **2.3 Positive Confirmation Message (DS-03)**

#### **2.3.1 Use of the FI to FI Payment Status Report (pacs.002.001.10)**

When the code “ACCP” (Accepted Customer Profile) is used in the ‘Group Status’, the message transports the positive confirmation between PSPs, directly or through intermediaries.

The message caters for a single positive confirmation instruction only.

**Note:** The use case of the message is implied by the Name’,‘pacs.002.001.10’, the ‘Original Message Name Identification’ must begin with ‘pacs.008’ (the addition of a variant number and version number is optional), ‘Group Status’ set to “ACCP” and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 52 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Positive Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FIPayment Status Report V10|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FIPayment Status Report V10<br>Scope<br>The FIToFIPaymentStatusReport message is sent<br>by an instructed agent to the previous party in the<br>payment chain. It is used to inform this party<br>about the positive or negative status of an<br>instruction (either single or file). It is also used to<br>report on a pending instruction.<br>FIToFIPmtStsRpt<br>FIToFIPaymentStatusReportV10|
|1.0|1..1|FITo FIPayment Status Report V10<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the status report<br>message.<br>GrpHdr<br>GroupHeader91|
|1.1|1..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>|
||||**Type**|ISODateTime|
|1.3|0..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.4|0..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>_Only one occurence is allowed_<br>Original Group Information And Status<br>Original group information concerning the group<br>of transactions, to which the status report<br>message refers to.<br>OrgnlGrpInfAndSts<br>OriginalGroupHeader17|

<!-- page 53 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Positive Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Message Name Identification|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>|
||||**Type**|ISODateTime|
|2.4|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original message.<br>OrgnlNbOfTxs<br>Max15NumericText<br>|
||||**Pattern**|[0-9]{1,15}|
|2.5|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Original Control Sum<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>_17_<br>18|
|2.6|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Group Status|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_s)_** _Mandatory._<br>_Only "ACCP" is allowed._<br>Group Status<br>Specifies the status of a group of transactions.<br>GrpSts<br>ExternalPaymentGroupStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restri_**|**_ctions_**|
||||**_ACCP_**|_AcceptedCustomerProfile_<br>_Preceding check of technical validation was_<br>_successful. Customer profile check was also_<br>_successful_|
|2.7|0..n|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_._<br>Status Reason Information<br>Provides detailed information on the status<br>reason.<br>StsRsnInf<br>StatusReasonInformation12|
|2.8|0..n|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Number Of Transactions Per Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Number Of Transactions Per Status<br>Detailed information on the number of<br>transactions for each identical transaction status.<br>NbOfTxsPerSts<br>NumberOfTransactionsPerStatus5|

<!-- page 54 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Positive Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.0|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>_Only once occurrence is allowed._<br>Transaction Information And Status<br>Information concerning the original transactions,<br>to which the status report message refers.<br>TxInfAndSts<br>PaymentTransaction110|
|3.1|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T055 The Beneficiary PSP’s reference of the_<br>_SCT Inst Transaction._<br>_This ID must be forwarded to the Originator PSP_<br>_and optionally to the Originator (and therefore it_<br>_is not a point-to-point reference)._<br>**_le(s)_** _Mandatory._<br>Status Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the reported status.<br>Usage: The instructing party is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>StsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.2|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Original Group Information<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlGrpInf|
||||**Type**|OriginalGroupInformation29|
|3.3|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Instruction Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|3.4|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-T014 The Originator’s reference of the SCT_<br>_Inst Instruction._<br>**_le(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|3.5|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-T054 The Originator PSP’s reference number_<br>_of the SCT Inst Transaction message._<br>**_le(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 55 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Positive Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.6|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|<br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.7|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Transaction Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Transaction Status<br>Specifies the status of a transaction, in a coded<br>form.<br>TxSts<br>ExternalPaymentTransactionStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|3.8|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Status Reason Information<br>Provides detailed information on the status<br>reason.<br>StsRsnInf<br>|
||||**Type**|StatusReasonInformation12|
|3.9|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Charges Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Charges Information<br>Provides information on the charges related to the<br>processing of the rejection of the instruction.<br>Usage: This is passed on for information<br>purposes only. Settlement of the charges will be<br>done separately.<br>ChrgsInf<br>Charges7|
|3.10|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Acceptance Date Time|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT- T056 Timestamp of the SCT Inst_<br>_Transaction._<br>**_e(s)_** _Mandatory._<br>Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime|
|3.11|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Effective Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Effective Interbank Settlement Date<br>Date and time at which a transaction is completed<br>and cleared, that is, payment is effected.<br>FctvIntrBkSttlmDt<br>|
||||**Type**|DateAndDateTime2Choice|
|3.12|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Account Servicer Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|Account Servicer Reference<br>Unique reference, as assigned by the account<br>servicing institution, to unambiguously identify<br>the instruction.<br>AcctSvcrRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.13|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Clearing System Reference|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 56 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Positive Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.14|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Instructing Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.15|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Instructed Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.16|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>|
||||**Type**|OriginalTransactionReference28|
|3.17|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.18|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||**Type**|AmountType4Choice|
|3.19|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.20|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|

<!-- page 57 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Positive Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.21|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.22|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.23|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.24|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>_AT-T001 The identification code of the SCT Inst_<br>_Scheme._<br>**_e(s)_** _Mandatory._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.25|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Tpe**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PamentMethod4Code|
|3.26|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Mandate Related Information|**y**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|y<br>Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.27|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Remittance Information|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf|
||||**Type**|RemittanceInformation16|
|3.28|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|3.29|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Part40Choice|
|3.30|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Account|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|

<!-- page 58 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Positive Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.31|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>_AT-D002 BIC code of the Originator PSP._<br>**_(s)_** _Mandatory._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.32|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct|
||||<br>**Type**|CashAccount38|
|3.33|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.34|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|3.35|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>|
|||+++Creditor|**Type**|Party40Choice|
|3.36|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>|
||||**Type**|CashAccount38|
|3.37|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr|
||||**Type**|Party40Choice|
|3.38|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Purpose|**ISO Name**<br>**ISO Definition**<br>**XML Ta**|Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Pur|
||||**g**<br>**Type**|p<br>Purpose2Choice|
|3.39|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 59 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Positive Confirmation**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.0|0..n|FITo FIPayment Status Report V10<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 60 -->

#### **2.4 Recall of an SCT Inst Dataset (DS-05)**

#### **2.4.1 Use of FI-to-FI Payment Cancellation Request (camt.056.001.08)**

The message is used to submit the request to cancel a pacs.008.001.08 or to cancel specified transactions from the Originator PSP to the next PSP in the chain or to the CSM, or from the CSM to the next PSP in the chain, where the following apply:

- Index 4.3 ‘Cancellation Identification’ can only be populated with AT-R053 ‘The specific reference of the PSP initiating the Recall’.

- Index 4.19 ‘Originator’ can only be populated with AT-R002 ‘Identification of the type of party initiating the R-message’.

- Index 4.20 ‘Reason’ is to be populated with AT-R051 ‘The Recall reason code’, where:

   - Index 4.21 ‘Code’ can only be populated with ISO codes “DUPL” (Duplicate payment), “FRAD” (Fraudulent origin) and “TECH” (Technical problem).

- Index 4.23 ‘Additional Information’ is allowed only when “FRAD” is used as Recall reason code and in such case is to be populated with AT-R052 ‘Additional Information to AT-R051 The Recall reason code.

The message caters for single or group cancellation requests. Group cancellation requests allow recall of single or multiple transactions from single or multiple original messages.

**Note** : Attribute AT-R001 ‘The type of R-message’ is implied by the ‘Message Name’ set to ‘camt.056.001.08’, the ‘Original Message Name Identification’ must begin with ‘pacs.008’ (the addition of a variant number and version number is optional),  ‘Reason’ set to “DUPL”, “FRAD” or ”TECH”” (under ‘Code’) and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’ .

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

**Note** : Only one Recall can be sent for a given SCT Inst Transaction during the periods mentioned in the SCT Inst Rulebook [1]. The Originator PSP is not allowed to send another SCT Inst Recall for the same initial SCT Inst Transaction.

<!-- page 61 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FIPayment Cancellation Request V08|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FIPayment Cancellation Request V08<br>Scope<br>The FIToFIPaymentCancellationRequest<br>message is sent by a case creator/case assigner to<br>a case assignee.<br>This message is used to request the cancellation<br>of an original payment instruction. The<br>FIToFIPaymentCancellationRequest message is<br>exchanged between the instructing agent and the<br>instructed agent to request the cancellation of a<br>interbank payment message previously sent (such<br>as FIToFICustomerCreditTransfer,<br>FIToFICustomerDirectDebit or<br>FinancialInstitutionCreditTransfer).<br>The FIToFIPaymentCancellationRequest<br>message supports both the request for<br>cancellation (the instructed agent - or assignee -<br>has not yet processed and forwarded the payment<br>instruction) as well as the request for refund<br>(payment has been fully processed already by the<br>instructed agent - or assignee).<br>FIToFIPmtCxlReq<br>FIToFIPaymentCancellationRequestV08|
|1.0|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.<br>Assgnmt<br>CaseAssignment5|
|1.1|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructing Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>Assgnr<br>Party40Choice|
|1.3|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructed Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>Assgne<br>Party40Choice|

<!-- page 62 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.4|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm<br>ISODateTime|
|2.0|0..1|FITo FIPayment Cancellation Request V08<br>+Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Case<br>Identifies the investigation case.<br>Case<br>Case5|
|3.0|0..1|FITo FIPayment Cancellation Request V08<br>+Control Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Control Data<br>Provides details on the number of transactions<br>and the control sum of the message.<br>CtrlData<br>ControlData1|
|3.1|1..1|FITo FIPayment Cancellation Request V08<br>+Control Data<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText|
||||**Pattern**|[0-9]{1,15}|
|3.2|0..1|FITo FIPayment Cancellation Request V08<br>+Control Data<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_|
||||**TotalDigits**|18|
|4.0|1..n|FITo FIPayment Cancellation Request V08<br>+Underlying|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Underlying<br>Identifies the payment instruction to be cancelled.<br>Undrlyg<br>UnderlyingTransaction23|
|4.1|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Original Group Information And<br>Cancellation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information And Cancellation<br>Provides information on the original message, to<br>which the cancellation refers.<br>OrgnlGrpInfAndCxl<br>OriginalGroupHeader15|
|4.2|1..n|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _Mandatory._<br>Transaction Information<br>Provides information on the original transactions<br>to which the cancellation request message refers.<br>TxInf<br>PaymentTransaction106|
|4.3|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R053 The specific reference of the Originator_<br>_PSP initiating the Recall._<br>**_s)_** _Mandatory._<br>_This ID must be forwarded in the handling of the_<br>_Recall message to the Beneficiary PSP and_<br>_optionally to the Beneficiary (and therefore it is_<br>_not a point-to-point reference)._<br>Cancellation Identification<br>Unique and unambiguous identifier of a<br>cancellation request, as assigned by the assigner.<br>Usage: The cancellation request identification can<br>be used for reconciliation or to link tasks relating<br>to the cancellation request.<br>CxlId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 63 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.4|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Case<br>Set of elements to uniquely and unambiguously<br>identify an exception or an investigation<br>workflow.<br>Case<br>Case5|
|4.5|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|4.6|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.7|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lth_**|**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|4.8|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++OriginalCreation DateTime|**_eng_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|4.9|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|4.10|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>_AT-T014 The Originator’s reference of the SCT_<br>_Inst Transaction._<br>**_e(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 64 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.11|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-T054 The Originator PSP’s reference of the_<br>_SCT Inst Transaction message._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|4.12|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original UETR|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|<br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|4.13|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.14|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the SCT Inst in euro._<br>**_(s)_** _Mandatory._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|4.15|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the SCT Inst_<br>_Transaction._<br>**_(s)_** _Mandatory._<br>Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|4.16|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 65 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.17|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne<br>BranchAndFinancialInstitutionIdentification6|
|4.18|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Cancellation Reason Information<br>Provides detailed information on the cancellation<br>reason.|
||||**XML Tag**|CxlRsnInf<br>|
||||**Type**|PaymentCancellationReason5|
|4.19|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_AT-R002 Identification of the type of party_<br>_initiating the "R"-message._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' for an Agent or ‘Name’ for a_<br>_non-financial institution._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the cancellation request.|
||||**XML Tag**|<br>Orgtr|
||||**Type**|PartyIdentification135|
|4.20|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**|_AT-R051 The Recall reason code._<br>**_(s)_** _Mandatory._|
|||++Transaction Information<br>|**ISO Name**<br>|Reason<br>|
|||+++Cancellation Reason Information<br>++++R|**ISO Definition**<br>**XML T**|Specifies the reason for the cancellation.<br>R|
|||eason|**ag**|sn<br>|
||||**Type**|CancellationReason33Choice|
||1..1||**XML Tag**|xs:choice|
|4.21|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _Only "DUPL", "FRAD" and "TECH" are_<br>_allowed._<br>Code<br>Reason for the cancellation request, in a coded<br>|
|||++++Reason<br>+++++Code|**XML Tag**<br>**Type**<br>|form.<br>Cd<br>ExternalCancellationReason1Code<br><br>|
||||**ISO Length**<br>**_SEPA Length_**|1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_DUPL_**|_DuplicatePayment_|
|||||_Payment is a duplicate of another payment._|
||||**_FRAD_**|_FraudulentOrigin_<br>_Cancellation requested following a transaction_<br>_that was originated fraudulently. The use of the_<br>_FraudulentOrigin code should be governed by_<br>_jurisdictions_|
||||**_TECH_**|_._<br>_TechnicalProblem_<br>_Cancellation requested following technical_|
|||||_problems resultinginanerroneoustransaction_|
|4.22|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Reason|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_._<br>Proprietary<br>Reason for the cancellation request, in a<br>proprietary form.<br>Prtry<br>Max35Text|
|||+++++Proprietary|**ISO Length**<br>**_SEPA Length_**|1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 66 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.23|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Additional Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lth_**|_AT-R052 Additional information to AT-R051 The_<br>_Recall reason code._<br>**_s)_** _Only allowed when "FRAD" is used as a Recall_<br>_reason code._<br>_Only one occurrence is allowed._<br>Additional Information<br>Further details on the cancellation request reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_105_|
|4.24|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference|**_eng_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>_An exact copy of all attributes of the initially sent_<br>_DS-02 which is to be cancelled._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|4.25|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_|
|4.26|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Amount|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**..**<br>Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|4.27|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|4.28|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODt|
|4.29|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Requested Execution Date|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ae<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|

<!-- page 67 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.30|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|4.31|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|4.32|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T001 The Identification code of the SCT Inst_<br>_Scheme._<br>_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation27|
|4.33|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd|
|||++++PaymentMethod|**Type**|PaymentMethod4Code|
|4.34|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|4.35|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T009 The Remittance information._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>|
||||**Type**|RemittanceInformation16|
|4.36|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>|
|4.37|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor|**Type**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Party40Choice<br>_AT-P001 The name of the Originator._<br>_AT-P005 The address of the Originator._<br>_AT-P004 The Originator's identification code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|

<!-- page 68 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.38|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|4.39|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.40|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|4.41|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Agent|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.42|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|4.43|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||<br>**Te**|Part40Choice|
|4.44|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Account|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|y<br>_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>|
|4.45|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**Type**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|CashAccount38<br>_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|

<!-- page 69 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.46|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SCT Inst Instruction._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|4.47|0..n|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|5.0|0..n|FITo FIPayment Cancellation Request V08<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 70 -->

**2.5 Inter-PSP Negative Response to a Recall of an SCT Inst Dataset (DS-06)**

#### **2.5.1 Use of Resolution of Investigation (camt.029.001.09)**

In the context of a Recall of an SCT Inst, this message is to be used to transmit a negative response to a:

- Recall message (FI-to-FI Payment Cancellation Request V01, camt.056.001.08);

- Request for Status Update on a Recall message (FI-to-FI Payment Status Request, pacs.028.001.03, refer to section ‘Request for Status Update on a Recall message below);

where the following apply:

- Index 3.0 ‘Status’: only sub-element ‘Confirmation’ can be used, populated with “RJCR” (Rejected Cancellation Request) only.

- Index 4.21 ‘Additional Information’ under ‘Cancellation Status Reason Information’:

   - A mandatory occurrence starting with “ATR053/” followed by the information as per attribute description ‘The specific reference of the Originator PSP initiating the Recall’.

`o` In addition:

- if index 4.19 ‘Code’ under ‘Reason’ is set to “LEGL”, two further occurrences are allowed to precise the reason and these must start with “ATR057/”, and/or

- if ‘Code’ under ‘Reason’ was “FRAD” (Fraudulent originated SCT Inst) in the camt.056 (DS-05), then up to ten further optional occurrences are allowed, all starting with “FRAD/” followed by all information available to file a legal claim to recover the funds in case of reason code ‘Fraudulent originated SCT Inst’.

`o` As a consequence, the ‘SEPA Mult.’ is set to [1..13].

The message caters for a single or group negative response.

**Note** : Attribute AT-R001 ‘The type of R-message’ is implied by the ‘Message Name’,‘camt.029.001.09’, the ‘Original Message Name Identification’ must begin with ‘pacs.008’ (the addition of a variant number and version number is optional), ‘Status’ set to “RJCR” and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 71 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Resolution Of Investigation V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Of Investigation V09<br>Scope<br>The ResolutionOfInvestigation message is sent by<br>a case assignee to a case creator/case assigner.<br>This message is used to inform of the resolution<br>of a case, and optionally provides details about.<br>- the corrective action undertaken by the case<br>assignee;<br>- information on the return where applicable.<br>The ResolutionOfInvestigation message should<br>be the sole message to respond to a cancellation<br>request. Details of the underlying transactions<br>and the related statuses for which the cancellation<br>request has been issued may be provided in the<br>CancellationDetails component.<br>RsltnOfInvstgtn<br>ResolutionOfInvestigationV09|
|1.0|1..1|Resolution Of Investigation V09<br>+Assignment|**ISO Name**<br>**ISO Definition**|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.|
||||**XML Tag**<br>**Type**|Assgnmt<br>CaseAssignment5|
|1.1|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_Instructing Party._<br>**_e(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>Assgnr|
||||**Type**|Party40Choice|
|1.3|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|_Instructed Party._<br>**_e(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.|
||||**XML Tag**<br>**Type**|Assgne<br>Party40Choice|
|1.4|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm<br>ISODateTime|
|2.0|0..1|Resolution Of Investigation V09<br>+Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies a resolved case.<br>RslvdCase<br>Case5|

<!-- page 72 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Negative Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|
|3.0|1..1|Resolution Of Investigation V09<br>+Status|**_SEPA Usage Rule(s)_** _Only ‘Confirmation’ is allowed._<br>**ISO Name**<br>Status<br>**ISO Definition**<br>Indicates the status of the investigation.<br>**XML Tag**<br>Sts<br>**Type**<br>InvestigationStatus5Choice|
||1..1||**XML Tag**<br>xs:choice|
|3.1|1..1|Resolution Of Investigation V09<br>+Status<br>++Confirmation|**_SEPA Usage Rule(s)_** _Only "RJCR" is allowed._<br>**ISO Name**<br>Confirmation<br>**ISO Definition**<br>Specifies the status of the investigation, in a<br>coded form.<br>**XML Tag**<br>Conf<br>**Type**<br>ExternalInvestigationExecutionConfirmation1Co<br>de<br>**ISO Length**<br>1<br>**..** 4<br>**_SEPA Length_**<br>_1_<br>_.._ _4_<br>**_SEPA Code Restrictions_**<br><br>|
||||**_RJCR_**<br>_RejectedCancellationRequest_<br>_Used when a requested cancellation has been_<br>_rejected._|
|3.2|1..n|Resolution Of Investigation V09<br>+Status<br>++Rejected Modification|**ISO Name**<br>Rejected Modification<br>**ISO Definition**<br>Reason for the rejection of a modification<br>request, in a coded form.<br>**XML Tag**<br>RjctdMod<br>**Te**<br>ModificationStatusReason1Choice|
|3.3<br>3.4|1..1<br>1..1|Resolution Of Investigation V09<br>+Status<br>++Duplicate Of<br>Resolution Of Investigation V09<br>+Status<br>++Assignment Cancellation Confirmation|**yp**<br><br>**ISO Name**<br>Duplicate Of<br>**ISO Definition**<br>Indicates a duplicated case.<br>Usage: When present, the case identified in the<br>message must be closed. The case identified as<br>duplicated (in this component) will be pursued.<br>**XML Tag**<br>DplctOf<br>**Type**<br>Case5<br>**ISO Name**<br>Assignment Cancellation Confirmation<br>**ISO Definition**<br>Indicates whether the cancellation of the<br>assignment is confirmed or rejected.<br>Usage: If yes, the cancellation of the assignment<br>is confirmed.<br>If no, the cancellation of the assignment is<br>rejected and the investigation process will|
|4.0|1..n|Resolution Of Investigation V09<br>+Cancellation Details|<br>continue.<br>**XML Tag**<br>AssgnmtCxlConf<br>**Type**<br>YesNoIndicator<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Cancellation Details<br>**ISO Definition**<br>Specifies the details of the underlying<br>transactions being cancelled.<br>**XML Tag**<br>CxlDtls<br>**Type**<br>UnderlyingTransaction22|
|4.1|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Original Group Information And Status|**ISO Name**<br>Original Group Information And Status<br>**ISO Definition**<br>Provides information on the original cancellation<br>message, to which the resolution refers.<br>**XML Tag**<br>OrgnlGrpInfAndSts<br>**Type**<br>OriginalGroupHeader14|
|4.2|0..n|Resolution Of Investigation V09<br>+Cancellation Details<br>++Original Payment Information And Status|**ISO Name**<br>Original Payment Information And Status<br>**ISO Definition**<br>Provides information on the original (group of)<br>transactions, to which the cancellation status<br>refers.<br>**XML Tag**<br>OrgnlPmtInfAndSts<br>**Type**<br>OriginalPaymentInstruction30|

<!-- page 73 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.3|1..n|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Transaction Information And Status<br>Provides details on the original transactions to<br>which the cancellation request message refers.<br>TxInfAndSts<br>PaymentTransaction102|
|4.4|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Mandatory._<br>Cancellation Status Identification<br>Unique and unambiguous identifier of a<br>cancellation request status, as assigned by the<br>assigner.<br>Usage: The cancellation status identification can<br>be used for reconciliation or to link tasks relating<br>to the cancellation request.<br>CxlStsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.5|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies the resolved case.<br>RslvdCase<br>Case5|
|4.6|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_e(s)_** _Mandatory._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>|
||||**Type**|OriginalGroupInformation29|
|4.7|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Lth_**|_1_<br>_35_|
|4.8|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++Original Message Name Identification|**_eng_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|4.9|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++OriginalCreation DateTime|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|4.10|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 74 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.11|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T014 The Originator’s reference of the SCT_<br>_Inst Instruction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.12|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-T054 The Originator PSP’s reference of the_<br>_SCT Inst Transaction message._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.13|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.14|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|4.15|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Transaction Cancellation Status|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restr_**|**_(s)_** _Mandatory._<br>_Only "RJCR" is allowed._<br>Transaction Cancellation Status<br>Specifies the status of the transaction cancellation<br>request.<br>TxCxlSts<br>CancellationIndividualStatus1Code<br>**_ictions_**|
||||**_RJCR_**|_RejectedCancellationRequest_<br>_Cancellation request is rejected_|
|4.16|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Cancellation Status Reason Information<br>Provides detailed information on the cancellation<br>status reason.<br>CxlStsRsnInf<br>CancellationStatusReason4|

<!-- page 75 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.17|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 The Name of the Beneficiary or AT-_<br>_C002 The BIC code of the Beneficiary PSP._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' for an Agent or ‘Name’ for a_<br>_non-financial institution._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the cancellation status.<br>Orgtr<br>PartyIdentification135|
|4.18|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**|_AT-R057 The Reason Code for non-acceptance_<br>_of the Recall._<br>**_(s)_** _Mandatory._<br>Reason|
|||++++Reason|**ISO Definition**<br>**XML Tag**<br>|Specifies the reason for the status report.<br>Rsn<br>|
||||**Type**|CancellationStatusReason3Choice|
||1..1||**XML Tag**|xs:choice|
|4.19|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Reason<br>+++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only "AC04", "AM04", "ARDT", "CUST",_<br>_"LEGL", "NOAS" and "NOOR" are allowed._<br>Code<br>Reason for the cancellation status, in a coded<br>form.<br>Cd<br>ExternalPaymentCancellationRejection1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**<br>|**_ictions_**<br>|
||||**_AC04_**|_ClosedAccountNumber_|
|||||_Account number specified has been closed on the_<br>_receiver’s books._|
||||**_AM04_**|_InsufficientFunds_<br>_Amount of funds available to cover specified_<br>_message amount is insufficient._|
||||**_ARDT_**|_AlreadyReturned_<br>_Cancellation not accepted as the transaction has_<br>_already been returned._|
||||**_CUST_**|_CustomerDecision_<br>_Reported when the cancellation cannot be_<br>_accepted because of a customer decision_<br>_(Creditor)._|
||||**_LEGL_**|_LegalDecision_<br>_Reported when the cancellation cannot be_<br>_accepted because of regulatory rules._|
||||**_NOAS_**|_NoAnswerFromCustomer_<br>_No response from beneficiary (to the cancellation_<br>_request)._|
||||**_NOOR_**|_NoOriginalTransactionReceived_<br>_Original transaction (subject to cancellation)_<br>_never received._|
|4.20|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Reason<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 76 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Ne**|**gative Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.21|1..<br>13|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Additional Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R053 The specific reference of the Originator_<br>_PSP initiating the Recall._<br>_AT-R057 Reason code for non-acceptance of the_<br>_Recall._<br>**_s)_** _Mandatory._<br>_First occurrence is mandatory and must start_<br>_with "ATR053/" followed by the information as_<br>_per attribute description._<br>_When reason code is "LEGL" under 4.19, two_<br>_further occurrences are allowed to precise the_<br>_reason and must start with "ATR057/"._<br>_When reason code was "FRAD" in the camt.056,_<br>_then up to ten further optional occurrences are_<br>_allowed, all starting with "FRAD/" followed by_<br>_all information available to file a legal claim to_<br>_recover the funds in case of reason code_<br>_'Fraudulent originated SCT Inst'_<br>Additional Information<br>Further details on the cancellation status reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|4.22|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Resolution Related Information<br>Reference of a return or a reversal transaction that<br>is initiated to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf|
||||**Type**|ResolutionData1|
|4.23|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|4.24|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|4.25|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr|
||||<br>**Type**|Party40Choice|
|4.26|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne<br>Party40Choice|

<!-- page 77 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.27|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of the initially sent_<br>_DS-02 which is to be cancelled._<br>**_(s)_** _Mandatory._<br>_The yellow message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|4.28|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the SCT Inst in euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|4.29|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AtT4Chi|
|4.30|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ype**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|mounypeoce<br>_AT-T051 The Settlement Date of the SCT Inst_<br>_Transaction._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|4.31|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|4.32|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML T**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>RdED|
|4.33|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**ag**<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|eqxctnt<br>DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|4.34|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|

<!-- page 78 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.35|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T001 The identification code of the SCT Inst_<br>_Scheme._<br>_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation27|
|4.36|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++PaymentMethod|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|4.37|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|4.38|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance information._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|4.39|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The Identification Code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||**Type**|Party40Choice|
|4.40|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 The name of the Originator._<br>_AT-P005 The address of the Originator._<br>_AT-P004 The Originator identification Code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|4.41|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|4.42|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 79 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.43|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|4.44|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.45|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|4.46|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Type**|Party40Choice|
|4.47|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||**Type**|CashAccount38|
|4.48|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr|
||||**Type**|Party40Choice|
|4.49|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SCT Inst Instruction._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|

<!-- page 80 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Negative Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.0|0..1|Resolution Of Investigation V09<br>+Modification Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Modification Details<br>Specifies the details of the underlying transaction<br>being modified.<br>ModDtls<br>PaymentTransaction107|
|6.0|0..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Claim Non Receipt Details<br>Specifies the details of the underlying transaction<br>for which a claim non receipt has been initiated.<br>ClmNonRctDtls<br>ClaimNonReceipt2Choice|
|7.0|0..1|Resolution Of Investigation V09<br>+Statement Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Statement Details<br>Details on the underlying statement entry.<br>StmtDtls<br>StatementResolutionEntry4|
|8.0|0..1|Resolution Of Investigation V09<br>+Correction Transaction|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Correction Transaction<br>References a transaction initiated to fix the case<br>under investigation.<br>CrrctnTx<br>CorrectiveTransaction4Choice|
|9.0|0..1|Resolution Of Investigation V09<br>+Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Related Information<br>Reference to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|
|10.0|0..n|Resolution Of Investigation V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 81 -->

**2.6 Inter-PSP Positive Response to a Recall of an SCT Inst Dataset (DS-06)**

#### **2.6.1 Use of the Payment Return (pacs.004.001.09)**

The positive response to a:

- Recall of an SCT Inst message (camt.056.001.08);

- Request for Status Update on a Recall of an SCT Inst (pacs.028.001.03, refer to section  ‘Request for Status Update on a Recall of an SCT Inst below);

is to be made using an inter-PSP return credit transfer message (pacs.004.001.09), where the following apply:

- Index 1.9 ‘Interbank Settlement Date’ to be populated with AT-R056 ‘The Settlement Date for the positive response to a Recall’.

- Index 3.13 ‘Returned Interbank Settlement Amount’ to be populated with AT-R054 ‘The returned amount of the positive response to the Recall in euro’.

- Index 3.17 ‘Returned Instructed Amount’ may be used.

- Index 3.22 ‘Amount’ (under ‘Charges Information’) to be populated with AT-R055 ‘The fee for the positive response to the Recall in euro’, if any.

- Index 3.24 ‘Financial Institution Identification’ (under ‘Agent’ under ‘Charges Information’) to be populated with AT-C002 ‘The BIC code of the Beneficiary PSP’.

- Index 3.31 ‘Originator’ to be populated with AT-R002 ‘The Identification of the type of party initiating the “R” message’.

- Index 3.33 ‘Reason/Code’ (under ‘Return Reason Information’) to be populated only with “FOCR” (Following Cancellation Request).

- Index 3.35 ‘Additional Information’ (under Return Reason Information) to be used with a mandatory occurrence starting with “ATR053/” followed by the information as per attribute description ‘The specific reference of the Originator PSP initiating the Recall’.

The message caters for a single or group positive response.

**Note:** Attribute AT-R001 is implied by the ‘Message Name’, ‘pacs.004.001.09’, the ‘Original Message Name Identification’ must begin with ‘pacs.008’ (the addition of a variant number and version number is optional), ‘Reason’ under ‘Return Reason Information’ set to “FOCR” and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’.

**Note:** Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 82 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP P**|**ositive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Payment Return V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Return V09<br>Scope<br>The PaymentReturn message is sent by an agent<br>to the previous agent in the payment chain to<br>undo a payment previously settled.<br>PmtRtr<br>PaymentReturnV09|
|1.0|1..1|Payment Return V09<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader90|
|1.1|1..1|Payment Return V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Message Identification<br>Point to point reference, as assigned by the<br>instructing party and sent to the next party in the<br>chain, to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Payment Return V09<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|Payment Return V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn<br>|
||||**Type**|Authorisation1Choice|
|1.4|0..1|Payment Return V09<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg|
||||**Type**|BatchBookingIndicator|
|1.5|1..1|Payment Return V09<br>+Group Header<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 83 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|
|1.6|0..1|Payment Return V09<br>+Group Header<br>++Control Sum|**ISO Name**<br>Control Sum<br>**ISO Definition**<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>**XML Tag**<br>CtrlSum<br>**Type**<br>DecimalNumber<br>**_SEPA FractDigits_**<br>_17_<br><br>|
||||**TotalDigits**<br>18|
|1.7|0..1|Payment Return V09<br>+Group Header<br>++Group Return|**ISO Name**<br>Group Return<br>**ISO Definition**<br>Indicates whether the return applies to the whole<br>group of transactions or to individual transactions<br>within the original group(s).<br>**XML Tag**<br>GrpRtr|
||||**Type**<br>TrueFalseIndicator|
|1.8|1..1|Payment Return V09<br>+Group Header<br>++Total Returned Interbank Settlement<br>Amount|**_SEPA Usage Rule(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>**_SEPA Format_**<br>_The fractional part has a maximum of two digits._<br>**_Rl_**|
||||**_ue(s)_**<br>**ISO Name**<br>Total Returned Interbank Settlement Amount<br>**ISO Definition**<br>Total amount of money moved between the<br>instructing agent and the instructed agent in the<br>return message.<br>**XML Tag**<br>TtlRtrdIntrBkSttlmAmt<br>**Type**<br>ActiveCurrencyAndAmount<br>**_SEPA FractDigits_**<br>_2_<br>**TotalDigits**<br>18<br>**_SEPA Inclusive_**<br>_0.01_<br>**..** _999999999999999.99_|
|1.9|1..1|Payment Return V09<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>_AT-R056 The Settlement Date for the positive_<br>_response to a Recall._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Interbank Settlement Date<br>**ISO Definition**<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>**XML Tag**<br>IntrBkSttlmDt|
||||**Type**<br>ISODate|
|1.10|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information|**ISO Name**<br>Settlement Information<br>**ISO Definition**<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>**XML Tag**<br>SttlmInf|
||||<br>**Type**<br>SettlementInstruction7|
|1.11|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Method|**_SEPA Usage Rule(s)_** _Only "CLRG", "INGA" and "INDA" are allowed._<br>**ISO Name**<br>Settlement Method<br>**ISO Definition**<br>Method used to settle the (batch of) payment<br>instructions.<br>**XML Tag**<br>SttlmMtd<br><br>|
||||**Type**<br>SettlementMethod1Code<br>|
||||**_SEPA Code Restrictions_**|
||||**_CLRG_**<br>_ClearingSystem_|
||||_Settlement is done through a payment clearing_<br>_system._|
||||**_INDA_**<br>_InstructedAgent_<br>_Settlement is done by the agent instructed to_<br>_execute a payment instruction._|
||||**_INGA_**<br>_InstructingAgent_<br>_Settlement is done by the agent instructing and_<br>_forwarding the payment to the next party in the_<br>_payment chain._|

<!-- page 84 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP P**|**ositive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.12|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct<br>CashAccount38|
|1.13|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys<br>ClearingSystemIdentification3Choice|
||11||**XML Tag**|xs:choice|
|1.14|..<br>1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Code|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Infrastructure through which the payment<br>instruction is processed, as published in an<br>external clearing system identification code list.<br>Cd<br>ExternalCashClearingSystem1Code<br>1<br>**..** 3<br>_1_<br>_.._ _3_|
|1.15|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Clearing system identification in a proprietary<br>form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|1.16|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Instructing Reimbursement Agent<br>Agent through which the instructing agent will<br>reimburse the instructed agent.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstgRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.17|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructing reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstgRmbrsmntAgtAcct<br>CashAccount38|
|1.18|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Instructed Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If InstructedReimbursementAgent<br>contains a branch of the InstructedAgent, then the<br>party in InstructedAgent will claim<br>reimbursement from that branch/will be paid by<br>that branch.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstdRmbrsmntAgt<br>BhAdFiilItittiIdtifiti6|
|1.19|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent<br>Account|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|rancnnancansuonencaon<br>Instructed Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructed reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstdRmbrsmntAgtAcct<br>CashAccount38|

<!-- page 85 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.20|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Third Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If ThirdReimbursementAgent contains a<br>branch of the InstructedAgent, then the party in<br>InstructedAgent will claim reimbursement from<br>that branch/will be paid by that branch.<br>ThrdRmbrsmntAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|1.21|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct<br>CashAccount38|
|1.22|0..1|Payment Return V09<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.23|0..1|Payment Return V09<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|0..1|Payment Return V09<br>+Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Sub-elements of ‘Original Group Information’_<br>_must be present in either 'Original Group_<br>_Information’ or in ‘Transaction Information’._<br>Original Group Information<br>Information concerning the original group of<br>transactions, to which the message refers.<br>OrgnlGrpInf<br>OriginalGroupHeader18|
|2.1|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lth_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.2|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Name Identification|**_eng_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|Payment Return V09<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

SEPA Instant Credit Transfer Inter-PSP IGs 2025 Version 1.0 Approved

<!-- page 86 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP P**|**ositive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.4|0..n|Payment Return V09<br>+Original Group Information<br>++Return Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Return Reason Information<br>Provides detailed information on the return<br>reason.<br>RtrRsnInf<br>|
||||**Type**|PaymentReturnReason6|
|3.0|1..n|Payment Return V09<br>+Transaction Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transactions,<br>to which the return message refers.<br>TxInf|
||||**Type**|PaymentTransaction112|
|3.1|1..1|Payment Return V09<br>+Transaction Information<br>++Return Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory._<br>_This ID must be forwarded to the Originator PSP_<br>_and optionally to the Originator (and therefore it_<br>_is not a point-to-point reference)._<br>Return Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the returned transaction.<br>Usage: The instructing party is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>RtrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.2|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Sub-elements of ‘Original Group Information’_<br>_must be present in either 'Original Group_<br>_Information’ or in ‘Transaction Information’._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|3.3|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.4|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.5|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 87 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP P**|**ositive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.6|0..1|Payment Return V09<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.7|1..1|Payment Return V09<br>+Transaction Information<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SCT_<br>_Inst Instruction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.8|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T054 The Originator PSP’s reference of the_<br>_SCT Inst Transaction message._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Originator’s PSP and is unique over time._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.9|0..1|Payment Return V09<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.10|0..1|Payment Return V09<br>+Transaction Information<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 88 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP P**|**ositive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.11|1..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the SCT Inst in euro._<br>**_(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.12|0..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the OriginalInterbankSettlementDate is<br>the interbank settlement date of the original<br>instruction return message, and not of the return<br>message.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|3.13|1..1|Payment Return V09<br>+Transaction Information<br>++Returned Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**|_AT-R054 The returned amount of the positive_<br>_response to the Recall in euro._<br>**_(s)_** _The amount must be equal to the ‘Original_<br>_Inter-PSP Settlement Amount’ less - if present -_<br>_the ‘Amount’ under ‘Charges Information’._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._|
||||**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Returned Interbank Settlement Amount<br>Amount of money to be moved between the<br>instructing agent and the instructed agent in the<br>returned instruction.<br>RtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.14|0..1|Payment Return V09<br>+Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the InterbankSettlementDate is the<br>interbank settlement date of the return message,<br>and not of the original instruction.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 89 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Po**|**sitive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.15|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.<br>Usage: the SettlementPriority is the settlement<br>priority of the return message, and not of the<br>original instruction.<br>SttlmPrty<br>|
||||**Type**|Priority3Code|
|3.16|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn<br>SettlementDateTimeIndication1|
|3.17|0..1|Payment Return V09<br>+Transaction Information<br>++Returned Instructed Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Returned Instructed Amount<br>Amount of money to be moved between the<br>debtor and the creditor, before deduction of<br>charges, in the returned transaction.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>RtrdInstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.18|0..1|Payment Return V09<br>+Transaction Information<br>++Exchange Rate|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_<br>11|
|3.19|0..1|Payment Return V09<br>+Transaction Information<br>++Compensation Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Compensation Amount<br>Amount of money asked or paid as compensation<br>for the processing of the instruction.<br>CompstnAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>|
|3.20|0..1|Payment Return V09<br>+Transaction Information<br>++Charge Bearer|<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restric_**|**..**<br>**_s)_** _Only "SLEV" is allowed._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>Usage: The ChargeBearer applies to the return<br>message, not to the original instruction.<br>ChrgBr<br>ChargeBearerType1Code<br>**_tions_**|
||||**_SLEV_**|_FollowingServiceLevel_<br>_Charges are to be applied following the rules_|

<!-- page 90 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP P**|**ositive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
||||**_SEPA Code Restr_**|**_ictions_**|
|||||_agreed in the service level and/or scheme._|
|3.21|0..1|Payment Return V09<br>+Transaction Information<br>++Charges Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only one occurrence is allowed._<br>Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the processing of<br>the return transaction.<br>ChrgsInf<br>Charges7|
|3.22|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-R055 The fee for the positive response to the_<br>_Recall in euro._<br>**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Amount<br>Transaction charges to be paid by the charge<br>bearer.<br>Amt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.23|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Agent<br>Agent that takes the transaction charges or to<br>which the transaction charges are due.<br>Agt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.24|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Financial Institution Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_(s)_** _Only 'BICFI' is allowed._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId|
||||**Type**|FinancialInstitutionIdentification18|
|3.25|0..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId|
||||**Type**|BranchData3|
|3.26|0..1|Payment Return V09<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by the clearing<br>system, to unambiguously identify the return<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 91 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|
|3.27|0..1|Payment Return V09<br>+Transaction Information<br>++Instructing Agent|**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Instructing Agent<br>**ISO Definition**<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>**XML Tag**<br>InstgAgt<br>**Type**<br>BranchAndFinancialInstitutionIdentification6|
|3.28|0..1|Payment Return V09<br>+Transaction Information<br>++Instructed Agent|**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Instructed Agent<br>**ISO Definition**<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>**XML Tag**<br>InstdAgt<br>**Type**<br>BranchAndFinancialInstitutionIdentification6|
|3.29|0..1|Payment Return V09<br>+Transaction Information<br>++Return Chain|**ISO Name**<br>Return Chain<br>**ISO Definition**<br>Provides all parties (agents and non-agents)<br>involved in a return transaction.<br>**XML Tag**<br>RtrChain<br>**Type**<br>TransactionParties7|
|3.30|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information|**_SEPA Usage Rule(s)_** _Mandatory._<br>_Only one occurrence of ‘Return Reason_<br>_Information’ is allowed._<br>**ISO Name**<br>Return Reason Information<br>**ISO Definition**<br>Provides detailed information on the return<br>reason.|
||||**XML Tag**<br>RtrRsnInf|
||||**Type**<br>PaymentReturnReason6|
|3.31|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>_AT-R002 Identification of the type of party_<br>_initiating the "R"-message._<br>**_SEPA Usage Rule(s)_** _Mandatory_<br>_Limited to 'AnyBIC' for an Agent or ‘Name’ for a_<br>_non-financial institution._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Originator<br>**ISO Definition**<br>Party that issues the return.<br>**XML Tag**<br>Orgtr<br><br>|
||||**Type**<br>PartyIdentification135|
|3.32|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason|**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Reason<br>**ISO Definition**<br>Specifies the reason for the return.<br>**XML Tag**<br>Rsn<br>**Type**<br>ReturnReason5Choice|
||1..1||**XML Tag**<br>xs:choice|
|3.33|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Code|**_SEPA Usage Rule(s)_** _Only "FOCR" is allowed._<br>**ISO Name**<br>Code<br>**ISO Definition**<br>Reason for the return, as published in an external<br>reason code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalReturnReason1Code<br>**ISO Length**<br>1<br>**..** 4<br>**_SEPA Length_**<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restrictions_**|
||||**_FOCR_**<br>_FollowingCancellationRequest_<br>_Returnfollowing a cancellation request_|

<!-- page 92 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Po**|**sitive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.34|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|Proprietary<br>Reason for the return, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.35|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Additional Information|**_g_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>_AT-R053 The specific reference of the Originator_<br>_PSP initiating the Recall._<br>**_s)_** _Mandatory._<br>_Only one occurence starting with “ATR053/”_<br>_followed by the information as per attribute_<br>_description is allowed._<br>Additional Information<br>Further details on the return reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|3.36|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of the received_<br>_DS-02 which is being returned._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.37|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.38|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.39|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the SCT Inst_<br>_Transaction._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.40|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|

<!-- page 93 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP P**|**ositive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.41|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.42|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.43|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.44|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T001 The identification code of the SCT Inst_<br>_Scheme._<br>_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||**Type**|PaymentTypeInformation27|
|3.45|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.46|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.47|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance information._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.48|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|

<!-- page 94 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.49|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 The name of the Originator._<br>_AT-P005 The address of the Originator._<br>_AT-P004 The Originator identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.50|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|3.51|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.52|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.53|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.54|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|3.55|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Type**|Party40Choice|
|3.56|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 95 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP P**|**ositive Response to a Recall of a SCT Inst**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.57|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|3.58|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SCT Inst Instruction._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.59|0..n|Payment Return V09<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|Payment Return V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 96 -->

- **2.7 Request for Status Update on a Recall of an SCT Inst**

#### **2.7.1 Use of the FI to FI Payment Status Request (pacs.028.001.03)**

This message is sent to the Beneficiary PSP in case the Originator PSP did not receive a response to a Recall of an SCT Inst, where the following applies:

- Index 3.3 ‘Original Instruction Identification’ must be populated with the ‘Cancellation Identification’ (AT-R053) of the related camt.056 transaction information.

In an SCT Inst context, the message can be used for a single or group status request.

**Note:** The use case of the message is implied by the ‘Message Name’, ‘pacs.028.001.03’, the ‘Original Message Name Identification’ must begin with ‘camt.056’ (the addition of a variant number and version number is optional), the population of index 3.3 ‘Original Instruction Identification’ and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’.

**Note:** Message elements under ‘Original Transaction Reference’ are based on DS-02 attributes _._

<!-- page 97 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for Status Update on a Recall**<br>**SEPA Core Requirements**|
|---|---|---|---|
|||Document|**XML Tag**<br>Document<br>**Type**<br>Document|
||1..1|FITo FIPayment Status Request V03|**ISO Name**<br>FITo FIPayment Status Request V03<br>**ISO Definition**<br>Scope<br>The<br>FinancialInstitutionToFinancialInstitutionPayme<br>ntStatusRequest message is sent by the debtor<br>agent to the creditor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system.  It is used to request a<br>FIToFIPaymentStatusReport message containing<br>information on the status of a previously sent<br>instruction.<br>**XML Tag**<br>FIToFIPmtStsReq<br><br>|
||||**Type**<br>FIToFIPaymentStatusRequestV03|
|1.0|1..1|FITo FIPayment Status Request V03<br>+Group Header|**ISO Name**<br>Group Header<br>**ISO Definition**<br>Set of characteristics shared by all individual<br>transactions included in the status request<br>message.<br>**XML Tag**<br>GrpHdr|
||||**Type**<br>GroupHeader91|
|1.1|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Message Identification|**ISO Name**<br>Message Identification<br>**ISO Definition**<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>**XML Tag**<br>MsgId<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>Creation Date Time<br>**ISO Definition**<br>Date and time at which the message was created.<br>**XML Tag**<br>CreDtTm<br>**Type**<br>ISODateTime|
|1.3|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Instructing Agent<br>**ISO Definition**<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>**XML Tag**<br>InstgAgt<br>**Type**<br>BranchAndFinancialInstitutionIdentification6|
|1.4|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Instructed Agent<br>**ISO Definition**<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>**XML Tag**<br>InstdAgt<br>**Type**<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 98 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Reque**<br>|**st for Status Update on a Recall**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.0|1..1|FITo FIPayment Status Request V03<br>+Original Group Information|**_SEPA Usage Rule(s_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_)_** _Mandatory._<br>_Only one occurence is allowed._<br>Original Group Information<br>Original group information concerning the group<br>of transactions, to which the status request<br>message refers to.<br>OrgnlGrpInf<br>OriginalGroupInformation27|
|2.1|1..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Message Name Identification|**_SEPA Usage Rule(s_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_)_** _Must begin with ‘camt.056’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|2.4|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original message.<br>OrgnlNbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|2.5|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Original Control Sum<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>_17_<br>18|
|3.0|1..n|FITo FIPayment Status Request V03<br>+Transaction Information|**_SEPA Usage Rule(s_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transaction,<br>to which the status request message refers.<br>TxInf<br>PaymentTransaction113|

<!-- page 99 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for Status Update on a Recall**<br>**SEPA Core Requirements**|
|---|---|---|---|
|3.1|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Status Request Identification|**_SEPA Usage Rule(s)_** _Mandatory._<br>_This ID must be forwarded to the Beneficiary_<br>_PSP (and therefore it is not a point-to-point_<br>_reference)._<br>**ISO Name**<br>Status Request Identification<br>**ISO Definition**<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the status request.<br>Usage: The instructing party is the party sending<br>the request message and not the party that sent<br>the original instruction that is being reported on.<br>**XML Tag**<br>StsReqId<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br> <br><br>|
||||**_SEPA Length_**<br>_1_<br>_.._ _35_|
|3.2|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Group Information|**ISO Name**<br>Original Group Information<br>**ISO Definition**<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>**XML Tag**<br>OrgnlGrpInf|
||||**Type**<br>OriginalGroupInformation29|
|3.3|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Rule(s)_** _Mandatory._<br>_Must be populated with a cancellation ID (AT-_<br>_R053) of the relevant camt.056 Transaction_<br>_Information._<br>**ISO Name**<br>Original Instruction Identification<br>**ISO Definition**<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>**XML Tag**<br>OrgnlInstrId<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35|
||||**_SEPA Length_**<br>_1_<br>_..35_|
|3.4|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original End To End Identification|<br><br> <br>**_SEPA Rulebook_**<br>_AT-T014 Originator’s reference of the SCT Inst_<br>_Instruction._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Original End To End Identification<br>**ISO Definition**<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>**XML Tag**<br>OrgnlEndToEndId<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
|3.5|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>_AT-T054 The Originator PSP’s reference number_<br>_of the SCT Inst Transaction message._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Original Transaction Identification<br>**ISO Definition**<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>**XML Tag**<br>OrgnlTxId<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|

<!-- page 100 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a Recall**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.6|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.7|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Acceptance Date Time|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T056 Timestamp of the SCT Inst Transaction._<br>**_(s)_** _This information is to be retrieved from the_<br>_original transaction._<br>Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>|
||||**Type**|ISODateTime|
|3.8|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|3.9|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructing Agent|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.10|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructed Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.11|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.12|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the SCT Inst in euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 101 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a Recall**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.13|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||**Type**|AmountType4Choice|
|3.14|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the SCT Inst_<br>_Transaction._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.15|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt|
|3.16|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.17|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.18|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.19|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>_AT-T001 The identification code of the SCT Inst_<br>_Scheme._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.20|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.21|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|

<!-- page 102 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a Recall**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.22|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance Information sent by the_<br>_Originator to the Beneficiary in the SCT Inst_<br>_Instruction._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.23|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>|
||||**Type**|Party40Choice|
|3.24|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-P001 The name of the Originator_<br>_AT-P005 The address of the Originator_<br>_AT-P004 The Originator identification code_<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>|
||||**Type**|Party40Choice|
|3.25|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator_<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|3.26|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|_AT-D002 The BIC code of the Originator PSP._<br>**_e(s)_** _Mandatory._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.|
||||**XML Tag**<br>|DbtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.27|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|3.28|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.|
||||**XML Tag**<br>**Type**|CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 103 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a Recall**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.29|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|3.30|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|3.31|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|3.32|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|3.33|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SCT Inst Instruction._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.34|0..n|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData|
||||**Type**|SupplementaryData1|
|4.0|0..n|FITo FIPayment Status Request V03<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 104 -->

- **2.8 Dataset for the SCT Inst Transaction Status Investigation Message Sent by the Originator PSP (DS-07)**

#### **2.8.1 Use of FI To FI Payment Status Request (pacs.028.001.03)**

This message is sent to the Beneficiary PSP in case the Originator PSP has not received a confirmation (positive or negative) two seconds after the time-out deadline.

The message caters for a single status request only.

**Note** : The use case of the message is implied by the ‘Message Name’ set to ‘pacs.028.001.03’, the ‘Original Message Name Identification’ must begin with ‘pacs.008’ (the addition of a variant number and version number is optional) and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’.

**Note:** Message elements under ‘Original Transaction Reference’ are based on DS-02 attributes _._

<!-- page 105 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**SCT Inst**|**Transaction Status Investigation Message**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FIPayment Status Request V03|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|FITo FIPayment Status Request V03<br>Scope<br>The<br>FinancialInstitutionToFinancialInstitutionPayme<br>ntStatusRequest message is sent by the debtor<br>agent to the creditor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system.  It is used to request a<br>FIToFIPaymentStatusReport message containing<br>information on the status of a previously sent<br>instruction.<br>FIToFIPmtStsReq<br>|
||||**Type**|FIToFIPaymentStatusRequestV03|
|1.0|1..1|FITo FIPayment Status Request V03<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the status request<br>message.<br>GrpHdr|
||||**Type**|GroupHeader91|
|1.1|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.4|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 106 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**SCT Inst Tr**|**ansaction Status Investigation Message**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.0|1..1|FITo FIPayment Status Request V03<br>+Original Group Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _Mandatory._<br>_Only one occurence is allowed._<br>Original Group Information<br>Original group information concerning the group<br>of transactions, to which the status request<br>message refers to.<br>OrgnlGrpInf<br>OriginalGroupInformation27|
|2.1|1..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.2|1..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Message Name Identification|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|2.4|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original message.<br>OrgnlNbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|2.5|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Original Control Sum<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>_17_<br>18|
|3.0|1..1|FITo FIPayment Status Request V03<br>+Transaction Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _Mandatory._<br>_Only one occurence is allowed._<br>Transaction Information<br>Information concerning the original transaction,<br>to which the status request message refers.<br>TxInf<br>PaymentTransaction113|

<!-- page 107 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**SCT Inst**|**Transaction Status Investigation Message**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.1|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Status Request Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Mandatory._<br>_This ID must be forwarded to the Beneficiary_<br>_PSP (and therefore it is not a point-to-point_<br>_reference)._<br>Status Request Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the status request.<br>Usage: The instructing party is the party sending<br>the request message and not the party that sent<br>the original instruction that is being reported on.<br>StsReqId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.2|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Original Group Information<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlGrpInf<br>|
||||**Type**|OriginalGroupInformation29|
|3.3|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.4|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 Originator’s reference of the SCT Inst_<br>_Instruction._<br>**_le(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.5|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T054 The Originator PSP’s reference number_<br>_of the SCT Inst Transaction message._<br>**_le(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.6|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original UETR|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_.._ <br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|

<!-- page 108 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**SCT Inst Tr**|**ansaction Status Investigation Message**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.7|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Acceptance Date Time|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T056 Timestamp of the SCT Inst Transaction._<br>**_s)_** _Mandatory._<br>Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm|
||||**Type**|ISODateTime|
|3.8|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.9|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructing Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.10|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructed Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>BhAdFiilIiiIdifii6|
|3.11|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference|**ype**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|rancnnancansttutonentcaton<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef|
||||**Type**|OriginalTransactionReference28|
|3.12|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.13|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||<br>**Type**|AmountType4Choice|
|3.14|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 109 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**SCT Inst T**|**ransaction Status Investigation Message**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.15|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>|
|3.16|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.17|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.18|0..1|<br>FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.19|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>_AT-T001 The identification code of the SCT Inst_<br>_Scheme._<br>**_e(s)_** _Mandatory._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation27|
|3.20|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.21|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.22|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf|
||||**Type**|RemittanceInformation16|
|3.23|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|3.24|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|

<!-- page 110 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**SCT Inst**|**Transaction Status Investigation Message**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.25|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|3.26|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D002 The BIC code of the Originator Bank._<br>**_e(s)_** _Mandatory._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|3.27|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct|
||||**Type**|CashAccount38|
|3.28|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.29|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|3.30|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>|
|||+++Creditor|**Type**|Party40Choice|
|3.31|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>|
||||**Type**|CashAccount38|
|3.32|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr|
||||**Type**|Party40Choice|
|3.33|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|

<!-- page 111 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**SCT Inst**|**Transaction Status Investigation Message**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.34|0..n|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|FITo FIPayment Status Request V03<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 112 -->

#### **2.9 Request for Recall by the Originator Dataset (DS-08)**

#### **2.9.1 Use of FI To FI Payment Cancellation Request (camt.056.001.08)**

The message is used to submit the request made by the Originator to cancel a pacs.008.001.08 for other reasons than those allowed in a Recall of an SCT Inst (refer to section ‘Recall of an SCT Inst Dataset’ above). As a consequence, the following apply:

- Index 4.3 ‘Cancellation Identification’ can only be populated with AT-R072 ‘The specific reference of the Originator PSP for the Request for Recall by the Originator’.

- Index 4.19 ‘Originator’ can only be populated with AT-P001 ‘The name of the Originator’.

- Index 4.20 ‘Reason’ is to be populated with AT-R071 ‘Reason code for the Request for Recall by the Originator’, where: `o` Index 4.21 ‘Code’ can only be populated with ISO codes  “AC03” (Wrong IBAN), “AM09” (Wrong Amount), and “CUST” (Requested By Customer).

- Index 4.23 ‘Additional Information’ is to be populated with AT-R073 ‘Additional Information to AT-R071 Reason code for the Request for Recall by the Originator’ which can be used in accordance with above reason codes.

The message caters for single or group cancellation requests.

**Note** : The use case of the message is implied by the ‘Message Name’, ‘camt.056.001.08’, the ‘Original Message Name Identification’ must begin with ‘pacs.008’ (the addition of a variant number and version number is optional), ‘Originator’ set to AT-P001 ‘The name of the Originator’, ‘Reason’ set to “AC03”, “AM09” or “CUST” (under ‘Code’), and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

**Note** : Only one Request for Recall by the Originator can be sent for a given SCT Inst Transaction. The Originator PSP is not allowed to send another Request for Recall by the Originator for the same initial SCT Inst Transaction

<!-- page 113 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request**|**for Recall by the Originator (RFRO)**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FIPayment Cancellation Request V08|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FIPayment Cancellation Request V08<br>Scope<br>The FIToFIPaymentCancellationRequest<br>message is sent by a case creator/case assigner to<br>a case assignee.<br>This message is used to request the cancellation<br>of an original payment instruction. The<br>FIToFIPaymentCancellationRequest message is<br>exchanged between the instructing agent and the<br>instructed agent to request the cancellation of a<br>interbank payment message previously sent (such<br>as FIToFICustomerCreditTransfer,<br>FIToFICustomerDirectDebit or<br>FinancialInstitutionCreditTransfer).<br>The FIToFIPaymentCancellationRequest<br>message supports both the request for<br>cancellation (the instructed agent - or assignee -<br>has not yet processed and forwarded the payment<br>instruction) as well as the request for refund<br>(payment has been fully processed already by the<br>instructed agent - or assignee).<br>FIToFIPmtCxlReq<br>FIToFIPaymentCancellationRequestV08|
|1.0|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.<br>Assgnmt<br>CaseAssignment5|
|1.1|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructing Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>Assgnr<br>Party40Choice|
|1.3|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructed Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>Assgne<br>Party40Choice|

<!-- page 114 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request f**|**or Recall by the Originator (RFRO)**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.4|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm<br>ISODateTime|
|2.0|0..1|FITo FIPayment Cancellation Request V08<br>+Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Case<br>Identifies the investigation case.<br>Case<br>Case5|
|3.0|0..1|FITo FIPayment Cancellation Request V08<br>+Control Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Control Data<br>Provides details on the number of transactions<br>and the control sum of the message.<br>CtrlData<br>ControlData1|
|3.1|1..1|FITo FIPayment Cancellation Request V08<br>+Control Data<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText|
||||**Pattern**|[0-9]{1,15}|
|3.2|0..1|FITo FIPayment Cancellation Request V08<br>+Control Data<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_|
||||**TotalDigits**|18|
|4.0|1..n|FITo FIPayment Cancellation Request V08<br>+Underlying|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Underlying<br>Identifies the payment instruction to be cancelled.<br>Undrlyg<br>UnderlyingTransaction23|
|4.1|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Original Group Information And<br>Cancellation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information And Cancellation<br>Provides information on the original message, to<br>which the cancellation refers.<br>OrgnlGrpInfAndCxl<br>OriginalGroupHeader15|
|4.2|1..n|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _Mandatory._<br>Transaction Information<br>Provides information on the original transactions<br>to which the cancellation request message refers.<br>TxInf<br>PaymentTransaction106|
|4.3|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R072 The specific reference of the Originator_<br>_PSP for the Request for Recall by the Originator._<br>**_s)_** _Mandatory._<br>_This ID must be forwarded in the handling of the_<br>_Recall message to the Beneficiary PSP and_<br>_optionally to the Beneficiary (and therefore it is_<br>_not a point-to-point reference)._<br>Cancellation Identification<br>Unique and unambiguous identifier of a<br>cancellation request, as assigned by the assigner.<br>Usage: The cancellation request identification can<br>be used for reconciliation or to link tasks relating<br>to the cancellation request.<br>CxlId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 115 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request**|**for Recall by the Originator (RFRO)**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.4|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Case<br>Set of elements to uniquely and unambiguously<br>identify an exception or an investigation<br>workflow.<br>Case<br>Case5|
|4.5|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|4.6|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.7|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lth_**|**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|4.8|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++OriginalCreation DateTime|**_eng_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|4.9|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|4.10|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>_AT-T014 The Originator’s reference of the SCT_<br>_Inst Transaction._<br>**_e(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 116 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request**|**for Recall by the Originator (RFRO)**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.11|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-T054 The Originator PSP’s reference of the_<br>_SCT Inst Transaction message._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|4.12|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original UETR|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|<br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|4.13|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.14|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|_AT-T002 The amount of the SCT Inst in euro._<br>**_(s)_** _Mandatory._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_|
||||<br>**TotalDigits**<br>**_SEPA Inclusive_**|<br>18<br>_0.01_<br>**..** _999999999.99_|
|4.15|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**|_AT-T051 The Settlement Date of the SCT Inst_<br>_Transaction._<br>**_(s)_** _Mandatory._|
|||+++Original Interbank Settlement Date|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|4.16|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 117 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request**|**for Recall by the Originator (RFRO)**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.17|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|4.18|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Cancellation Reason Information<br>Provides detailed information on the cancellation<br>reason.<br>CxlRsnInf|
||||**Type**|PaymentCancellationReason5|
|4.19|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>|_AT-P001 The name of the Originator._<br>**_e(s)_** _Mandatory._<br>_Only ‘Name’ is allowed._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the cancellation request.<br>|
||||**XML Tag**|Orgtr|
||||**Type**|PartyIdentification135|
|4.20|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**|_AT-R071 Reason code for the Request for Recall_<br>_by the Originator._<br>**_e(s)_** _Mandatory._|
|||+++Cancellation Reason Information<br>++++Reason|<br>**ISO Name**<br>**ISO Definition**|<br>Reason<br>Specifies the reason for the cancellation.|
||||**XML Tag**<br>|Rsn<br>|
||||**Type**|CancellationReason33Choice|
||1..1||**XML Tag**|xs:choice|
|4.21|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Reason|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Only codes "AC03", "AM09" and "CUST" are_<br>_allowed._<br>Code<br>Reason for the cancellation request, in a coded<br>form.|
|||+++++Code|**XML Tag**<br>**Type**|Cd<br>ExternalCancellationReason1Code|
||||**ISO Length**<br>**_SEPA Length_**|1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_AC03_**|_InvalidCreditorAccountNumber_|
|||||_Wrong account number in Credit Transfer._|
||||**_AM09_**|_WrongAmount_<br>_Amount is not the amount agreed or expected._|
||||**_CUST_**|_RequestedByCustomer_|
|||||_Cancellation requestedbythe Debtor._|
|4.22|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Reason|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Proprietary<br>Reason for the cancellation request, in a<br>proprietary form.<br>Prtry<br>Max35Text|
|||+++++Proprietary|**ISO Length**<br>**_SEPA Length_**|1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 118 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request f**|**or Recall by the Originator (RFRO)**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.23|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Additional Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R073 Additional information to AT-R071_<br>_Reason code for the Request for Recall by the_<br>_Originator_<br>**_s)_** _Only one occurrence is allowed._<br>Additional Information<br>Further details on the cancellation request reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|4.24|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of the original Inter-PSP Payment_<br>_dataset (DS-02) which the Request for Recall by_<br>_the Originator relates to._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|4.25|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_|
|4.26|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Amount|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**..**<br>Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|4.27|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|4.28|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODt|
|4.29|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Requested Execution Date|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ae<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|

<!-- page 119 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Reques**|**t for Recall by the Originator (RFRO)**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.30|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|4.31|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|4.32|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T001 The Identification code of the SCT Inst_<br>_Scheme._<br>_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation27|
|4.33|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd|
|||++++PaymentMethod|**Type**|PaymentMethod4Code|
|4.34|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|4.35|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T009 The Remittance information._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>|
||||**Type**|RemittanceInformation16|
|4.36|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_le(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>|
|4.37|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor|**Type**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Party40Choice<br>_AT-P001 The name of the Originator._<br>_AT-P005 The address of the Originator._<br>_AT-P004 The Originator's identification code._<br>**_le(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|

<!-- page 120 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Reques**|**t for Recall by the Originator (RFRO)**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.38|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|4.39|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.40|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|4.41|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Agent|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.42|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|4.43|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||<br>**Type**|Party40Choice|
|4.44|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||<br>**Type**|CashAccount38|
|4.45|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|

<!-- page 121 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request**|**for Recall by the Originator (RFRO)**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.46|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SCT Inst Instruction._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|4.47|0..n|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|5.0|0..n|FITo FIPayment Cancellation Request V08<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 122 -->

- **2.10 Inter-PSP Negative Response to the Request for Recall by the Originator Dataset (DS-09)**

#### **2.10.1 Use of Resolution of Investigation (camt.029.001.09)**

In the context of a Request for Recall by the Originator of an SCT Inst, this message is to be used to transmit a negative response to a:

- Request for Recall by the Originator message (FI-to-FI Payment Cancellation Request V01, camt.056.001.08);

- a Request for Status Update on a Request for Recall by the Originator message (FIto-FI Payment Status Request, pacs.028.001.03, refer to section ‘Request for Status Update on a Request for Recall by the Originator’ below);

where the following apply:

- Index 3.0 ‘Status’: only sub-element ‘Confirmation’ can be used, populated with “RJCR” (Rejected Cancellation Request).

- Index 4.21 ‘Additional Information’: `o` A mandatory occurrence starting with “ATR072/” followed by the information as per attribute description ‘The specific reference of the Originator PSP for the Request for Recall by the Originator’.

   - In addition, when reason code was “AC03” (Wrong IBAN) in the camt.056, up to ten occurrences are allowed all starting with “ATR078/” followed by the information as per attribute description ‘Provision of all information available to file a legal claim to recover the funds in case of reason code ‘wrong unique identifier of the Beneficiary account’ (optional)’.

   - As a consequence, the ‘SEPA Mult.’ is set to [1..11].

The message caters for a single or group negative response.

**Note** : The use case of the message is implied by the ‘Message Name’, ‘camt.029.001.09’, the ‘Original Message Name Identification’ must begin with ‘pacs.008’ (the addition of a variant number and version number is optional), ‘Status’ set to “RJCR” and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes

<!-- page 123 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Negative Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Resolution Of Investigation V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Resolution Of Investigation V09<br>Scope<br>The ResolutionOfInvestigation message is sent by<br>a case assignee to a case creator/case assigner.<br>This message is used to inform of the resolution<br>of a case, and optionally provides details about.<br>- the corrective action undertaken by the case<br>assignee;<br>- information on the return where applicable.<br>RsltnOfInvstgtn|
||||**Type**|ResolutionOfInvestigationV09|
|1.0|1..1|Resolution Of Investigation V09<br>+Assignment|**ISO Name**<br>**ISO Definition**<br>|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.<br>|
||||**XML Tag**|Assgnmt|
||||**Te**|CaseAssinment5|
|1.1|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Identification|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|g<br>Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..**35|
||||<br>**_SEPA Length_**|<br>_1_<br>_.._ _35_|
|1.2|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_Instructing Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.|
||||**XML Tag**|<br>Assgnr|
||||**Type**|Party40Choice|
|1.3|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_Instructed Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>|
||||**XML Tag**|Assgne|
||||<br>**Type**|Party40Choice|
|1.4|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm<br>ISODateTime|
|2.0|0..1|Resolution Of Investigation V09<br>+Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Resolved Case<br>Identifies a resolved case.<br>RslvdCase<br>Case5|
|3.0|1..1|Resolution Of Investigation V09<br>+Status|**yp**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|**_(s)_** _Only ‘Confirmation’ is allowed._<br>Status<br>Indicates the status of the investigation.<br>Sts<br>InvestiationStatus5Choice|
||1..1||**yp**<br>**XML Tag**|g<br>xs:choice|

<!-- page 124 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Negative Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|
|3.1|1..1|Resolution Of Investigation V09<br>+Status<br>++Confirmation|**_SEPA Usage Rule(s)_** _Only "RJCR" is allowed._<br>**ISO Name**<br>Confirmation<br>**ISO Definition**<br>Specifies the status of the investigation, in a<br>coded form.<br>**XML Tag**<br>Conf<br>**Type**<br>ExternalInvestigationExecutionConfirmation1Co<br>de<br>**ISO Length**<br>1<br>**..** 4<br>**_SEPA Length_**<br>_1_<br>_.._ _4_<br>**_SEPA Code Restrictions_**|
||||**_RJCR_**<br>_RejectedCancellationRequest_<br>_Used when a requested cancellation has been_<br>_rejected._|
|3.2|1..n|Resolution Of Investigation V09<br>+Status<br>++Rejected Modification|**ISO Name**<br>Rejected Modification<br>**ISO Definition**<br>Reason for the rejection of a modification<br>request, in a coded form.<br>**XML Tag**<br>RjctdMod|
|3.3|1..1|Resolution Of Investigation V09<br>+Status<br>++Duplicate Of|**Type**<br>ModificationStatusReason1Choice<br>**ISO Name**<br>Duplicate Of<br>**ISO Definition**<br>Indicates a duplicated case.<br>Usage: When present, the case identified in the<br>message must be closed. The case identified as<br>duplicated (in this component) will be pursued.|
|3.4|1..1|Resolution Of Investigation V09<br>+Status<br>++Assignment Cancellation Confirmation|**XML Tag**<br>DplctOf<br>**Type**<br>Case5<br>**ISO Name**<br>Assignment Cancellation Confirmation<br>**ISO Definition**<br>Indicates whether the cancellation of the<br>assignment is confirmed or rejected.<br>Usage: If yes, the cancellation of the assignment<br>is confirmed.<br>If no, the cancellation of the assignment is<br>rejected and the investiation rocess will|
|4.0|1..n|Resolution Of Investigation V09<br>+Cancellation Details|g p<br>continue.<br>**XML Tag**<br>AssgnmtCxlConf<br>**Type**<br>YesNoIndicator<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Cancellation Details<br>**ISO Definition**<br>Specifies the details of the underlying<br>transactions being cancelled.<br>**XML Tag**<br>CxlDtls<br><br>|
||||**Type**<br>UnderlyingTransaction22|
|4.1|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Original Group Information And Status|**ISO Name**<br>Original Group Information And Status<br>**ISO Definition**<br>Provides information on the original cancellation<br>message, to which the resolution refers.<br>**XML Tag**<br>OrgnlGrpInfAndSts<br>**Type**<br>OriginalGroupHeader14|
|4.2|0..n|Resolution Of Investigation V09<br>+Cancellation Details<br>++Original Payment Information And Status|**ISO Name**<br>Original Payment Information And Status<br>**ISO Definition**<br>Provides information on the original (group of)<br>transactions, to which the cancellation status<br>refers.<br>**XML Ta**<br>OrnlPmtInfAndSts|
|4.3|1..n|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status|**g**<br>g<br>**Type**<br>OriginalPaymentInstruction30<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Transaction Information And Status<br>**ISO Definition**<br>Provides details on the original transactions to<br>which the cancellation request message refers.<br>**XML Tag**<br>TxInfAndSts<br>**Type**<br>PaymentTransaction102|

<!-- page 125 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Negative Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.4|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Mandatory._<br>Cancellation Status Identification<br>Unique and unambiguous identifier of a<br>cancellation request status, as assigned by the<br>assigner.<br>Usage: The cancellation status identification can<br>be used for reconciliation or to link tasks relating<br>to the cancellation request.<br>CxlStsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.5|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies the resolved case.<br>RslvdCase<br>Case5|
|4.6|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|4.7|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|4.8|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++Original Message Name Identification|<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_.._ <br>**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.9|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++OriginalCreation DateTime|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|4.10|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 126 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Negative Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.11|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T014 The Originator’s reference of the SCT_<br>_Inst Instruction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.12|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-T054 The Originator PSP’s reference of the_<br>_SCT Inst Transaction message._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.13|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.14|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|4.15|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Transaction Cancellation Status|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restr_**|**_(s)_** _Mandatory_<br>_Only "RJCR" is allowed._<br>Transaction Cancellation Status<br>Specifies the status of the transaction cancellation<br>request.<br>TxCxlSts<br>CancellationIndividualStatus1Code<br>**_ictions_**|
||||**_RJCR_**|_RejectedCancellationRequest_<br>_Cancellation request is rejected_|
|4.16|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Cancellation Status Reason Information<br>Provides detailed information on the cancellation<br>status reason.<br>CxlStsRsnInf<br>CancellationStatusReason4|

<!-- page 127 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Negative Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.17|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 The Name of the Beneficiary or AT-_<br>_C002 The BIC code of the Beneficiary PSP._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' for an Agent or ‘Name’ for a_<br>_non-financial institution._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the cancellation status.<br>Orgtr<br>PartyIdentification135|
|4.18|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**|_AT-R077 Reason Code for non-acceptance of the_<br>_Request for Recall by the Originator._<br>**_(s)_** _Mandatory._<br>Reason|
|||++++Reason|**ISO Definition**<br>**XML Tag**<br>|Specifies the reason for the status report.<br>Rsn<br>|
||||**Type**|CancellationStatusReason3Choice|
||1..1||**XML Tag**|xs:choice|
|4.19|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Reason<br>+++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only "AC04", "AM04", "ARDT", "CUST",_<br>_"LEGL", "NOAS" and "NOOR" are allowed._<br>Code<br>Reason for the cancellation status, in a coded<br>form.<br>Cd<br>ExternalPaymentCancellationRejection1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**<br>|
||||**_AC04_**|_ClosedAccountNumber_|
|||||_Account number specified has been closed on the_<br>_receiver’s books._|
||||**_AM04_**|_InsufficientFunds_<br>_Amount of funds available to cover specified_<br>_message amount is insufficient._|
||||**_ARDT_**|_AlreadyReturned_<br>_Cancellation not accepted as the transaction has_<br>_already been returned._|
||||**_CUST_**|_CustomerDecision_<br>_Reported when the cancellation cannot be_<br>_accepted because of a customer decision_<br>_(Creditor)._|
||||**_LEGL_**|_LegalDecision_<br>_Reported when the cancellation cannot be_<br>_accepted because of regulatory rules._|
||||**_NOAS_**|_NoAnswerFromCustomer_<br>_No response from beneficiary (to the cancellation_<br>_request)._|
||||**_NOOR_**|_NoOriginalTransactionReceived_<br>_Original transaction (subject to cancellation)_<br>_never received._|
|4.20|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Reason<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 128 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Negative Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.21|1..<br>11|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Additional Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R072 The specific reference of the Originator_<br>_PSP for the Request for Recall by the Originator._<br>_AT-R078 Provision of all information available_<br>_to file a legal claim to recover the funds in case_<br>_of reason code ‘wrong unique identifier of the_<br>_Beneficiary account’._<br>**_s)_** _Mandatory._<br>_First occurrence is mandatory and must start_<br>_with "ATR072/" followed by the information as_<br>_per attribute description. When reason code was_<br>_"AC03" (Wrong IBAN) in the camt.056, then up_<br>_to ten further optional occurrences are allowed,_<br>_all starting with "ATR078/" followed by the_<br>_information as per attribute description._<br>Additional Information<br>Further details on the cancellation status reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|4.22|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Resolution Related Information<br>Reference of a return or a reversal transaction that<br>is initiated to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>|
||||**Type**|ResolutionData1|
|4.23|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|4.24|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt|
||||**Type**|ISODate|
|4.25|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr<br>|
||||**Type**|Party40Choice|
|4.26|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne<br>Party40Choice|

<!-- page 129 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Negative Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.27|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of the initially sent_<br>_DS-02 which is to be cancelled._<br>**_(s)_** _Mandatory._<br>_The yellow shaded message elements under_<br>_‘Original Transaction Reference’ must be_<br>_populated with the same value as the message_<br>_elements of the original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|4.28|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the SCT Inst in euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|4.29|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmntT4Chi|
|4.30|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ype**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ouypeoce<br>_AT-T051 The Settlement Date of the SCT Inst_<br>_Transaction._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|4.31|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Tpe**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|4.32|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Execution Date|**y**<br>**ISO Name**<br>**ISO Definition**<br>**XML T**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>RdED|
|4.33|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**ag**<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|eqxctnt<br>DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|4.34|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|

<!-- page 130 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Negative Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.35|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T001 The identification code of the SCT Inst_<br>_Scheme._<br>_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation27|
|4.36|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++PaymentMethod|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|4.37|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|4.38|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance information._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|4.39|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The Identification Code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||**Type**|Party40Choice|
|4.40|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 The name of the Originator._<br>_AT-P005 The address of the Originator._<br>_AT-P004 The Originator identification Code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|4.41|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|4.42|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 131 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Negative Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.43|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|4.44|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.45|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|4.46|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Type**|Party40Choice|
|4.47|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||**Type**|CashAccount38|
|4.48|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr|
||||**Type**|Party40Choice|
|4.49|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SCT Inst Instruction._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|

<!-- page 132 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Negative Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.0|0..1|Resolution Of Investigation V09<br>+Modification Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Modification Details<br>Specifies the details of the underlying transaction<br>being modified.<br>ModDtls<br>PaymentTransaction107|
|6.0|0..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Claim Non Receipt Details<br>Specifies the details of the underlying transaction<br>for which a claim non receipt has been initiated.<br>ClmNonRctDtls<br>ClaimNonReceipt2Choice|
|7.0|0..1|Resolution Of Investigation V09<br>+Statement Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Statement Details<br>Details on the underlying statement entry.<br>StmtDtls<br>StatementResolutionEntry4|
|8.0|0..1|Resolution Of Investigation V09<br>+Correction Transaction|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Correction Transaction<br>References a transaction initiated to fix the case<br>under investigation.<br>CrrctnTx<br>CorrectiveTransaction4Choice|
|9.0|0..1|Resolution Of Investigation V09<br>+Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Related Information<br>Reference to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|
|10.0|0..n|Resolution Of Investigation V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 133 -->

- **2.11 Inter-PSP Positive Response to the Request for Recall by the Originator (DS-09)**

- **2.11.1 Use of inter-PSP return credit transfer message (pacs.004.001.09)**

- In the context of a Request for Recall by the Originator of an SCT Inst, this message is to be used to transmit a positive response to a:

- Request for Recall by the Originator message (FI-to-FI Payment Cancellation Request V01, camt.056.001.08)

- Request for Status Update of a Request for Recall by the Originator message (FIto-FI Payment Status Request, pacs.028.001.03, refer to section ‘Request for Status Update on a Request for Recall by the Originator’ below)

where the following applies:

- Index 1.9 ‘Interbank Settlement Date’ to be populated with AT-R076 ‘The settlement date for the positive response to the Request for Recall by the Originator’.

- Index 3.13 ‘Returned Interbank Settlement Amount’ to be populated with AT-R074 ‘The returned amount of the positive response to the Request for Recall by the Originator in euro’.

- Index 3.17 ‘Returned Instructed Amount’ may be used.

- Index 3.22 ‘Amount’ (under ‘Charges Information’) to be populated with AT-R075 ‘Fee for the positive response to the Request for Recall by the Originator in euro’, if any.

- Index 3.24 ‘Financial Institution Identification’ (under ‘Agent’ under ‘Charges Information’) to be populated with AT-C002 ‘The BIC code of the Beneficiary PSP’.

- Index 3.31 ‘Originator’ to be populated with AT-R002 ‘The Identification of the type of party initiating the “R” message’.

- Index 3.33 ‘Reason/Code’ (under ‘Return Reason Information’) to be populated only with “FOCR” (Following Cancellation Request).

- Index 3.35 ‘Additional Information’ under ‘Return Reason Information’ to be used with a mandatory occurrence starting with “ATR072/” followed by the information as per attribute description ‘The specific reference of the Originator PSP for the Request for Recall by the Originator’.

The message caters for a single or group positive response.

**Note:** Attribute AT-R001 ‘The type of R-message’ is implied is implied by the ‘Message Name’, ‘pacs.004.001.09’, the ‘Original Message Name Identification’ must begin with ‘pacs.008’ (the addition of a variant number and version number is optional), ‘Reason’ under ‘Return Reason Information’ set to “FOCR” and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’.

**Note:** Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 134 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Payment Return V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Return V09<br>Scope<br>The PaymentReturn message is sent by an agent<br>to the previous agent in the payment chain to<br>undo a payment previously settled.<br>PmtRtr<br>PaymentReturnV09|
|1.0|1..1|Payment Return V09<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader90|
|1.1|1..1|Payment Return V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Message Identification<br>Point to point reference, as assigned by the<br>instructing party and sent to the next party in the<br>chain, to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Payment Return V09<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|Payment Return V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn<br>|
||||**Type**|Authorisation1Choice|
|1.4|0..1|Payment Return V09<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg|
||||**Type**|BatchBookingIndicator|
|1.5|1..1|Payment Return V09<br>+Group Header<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 135 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.6|0..1|Payment Return V09<br>+Group Header<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>18|
|1.7|0..1|Payment Return V09<br>+Group Header<br>++Group Return|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Group Return<br>Indicates whether the return applies to the whole<br>group of transactions or to individual transactions<br>within the original group(s).<br>GrpRtr<br>|
||||**Type**|TrueFalseIndicator|
|1.8|1..1|Payment Return V09<br>+Group Header<br>++Total Returned Interbank Settlement<br>Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>_The fractional part has a maximum of two digits._<br>Total Returned Interbank Settlement Amount<br>Total amount of money moved between the<br>instructing agent and the instructed agent in the<br>return message.<br>TtlRtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999999999.99_|
|1.9|1..1|Payment Return V09<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R076 The settlement date for the positive_<br>_response to the Request for Recall by the_<br>_Originator._<br>**_s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt|
||||<br>**Type**|ISODate|
|1.10|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>SttlmInf<br>SettlementInstruction7|
|1.11|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Method|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_s)_** _Only "CLRG", "INGA" and "INDA" are allowed._<br>Settlement Method<br>Method used to settle the (batch of) payment<br>instructions.<br>SttlmMtd|
||||**Type**|SettlementMethod1Code|
||||**_SEPA Code Restri_**<br>|**_ctions_**<br>|
||||**_CLRG_**|_ClearingSystem_<br>_Settlement is done through a payment clearing_<br>_system._|
||||**_INDA_**|_InstructedAgent_<br>_Settlement is done by the agent instructed to_<br>_execute a payment instruction._|
||||**_INGA_**|_InstructingAgent_<br>_Settlement is done by the agent instructing and_<br>_forwarding the payment to the next party in the_<br>_payment chain._|

<!-- page 136 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.12|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct<br>CashAccount38|
|1.13|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys<br>ClearingSystemIdentification3Choice|
||11||**XML Tag**|xs:choice|
|1.14|..<br>1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Code|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Infrastructure through which the payment<br>instruction is processed, as published in an<br>external clearing system identification code list.<br>Cd<br>ExternalCashClearingSystem1Code<br>1<br>**..** 3<br>_1_<br>_.._ _3_|
|1.15|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Clearing system identification in a proprietary<br>form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|1.16|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Instructing Reimbursement Agent<br>Agent through which the instructing agent will<br>reimburse the instructed agent.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstgRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.17|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructing reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstgRmbrsmntAgtAcct<br>CashAccount38|
|1.18|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Instructed Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If InstructedReimbursementAgent<br>contains a branch of the InstructedAgent, then the<br>party in InstructedAgent will claim<br>reimbursement from that branch/will be paid by<br>that branch.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstdRmbrsmntAgt<br>BhAdFiilItittiIdtifiti6|
|1.19|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent<br>Account|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|rancnnancansuonencaon<br>Instructed Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructed reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstdRmbrsmntAgtAcct<br>CashAccount38|

<!-- page 137 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.20|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Third Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If ThirdReimbursementAgent contains a<br>branch of the InstructedAgent, then the party in<br>InstructedAgent will claim reimbursement from<br>that branch/will be paid by that branch.<br>ThrdRmbrsmntAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|1.21|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct<br>CashAccount38|
|1.22|0..1|Payment Return V09<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.23|0..1|Payment Return V09<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|0..1|Payment Return V09<br>+Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Sub-elements of ‘Original Group Information’_<br>_must be present in either 'Original Group_<br>_Information’ or in ‘Transaction Information’._<br>Original Group Information<br>Information concerning the original group of<br>transactions, to which the message refers.<br>OrgnlGrpInf<br>OriginalGroupHeader18|
|2.1|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lnth_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.2|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Name Identification|**_eg_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|Payment Return V09<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

SEPA Instant Credit Transfer Inter-PSP IGs 2025 Version 1.0 Approved

<!-- page 138 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.4|0..n|Payment Return V09<br>+Original Group Information<br>++Return Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Return Reason Information<br>Provides detailed information on the return<br>reason.<br>RtrRsnInf<br>|
||||**Type**|PaymentReturnReason6|
|3.0|1..n|Payment Return V09<br>+Transaction Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transactions,<br>to which the return message refers.<br>TxInf<br>|
||||**Type**|PaymentTransaction112|
|3.1|1..1|Payment Return V09<br>+Transaction Information<br>++Return Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory._<br>_This ID must be forwarded to the Originator PSP_<br>_and optionally to the Originator (and therefore it_<br>_is not a point-to-point reference)._<br>Return Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the returned transaction.<br>Usage: The instructing party is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>RtrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.2|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Sub-elements of ‘Original Group Information’_<br>_must be present in either 'Original Group_<br>_Information’ or in ‘Transaction Information’._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|3.3|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.4|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.5|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 139 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.6|0..1|Payment Return V09<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.7|1..1|Payment Return V09<br>+Transaction Information<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SCT_<br>_Inst Instruction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.8|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T054 The Originator PSP’s reference of the_<br>_SCT Inst Transaction message._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Originator’s PSP and is unique over time._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.9|0..1|Payment Return V09<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.10|0..1|Payment Return V09<br>+Transaction Information<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 140 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.11|1..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the SCT Inst in euro._<br>**_(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.12|0..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the OriginalInterbankSettlementDate is<br>the interbank settlement date of the original<br>instruction return message, and not of the return<br>message.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|3.13|1..1|Payment Return V09<br>+Transaction Information<br>++Returned Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-R074 The returned amount of the positive_<br>_response to the Request for Recall by the_<br>_Originator in euro._<br>**_(s)_** _The amount must be equal to the ‘Original_<br>_Interbank Settlement Amount’ less - if present -_<br>_the ‘Amount’ under ‘Charges Information’._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Returned Interbank Settlement Amount<br>Amount of money to be moved between the<br>instructing agent and the instructed agent in the<br>returned instruction.<br>RtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.14|0..1|Payment Return V09<br>+Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the InterbankSettlementDate is the<br>interbank settlement date of the return message,<br>and not of the original instruction.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 141 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.15|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.<br>Usage: the SettlementPriority is the settlement<br>priority of the return message, and not of the<br>original instruction.<br>SttlmPrty<br>|
||||**Type**|Priority3Code|
|3.16|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn<br>SettlementDateTimeIndication1|
|3.17|0..1|Payment Return V09<br>+Transaction Information<br>++Returned Instructed Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Returned Instructed Amount<br>Amount of money to be moved between the<br>debtor and the creditor, before deduction of<br>charges, in the returned transaction.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>RtrdInstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.18|0..1|Payment Return V09<br>+Transaction Information<br>++Exchange Rate|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_<br>11|
|3.19|0..1|Payment Return V09<br>+Transaction Information<br>++Compensation Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Compensation Amount<br>Amount of money asked or paid as compensation<br>for the processing of the instruction.<br>CompstnAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>|
|3.20|0..1|Payment Return V09<br>+Transaction Information<br>++Charge Bearer|<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restric_**<br>**_SLEV_**|**..**<br>**_s)_** _Only "SLEV" is allowed._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>Usage: The ChargeBearer applies to the return<br>message, not to the original instruction.<br>ChrgBr<br>ChargeBearerType1Code<br>**_tions_**<br>_FollowingServiceLevel_<br>_Charges are to be applied following the rules_|

<!-- page 142 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
||||**_SEPA Code Restr_**|**_ictions_**|
|||||_agreed in the service level and/or scheme._|
|3.21|0..1|Payment Return V09<br>+Transaction Information<br>++Charges Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only one occurrence is allowed._<br>Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the processing of<br>the return transaction.<br>ChrgsInf<br>Charges7|
|3.22|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-R075 Fee for the positive response to a_<br>_Request for Recall by the Originator in euro._<br>**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Amount<br>Transaction charges to be paid by the charge<br>bearer.<br>Amt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.23|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Agent<br>Agent that takes the transaction charges or to<br>which the transaction charges are due.<br>Agt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.24|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Financial Institution Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_(s)_** _Only 'BICFI' is allowed._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId|
||||**Type**|FinancialInstitutionIdentification18|
|3.25|0..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId|
||||**Type**|BranchData3|
|3.26|0..1|Payment Return V09<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by the clearing<br>system, to unambiguously identify the return<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 143 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|
|3.27|0..1|Payment Return V09<br>+Transaction Information<br>++Instructing Agent|**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Instructing Agent<br>**ISO Definition**<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>**XML Tag**<br>InstgAgt<br>**Type**<br>BranchAndFinancialInstitutionIdentification6|
|3.28|0..1|Payment Return V09<br>+Transaction Information<br>++Instructed Agent|**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Instructed Agent<br>**ISO Definition**<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).|
||||Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>**XML Tag**<br>InstdAgt|
||||**Type**<br>BranchAndFinancialInstitutionIdentification6|
|3.29|0..1|Payment Return V09<br>+Transaction Information<br>++Return Chain|**ISO Name**<br>Return Chain<br>**ISO Definition**<br>Provides all parties (agents and non-agents)<br>involved in a return transaction.<br>**XML Tag**<br>RtrChain|
||||**Type**<br>TransactionParties7|
|3.30|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information|**_SEPA Usage Rule(s)_** _Mandatory._<br>_Only one occurrence of ‘Return Reason_<br>_Information’ is allowed._<br>**ISO Name**<br>Return Reason Information<br>**ISO Definition**<br>Provides detailed information on the return<br>reason.<br> <br>|
||||**XML Tag**<br>RtrRsnInf|
||||**Type**<br>PaymentReturnReason6|
|3.31|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>_AT-R002 The Identification of the type of party_<br>_initiating the “R” message._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>_Only ‘Name’ is allowed._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Originator<br>**ISO Definition**<br>Party that issues the return.|
||||**XML Tag**<br>Orgtr|
||||<br><br>**Type**<br>PartyIdentification135|
|3.32|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information|**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Reason<br>**ISO Definition**<br>Specifies the reason for the return.|
|||+++Reason|**XML Tag**<br>Rsn|
||||<br><br>**Type**<br>ReturnReason5Choice|
||1..1||**XML Tag**<br>xs:choice|
|3.33|1..1|Payment Return V09|**_SEPA Usage Rule(s)_** _Only "FOCR" is allowed._|
|||<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Code|<br>**ISO Name**<br>Code<br>**ISO Definition**<br>Reason for the return, as published in an external<br>reason code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalReturnReason1Code<br>**ISO Length**<br>1<br>**..** 4<br>**_SEPA Length_**<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restrictions_**|
||||**_FOCR_**<br>_FollowingCancellationRequest_<br>_Returnfollowing a cancellation request_|

<!-- page 144 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.34|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the return, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|3.35|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Additional Information|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-R072 The specific reference of the Originator_<br>_PSP for the Request for Recall by the Originator._<br>**_s)_** _Mandatory._<br>_Only one occurence starting with “ATR072/”_<br>_followed by the information as per attribute_<br>_description is allowed._<br>Additional Information<br>Further details on the return reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|3.36|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of the received_<br>_DS-02 which is being returned._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.37|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.38|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.39|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the SCT Inst_<br>_Transaction._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.40|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|

<!-- page 145 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.41|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.42|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.43|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.44|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T001 The identification code of the SCT Inst_<br>_Scheme._<br>_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||**Type**|PaymentTypeInformation27|
|3.45|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.46|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.47|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance information._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.48|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|

<!-- page 146 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.49|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 The name of the Originator._<br>_AT-P005 The address of the Originator._<br>_AT-P004 The Originator identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.50|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|3.51|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.52|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.53|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.54|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.55|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Type**|Party40Choice|
|3.56|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 147 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Positive Response to a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.57|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|3.58|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SCT Inst Instruction._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.59|0..n|Payment Return V09<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|Payment Return V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 148 -->

- **2.12 Request for Status Update on a Request for Recall by the Originator**

#### **2.12.1 Use of FI To FI Payment Status Request (pacs.028.001.03)**

This message is sent to the Beneficiary PSP in case the Originator PSP did not receive a response to a Request for Recall by the Originator, where the following applies:

- Index 3.3 ‘Original Instruction Identification’ must be populated with a cancellation ID (AT-R072) of the related camt.056 Transaction Information.

In an SCT Inst context, the message is used for a single or group status request.

**Note:** The use case of the message is implied by the ‘Message Name’, ‘pacs.028.001.03’, the ‘Original Message Name Identification’ must begin with ‘camt.056’ (the addition of a variant number and version number is optional), the population of index 3.3 ‘Original Instruction Identification’ and ‘Payment Type Information’ mentioning “INST” (Transaction is related to an Instant Credit Transfer) under ‘Local Instrument/Code’.

**Note:** Message elements under ‘Original Transaction Reference’ are based on DS-02 attributes.

<!-- page 149 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|
|||Document|**XML Tag**<br>Document<br>**Type**<br>Document|
||1..1|FITo FIPayment Status Request V03|**ISO Name**<br>FITo FIPayment Status Request V03<br>**ISO Definition**<br>Scope<br>The<br>FinancialInstitutionToFinancialInstitutionPayme<br>ntStatusRequest message is sent by the debtor<br>agent to the creditor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system.  It is used to request a<br>FIToFIPaymentStatusReport message containing<br>information on the status of a previously sent<br>instruction.<br>**XML Tag**<br>FIToFIPmtStsReq<br><br>|
||||**Type**<br>FIToFIPaymentStatusRequestV03|
|1.0|1..1|FITo FIPayment Status Request V03<br>+Group Header|**ISO Name**<br>Group Header<br>**ISO Definition**<br>Set of characteristics shared by all individual<br>transactions included in the status request<br>message.<br>**XML Tag**<br>GrpHdr|
||||**Type**<br>GroupHeader91|
|1.1|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Message Identification|**ISO Name**<br>Message Identification<br>**ISO Definition**<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>**XML Tag**<br>MsgId<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>Creation Date Time<br>**ISO Definition**<br>Date and time at which the message was created.<br>**XML Tag**<br>CreDtTm<br>**Type**<br>ISODateTime|
|1.3|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Instructing Agent<br>**ISO Definition**<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>**XML Tag**<br>InstgAgt<br>**Type**<br>BranchAndFinancialInstitutionIdentification6|
|1.4|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Instructed Agent<br>**ISO Definition**<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>**XML Tag**<br>InstdAgt<br>**Type**<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 150 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Reque**<br>|**st for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.0|1..1|FITo FIPayment Status Request V03<br>+Original Group Information|**_SEPA Usage Rule(s_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_)_** _Mandatory._<br>_Only one occurence is allowed._<br>Original Group Information<br>Original group information concerning the group<br>of transactions, to which the status request<br>message refers to.<br>OrgnlGrpInf<br>OriginalGroupInformation27|
|2.1|1..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Message Name Identification|**_SEPA Usage Rule(s_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_)_** _Must begin with ‘camt.056’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|2.4|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original message.<br>OrgnlNbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|2.5|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Original Control Sum<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>_17_<br>18|
|3.0|1..n|FITo FIPayment Status Request V03<br>+Transaction Information|**_SEPA Usage Rule(s_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transaction,<br>to which the status request message refers.<br>TxInf<br>PaymentTransaction113|

<!-- page 151 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.1|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Status Request Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|**_(s)_** _Mandatory._<br>_This ID must be forwarded to the Beneficiary_<br>_PSP (and therefore it is not a point-to-point_<br>_reference)._<br>Status Request Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the status request.<br>Usage: The instructing party is the party sending<br>the request message and not the party that sent<br>the original instruction that is being reported on.<br>StsReqId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.2|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Original Group Information<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlGrpInf|
||||**Type**|OriginalGroupInformation29|
|3.3|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_(s)_** _Mandatory._<br>_Must be populated with a cancellation ID (AT-_<br>_R072) of the relevant camt.056 Transaction_<br>_Information._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|3.4|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-T014 Originator’s reference of the SCT Inst_<br>_Instruction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.5|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T054 The Originator PSP’s reference number_<br>_of the SCT Inst Transaction message._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 152 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.6|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.7|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Acceptance Date Time|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T056 Timestamp of the SCT Inst Transaction._<br>**_(s)_** _This information is to be retrieved from the_<br>_original transaction._<br>Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>|
||||**Type**|ISODateTime|
|3.8|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|3.9|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructing Agent|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.10|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructed Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.11|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.12|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the SCT Inst in euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 153 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.13|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||**Type**|AmountType4Choice|
|3.14|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the SCT Inst_<br>_Transaction._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.15|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt|
|3.16|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.17|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.18|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.19|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 The category purpose of the SCT Inst_<br>_Instruction._<br>_AT-T001 The identification code of the SCT Inst_<br>_Scheme._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.20|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.21|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|

<!-- page 154 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.22|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance Information sent by the_<br>_Originator to the Beneficiary in the SCT Inst_<br>_Instruction._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.23|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>|
||||**Type**|Party40Choice|
|3.24|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-P001 The name of the Originator_<br>_AT-P005 The address of the Originator_<br>_AT-P004 The Originator identification code_<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>|
||||**Type**|Party40Choice|
|3.25|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator_<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|3.26|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|_AT-D002 The BIC code of the Originator PSP._<br>**_e(s)_** _Mandatory._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.|
||||**XML Tag**<br>|DbtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.27|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|3.28|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.|
||||**XML Tag**<br>**Type**|CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 155 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.29|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|3.30|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|3.31|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|3.32|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|3.33|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SCT Inst Instruction._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.34|0..n|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData|
||||**Type**|SupplementaryData1|
|4.0|0..n|FITo FIPayment Status Request V03<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 156 -->

- **3** **<u>LIST OF CHANGES IN THE SCT INST INTER-PSP IMPLEMENTATION GUIDELINES - RELATIVE TO 2023 VERSION V1.2</u>**

**_Note: This list is for informational purposes only. The changes included in the body of the document are the ones in effect and also encompass those resulting from errata document EPC053-23._**

#### **SYMBOLS USED**

1. Column one contains the identification number of the Change

2. Column two contains the reference(s) to the relevant Index Number

3. Column three contains the reference(s) to the relevant section or message element (including full path)

4. Column four contains a description of the change

5. Column five contains the type of change:

   - TYPO: Typing and layout errors

   - CLAR: Clarification of the text

   - CHAN: Change in or further alignment with the Rulebook content

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
|1.||0.1 References|Inclusion of following references:<br>-<br>XML Schema Part 2: Datatypes Second Edition -<br>W3C Recommendation 28 October 2004<br>-<br>EPC153-22 EPC Guidance Document: Provision of<br>Addresses under the EPC Payment Schemes<br>-<br>EPC088-22 EPC Guidance Document – Improve<br>Transparency for Retail Payment End-Users<br>Removal of reference to “EPC0023-16 Maximum<br>Amount for instructions under SCT Inst Scheme<br>Rulebook”.|CHAN|
|2.||0.3 Purpose of<br>Document|Update in Note (see bold text): “In section 4.2.3. B<br>of the SCT Inst Rulebook it is stated that<br>“Participants are free to agree on a bilateral or<br>multilateral basis with other Participants on a target<br>maximum execution time of less than**~~510~~**seconds”|CHAN|
|3.||1.5.2 Timestamps|Inclusion of new section|CHAN|
|4.||1.7 Change over date|Inclusion of note:<br>“As of 22 November 2026 at 03:30 CET only the use<br>of structured and hybrid addresses will be allowed<br>(i.e. the provision of unstructured addresses is no<br>longer allowed as from this date). For further details,<br>please see EPC Guidance Document “Provision of<br>Addresses under the EPC Payment Schemes” [11].”|CHAN|
|**2.1**|**Inter-P**|**SP Payment Dataset (D**|**S-02)**||
|5.|<sup>1.6</sup>|FITo FICustomer Credit<br>Transfer V08<br>+Group Header<br>++Total Interbank|SEPA Usage Rule updated as follows (see bold text):|CHAN|

<!-- page 157 -->

|**N°**|**#**|**Section / Message**<br>**Element**|<br>**Description**|**Type**|
|---|---|---|---|---|
|||Settlement Amount|“Amount must be 0.01 or**more and**<br>**999999999999999.99 or less**. **~~or up to the~~**<br>**~~maximum amount per instruction that can be~~**<br>**~~processed under the Scheme as defined in~~**<br>**~~document EPC023-16 “Maximum Amount for~~**<br>**~~Instructions under the SCT Instant Rulebook",~~**<br>**~~or the maximum amount as agreed between~~**<br>**~~individual Participants or communities of~~**<br>**~~Participants.”~~**||
|6.|<sup>2.8</sup>|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Interbank Settlement<br>Amount|SEPA Usage Rule updated as follows (see bold text):<br>“Amount must be 0.01 or**more and 999999999.99**<br>**or less**. **~~or up to the maximum amount per~~**<br>**~~instruction that can be processed under the~~**<br>**~~Scheme as defined in document EPC023-16~~**<br>**~~“Maximum Amount for Instructions under the~~**<br>**~~SCT Instant Rulebook", or the maximum~~**<br>**~~amount as agreed between individual~~**<br>**~~Participants or communities of Participants.”~~**|CHAN|
|7.|<sup>2.13</sup>|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Acceptance Date Time|SEPA Usage Rule updated as follows (see bold text):<br>**~~“The~~**Timestamp**s**must be unambiguous **~~and least~~**<br>include milliseconds.**The representation of**<br>**milliseconds must follow the W3C**<br>**recommendation.”**<br>Inclusion of timestamp pattern:<br>[0-9]{4}(-[0-9]{2}){2}T[0-9]{2}(:[0-<br>9]{2}){2}(\.[0-9]{0,2}[1-9])?(Z|([-+][0-9]{2}(:[0-<br>9]{2})?))|CHAN|
|8.|<sup>2.37</sup>|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation<br>Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of<br>‘Other’ is allowed.”|CHAN|
|9.|<sup>2.44</sup>|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Debtor<br>+++Postal Address|SEPA Usage Rules updated as follows:<br>"STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory.<br>At least one occurrence of ‘Address line’ is<br>mandatory.<br>UNSTRUCTURED: (As of 22 November 2026 at 03:30<br>CET only the use of structured and hybrid addresses<br>will be allowed - based on available information at<br>the moment of publication): At least one occurrence<br>of ‘Address line’ is mandatory. ‘Postal Address’ sub-<br>elements other than ‘Address Line’ and ‘Country’ are<br>forbidden. The use of ‘Country’ is mandatory  when<br>either the Debtor Agent or Creditor Agent is located<br>in a non-EEA SEPA country or territory.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’~~|CHAN|

<!-- page 158 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
||||~~sub-elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is~~<br>~~allowed; it is recommended when either the Debtor~~<br>~~Agent or Creditor Agent is a non-EEA SEPA PSP. If~~<br>~~'Address Line' is not used, then at least 'Town Name'~~<br>~~and 'Country' must be used.~~||
|10.|<sup>2.60</sup>|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|SEPA Usage Rule updated as follows:<br>“Up to two occurrences are allowed.”<br>~~Only two occurrences are allowed. If ‘Address Line’ is~~<br>~~used, then ‘Postal Address’ sub-elements other than~~<br>~~‘Country’ are forbidden. A combination of ‘Address~~<br>~~Line’ and 'Country’ is allowed; it is recommended~~<br>~~when either Debtor Agent or Creditor Agent is a non-~~<br>~~EEA SEPA PSP.~~|CHAN|
|11.|<sup>2.62</sup>|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Debtor<br>+++Identification<br>++++Organisation<br>Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of<br>‘Other’ is allowed.”|CHAN|
|12.|<sup>2.80</sup>|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Creditor<br>+++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory.<br>At least one occurrence of ‘Address line’ is<br>mandatory.<br>UNSTRUCTURED: (As of 22 November 2026 at 03:30<br>CET only the use of structured and hybrid addresses<br>will be allowed - based on available information at<br>the moment of publication): At least one occurrence<br>of ‘Address line’ is mandatory. ‘Postal Address’ sub-<br>elements other than ‘Address Line’ and ‘Country’ are<br>forbidden.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’~~<br>~~sub-elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is~~<br>~~allowed. If 'Address Line' is not used, then at least~~<br>~~'Town Name' and 'Country' must be used.~~|CHAN|
|13.|<sup>2.96</sup>|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Creditor<br>+++Postal Address<br>++++Address Line|SEPA Usage Rule updated as follows:<br>“Up to two occurrences are allowed.”<br>~~Only two occurrences are allowed. If ‘Address Line’ is~~<br>~~used, then ‘Postal Address’ sub-elements other than~~<br>~~‘Country’ are forbidden. A combination of ‘Address~~<br>~~Line’ and 'Country’ is allowed.~~|CHAN|
|**2.2 N**|**egative**|**Confirmation Message**|**(DS-03)**||
|14.||2.2.1|Note updated as follows (see bold text):|CHAN|

<!-- page 159 -->

|**N°**|**#**|**Section / Message**<br>**Element**|<br>**Description**|**Type**|
|---|---|---|---|---|
||||“Attribute AT-R001 ‘The type of R-message’ is<br>implied by the ‘Message Name’, ‘pacs.002.001.10’,<br>the ‘Original Message Name Identification’**must**<br>**begin with ‘pacs.008’ (the addition of a variant**<br>**number and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~,~~‘Group Status’ or ‘Transaction<br>Status’  set to “RJCT” and ‘Payment Type<br>Information’ mentioning “INST” (Transaction is<br>related to an Instant Credit Transfer) under ‘Local<br>Instrument/Code’.”||
|15.|<sup>2.2</sup>|FITo FIPayment Status<br>Report V10<br>+Original Group<br>Information And Status<br>++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed.~~Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|16.||2.2.2|Removal of reason code “AM02” (Amount Exceeds<br>the maximum authorized amount for SCT Inst) in line<br>with the definition of AT-R004 ‘The reason code for<br>non-acceptance of the SCT Inst’ in the 2025 SCT Inst<br>Rulebook.|CHAN|
|**2.3. P**|**ositive**|**Confirmation Message**|**(DS-03)**||
|17.||2.3.1|Note updated as follows (see bold text):<br>“The use case of the message is implied by the<br>Name’,‘pacs.002.001.10’, the ‘Original Message<br>Name Identification’**must begin with ‘pacs.008’**<br>**(the addition of a variant number and version**<br>**number is optional)****~~set to ‘pacs.008.001.08’~~**,<br>‘Group Status’ set to “ACCP” and ‘Payment Type<br>Information’ mentioning “INST” (Transaction is<br>related to an Instant Credit Transfer) under ‘Local<br>Instrument/Code’.”|CHAN|
|18.|<sup>2.2</sup>|FITo FIPayment Status<br>Report V10<br>+Original Group<br>Information And Status<br>++Original Message Name|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed.~~Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.4 R**|**ecall of**|<br>Identification<br>**an SCT Inst Dataset (D**<br>|**S-05)**||
|19.||2.4.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘The type of R-message’ is<br>implied by the ‘Message Name’ set to<br>‘camt.056.001.08’, the ‘Original Message Name<br>Identification’**must begin with ‘pacs.008’ (the**<br>**addition of a variant number and version**<br>**number is optional)****~~set to ‘pacs.008.001.08’~~**~~,~~<br>‘Reason’ set to “DUPL”, “FRAD” or ”TECH”” (under<br>‘Code’) and ‘Payment Type Information’ mentioning<br>“INST” (Transaction is related to an Instant Credit<br>Transfer) under ‘Local Instrument/Code’.”<br>Inclusion of following note:<br>**“**Only one Recall can be sent for a given SCT Inst<br>Transaction during the periods mentioned in the SCT<br>Inst Rulebook [1]. The Originator PSP is not allowed<br>to send another SCT Inst Recall for the same initial<br>SCT Inst Transaction.”|CHAN|

<!-- page 160 -->

|**N°**|**#**|**Section / Message**<br>**Element**|<br>**Description**|**Type**|
|---|---|---|---|---|
|20.|<sup>4.7</sup>|FITo FIPayment<br>Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group<br>Information<br>++++Original Message<br>Name Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed.~~Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.5 I**|**nter-PSP**|**Negative Response to**|**a Recall of an SCT Inst Dataset (DS-06)**||
|21.||2.5.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘The type of R-message’ is<br>implied by the ‘Message Name’,‘camt.029.001.09’,<br>the ‘Original Message Name Identification’**must**<br>**begin with ‘pacs.008’ (the addition of a variant**<br>**number and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~,~~‘Status’ set to “RJCR” and<br>‘Payment Type Information’ mentioning “INST”<br>(Transaction is related to an Instant Credit Transfer)<br>under ‘Local Instrument/Code’.”|CHAN|
|22.  <br>**2.6 I**|<sup>4.8</sup><br>**nter-PSP**|Resolution Of Investigation<br>V09<br>+Cancellation Details<br>++Transaction Information<br>And Status<br>+++Original Group<br>Information<br>++++Original Message<br>Name Identification<br>**Positive Response to**|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed.~~Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”<br>**a Recall of an SCT Inst Dataset (DS-06)**|CHAN|
|23.||2.6.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 is implied by the ‘Message Name’,<br>‘pacs.004.001.09’, the ‘Original Message Name<br>Identification’**must begin with ‘pacs.008’ (the**<br>**addition of a variant number and version**<br>**number is optional)****~~set to ‘pacs.008.001.08’~~**~~,~~<br>‘Reason’ under ‘Return Reason Information’ set to<br>“FOCR” and ‘Payment Type Information’ mentioning<br>“INST” (Transaction is related to an Instant Credit<br>Transfer) under ‘Local Instrument/Code’.”|CHAN|
|24.|<sup>2.2</sup><br>3.4|Payment Return V09<br>+Original Group<br>Information<br>++Original Message Name<br>Identification<br>Payment Return V09<br>+Transaction Information<br>++Original Group<br>Information<br>+++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed.~~Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.7 R**|**equest fo**|**r Status Update on a**|**Recall of an SCT Inst**||
|25.||2.7.1|Note updated as follows (see bold text):|CHAN|

<!-- page 161 -->

|**N°**|**#**|**Section / Message**<br>**Element**|<br>**Description**|**Type**|
|---|---|---|---|---|
||||“The use case of the message is implied by the<br>‘Message Name’, ‘pacs.028.001.03’, the ‘Original<br>Message Name Identification’**must begin with**<br>**‘camt.056’ (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘camt.056.001.08’~~**~~,~~the population of index 3.3<br>‘Original Instruction Identification’ and ‘Payment<br>Type Information’ mentioning “INST” (Transaction is<br>related to an Instant Credit Transfer) under ‘Local<br>Instrument/Code’.”||
|26.|<sup>2.2</sup>|FITo FIPayment Status<br>Request V03<br>+Original Group<br>Information<br>++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only camt.056.001.08 is allowed.~~Must begin with<br>‘camt.056’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.8 D**<br>**PSP (**|**ataset f**<br>**DS-07)**|**or the SCT Inst Transac**|**tion Status Investigation Message Sent by the Ori**|**ginator**|
|27.||2.8.1.|SEPA Usage Rule updated as follows (see bold text):<br>“This message is sent to the Beneficiary PSP in case<br>the Originator PSP has not received a confirmation<br>**message**(positive or negative)**two****~~five~~**seconds<br>after the time-out deadline.”<br>Note updated as follows (see bold text):<br>“The use case of the message is implied by the<br>‘Message Name’ set to ‘pacs.028.001.03’, the<br>‘Original Message Name Identification’**must begin**<br>**with ‘pacs.008’ (the addition of a variant**<br>**number and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~a~~nd ‘Payment Type Information’<br>mentioning “INST” (Transaction is related to an<br>Instant Credit Transfer) under ‘Local<br>Instrument/Code’.”|CHAN|
|28.  <br>**2.9 R**|<sup>2.2</sup><br>**equest f**|FITo FIPayment Status<br>Request V03<br>+Original Group<br>Information<br>++Original Message Name<br>Identification<br>**or Recall by the Origin**|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed.~~Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”<br>**ator Dataset (DS-08)**|CHAN|
|29.||2.9.1|Note updated as follows (see bold text):<br>“The use case of the message is implied by the<br>‘Message Name’, ‘camt.056.001.08’, the ‘Original<br>Message Name Identification’**must begin with**<br>**‘pacs.008’ (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~,~~‘Originator’ set to AT-P001 ‘The<br>name of the Originator’, ‘Reason’ set to “AC03”,<br>“AM09” or “CUST” (under ‘Code’), and ‘Payment Type<br>Information’ mentioning “INST” (Transaction is<br>related to an Instant Credit Transfer) under ‘Local<br>Instrument/Code’.”<br>Inclusion of following note:|CHAN|

<!-- page 162 -->

|**N°**|**#**|**Section / Message**<br>**Element**|<br>**Description**|**Type**|
|---|---|---|---|---|
||||**“**Only one Request for Recall by the Originator can be<br>sent for a given SCT Inst Transaction. The Originator<br>PSP is not allowed to send another Request for Recall<br>by the Originator for the same initial SCT Inst<br>Transaction.”||
|30.|<sup>4.7</sup>|FITo FIPayment<br>Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group<br>Information<br>++++Original Message<br>Name Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed.~~Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.10**|**Inter-P**|**SP Negative Response t**|**o the Request for Recall by the Originator Dataset**|**(DS-09)**|
|31.||2.10.1|Note updated as follows (see bold text):<br>“The use case of the message is implied by the<br>‘Message Name’, ‘camt.029.001.09’, the ‘Original<br>Message Name Identification’**must begin with**<br>**‘pacs.008’ (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~,~~‘Status’ set to “RJCR” and<br>‘Payment Type Information’ mentioning “INST”<br>(Transaction is related to an Instant Credit Transfer)<br>under ‘Local Instrument/Code’.”|CHAN|
|32.  <br>**2.11**|<sup>4.8</sup><br>**Inter-PS**|Resolution Of Investigation<br>V09<br>+Cancellation Details<br>++Transaction Information<br>And Status<br>+++Original Group<br>Information<br>++++Original Message<br>Name Identification<br>**P Positive Response to**<br>|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed.~~Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”<br>**the Request for Recall by the Originator (DS-09)**|CHAN|
|33.||2.11.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘The type of R-message’ is<br>implied is implied by the ‘Message Name’,<br>‘pacs.004.001.09’, the ‘Original Message Name<br>Identification’**must begin with ‘pacs.008’ (the**<br>**addition of a variant number and version**<br>**number is optional)****~~set to ‘pacs.008.001.08’~~**~~,~~<br>‘Reason’ under ‘Return Reason Information’ set to<br>“FOCR” and ‘Payment Type Information’ mentioning<br>“INST” (Transaction is related to an Instant Credit<br>Transfer) under ‘Local Instrument/Code’.”|CHAN|
|34.|<sup>2.2</sup><br>3.4|Payment Return V09<br>+Original Group<br>Information<br>++Original Message Name<br>Identification<br>Payment Return V09<br>+Transaction Information<br>++Original Group<br>Information<br>+++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed.~~Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.12**|**Request**|**for Status Update on a**|**Request for Recall by the Originator**||

<!-- page 163 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
|35.||2.12.1|Note updated as follows (see bold text):<br>“The use case of the message is implied by the<br>‘Message Name’, ‘pacs.028.001.03’, the ‘Original<br>Message Name Identification’**must begin with**<br>**‘camt.056’ (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘camt.056.001.08’~~**~~,~~the population of index 3.3<br>‘Original Instruction Identification’ and ‘Payment<br>Type Information’ mentioning “INST” (Transaction is<br>related to an Instant Credit Transfer) under ‘Local<br>Instrument/Code’.”|CHAN|
|36.|<sup>2.2</sup>|FITo FIPayment Status<br>Request V03<br>+Original Group<br>Information<br>++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only camt.056.001.08 is allowed.~~Must begin with<br>‘camt.056’. The addition of a variant number and<br>version number is optional.”|CHAN|
