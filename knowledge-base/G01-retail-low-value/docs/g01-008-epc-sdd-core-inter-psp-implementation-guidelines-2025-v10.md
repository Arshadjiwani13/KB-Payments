---
document_id: g01-008
title: EPC — SDD Core Inter-PSP Implementation Guidelines (2025 v1.0)
group: G01
group_title: Retail Low-Value Payments
also_in:
- G07
source: European Payments Council
regulator: EPC
jurisdiction: EU
doc_type: specification
tier: 1A
status: in-force
effective_date: '2025-10-05'
licence: public
source_url: https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC114-06%20SDD%20Core%20Inter-PSP%20IG%202025%20V1.0.pdf
format: pdf
page_count: 93
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 4cdd06023f2233204dd643021a59bfbcbd2f56df586cc45ad64097c981fb61e3
converter: pymupdf4llm/2.0
tags:
- epc
- eu
- g01
- iso20022
- specification
---

# EPC — SDD Core Inter-PSP Implementation Guidelines (2025 v1.0)

> **Publisher:** European Payments Council · **Jurisdiction:** EU · **Type:** specification · **Tier:** 1A · **Status:** in-force · **Date:** 2025-10-05  
> **Source:** <https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC114-06%20SDD%20Core%20Inter-PSP%20IG%202025%20V1.0.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 93 · **Original:** [g01-008-epc-sdd-core-inter-psp-implementation-guidelines-2025-v10.pdf](../originals/g01-008-epc-sdd-core-inter-psp-implementation-guidelines-2025-v10.pdf)  
> Interbank pacs.003 collection, pacs.002 reject, pacs.004 return/refund, pacs.007 reversal and camt.056 mapping for SDD Core

---

<!-- page 1 -->

**Published on 30 September 2026**

#### **<u>Important update</u>**

**The EPC has decided to delay the end date for the unstructured address format, from 15 November 2026 (initially 22 November 2026) to a future still to be defined date. The new end date will be determined in due course based on market and payment industry developments.**

**Accordingly, the EPC will continue to support unstructured addresses beyond the previously announced deadline, and any reference to the 22 November 2026 deadline in this document should be disregarded.**

# **SEPA Direct Debit Core Scheme Inter-PSP Implementation Guidelines**

**EPC114-06 / 2025 Version 1.0 / Date issued: 28 November 2024 / Date effective: 5 October 2025 Public**

#### **Abstract**

This document sets out the rules for implementing Version 1.1 of the 2025 SEPA Direct Debit Core Scheme Rulebook based on the 2019 message version of the ISO 20022 standard.

- _© 2025 Copyright European Payments Council (EPC) AISBL: Reproduction for non-commercial purposes is authorised, with acknowledgement of the source_

<!-- page 2 -->

## **TABLE OF CONTENTS**

|**0**<br>**DOCUMENT INFORMATION  … 2**|
|---|
|0.1 REFERENCES … 2|
|0.2 CHANGEHISTORY … 2|
|0.3 PURPOSE OFDOCUMENT … 3|
|**1**<br>**INTRODUCTION  … 4**|
|1.1 COVERAGE OF THESEPA IMPLEMENTATIONGUIDELINES … 4|
|1.2 USE OF THESEGUIDELINES BY THE INSTRUCTING AND INSTRUCTED PARTIES … 6|
|1.3 NOTATIONCONVENTIONS … 6|
|1.4 CHARACTERSET … 8|
|1.5 GENERALMESSAGEELEMENTSPECIFICATIONS … 8|
|_1.5.1_<br>_BIC  … 8_|
|_1.5.2_<br>_Identifier of the Creditor (AT-E005)  … 9_|
|_1.5.3_<br>_Mandate Identification (AT-M001 The Unique Mandate Reference)  … 9_|
|1.6 IMPLEMENTATION OFISO 20022 XMLRULES … 9|
|1.7 CHANGE-OVERDATE … 10|
|**2**<br>**MANDATORY PSP-TO-PSP MESSAGES  … 11**|
|2.1 INTER-PSP COLLECTION(DS-04)  … 11|
|_2.1.1_<br>_Use of the FI to FI Customer Direct Debit (pacs.003.001.08)  … 11_|
|2.2 INTER-PSP DIRECTDEBITRETURN/REFUND OF ACOLLECTION(DS-05)  … 43|
|_2.2.1_<br>_Use of the Payment Return (pacs.004.001.09)  … 43_|
|_2.2.2_<br>_Message Element Specifications  … 58_|
|2.3 INTER-PSP DIRECTDEBITREJECTDATASET(DS-05)  … 60|
|_2.3.1_<br>_Use of the FI to FI Payment Status Report (pacs.002.001.10)  … 60_|
|_2.3.2_<br>_Message Element Specifications  … 72_|
|2.4 INTER-PSP REVERSALINSTRUCTION FOR ACOLLECTION(DS-07)  … 74|
|_2.4.1_<br>_Use of the Payment Reversal (pacs.007.001.09)  … 74_|
|**3**<br>**LIST**<br>**OF**<br>**CHANGES**<br>**IN**<br>**THE**<br>**SDD**<br>**CORE**<br>**INTER-PSP**<br>**IMPLEMENTATION**<br>**GUIDELINES RELATIVE TO 2023 V1.1  … 89**|

<!-- page 3 -->

### **0** **<u>DOCUMENT INFORMATION</u>**

#### **0.1 References**

This section lists relevant documents of interest.

||**Document**<br>**Number**|**Title**|**Issued by:**|
|---|---|---|---|
|[1]|EPC016-06|SEPA Direct Debit Core Scheme Rulebook 2025<br>Version 1.1|EPC|
|||ISO 20022 XML Direct Debits and Related<br>messages:||
|[2]|-|•<br>Initiation<br>•<br>Clearing and Settlement<br>Note: The 2025 IGs are based on the 2019<br>message version of ISO 20022.|ISO 20022|
|[3]|ISO 3166|Country Codes|ISO|
|[4]|ISO 4217|Currency Code List|ISO|
|[5]|ISO 9362|Business Identifier Codes (BIC)|ISO|
|[6]|ISO 13616|IBAN: International Bank Account Number|ISO<sup>1</sup>|
|[7]|ISO/IEC<br>7064|Information technology - Security techniques -<br>Check character systems|ISO|
|[8]|ISO 11649|Structured<br>creditor<br>reference<br>to<br>remittance<br>information|ISO|
|[9]|EPC002-09|SEPA Core Direct Debit Scheme E-Mandate<br>Service Implementation Guidelines|EPC|
|[10]|EPC217-08|SEPA Requirements for an Extended Character<br>Set|EPC|
|[11]|EPC230-15|Clarification Paper on the Use of Slashes in<br>References, Identifications and Identifiers|EPC|
|[12]|EPC153-22|EPC Guidance Document: Provision of Addresses<br>under the EPC Payment Schemes|EPC|
|[13]|EPC088-22|EPC Guidance Document – Improve Transparency<br>for Retail Payment End-Users|EPC|

#### **0.2 Change History**

|**Issue**<br>**number**|**Dated**|**Reason for revision**|
|---|---|---|
|V1.0|20060824|Approved under the authority of the EPC Plenary March 2006|

> 1 See also <u>https://www.swift.com/standards/data-standards/iban-international-bank-accountnumber</u>

<!-- page 4 -->

|V2.3|20070619|EPC Plenary approval 19 June 2007|
|---|---|---|
|V3.1|20080624|EPC Plenary approval 24 June 2008|
|V3.2|20090122|EPC Plenary approval 17 December 2008|
|V3.3|20090402|EPC Plenary approval 31 March 2009|
|V3.4|20091101|EPC Plenary approval October 2009|
|V4.0|20091101|EPC Plenary approval October 2009|
|V5.0|20101101|EPC Plenary approval September 2010|
|V6.0|20111117|EPC Plenary approval September 2011|
|V7.0|20121130|EPC Plenary approval September 2012|
|V8.0|20141125|EPC Plenary approval October 2014|
|V9.0|20150126|EPC Plenary approval January 2015|
|2017 V1.0|20161103|Approval by the November 2016 Scheme Management Board|
|2019 V1.0|20181217|Scheme Management Board approval October 2018|
|2021 V1.0|20201029|Scheme Management Board approval October 2020|
|2023 V1.0|20220428|Scheme Management Board approval April 2022|
|2025 V1.0|20241031|Approval by the October 2024 Payment Scheme Management<br>Board (PSMB)|

#### **0.3 Purpose of Document**

The objective of these Guidelines is to define the rules to be applied to the interPayment Service Provider (PSP) ISO 20022 XML message standards for the implementation of the SEPA Direct Debits as defined in the SEPA Direct Debit Core Scheme Rulebook.

**Note:** The term “bank” has been replaced by “PSP” in all the EPC SEPA payment scheme rulebooks and associated implementation guidelines to formally reflect the changes introduced by the Payment Services Directive (PSD) to the categories of institutions that can offer payment services, and the variety in PSP categories that are eligible to adhere to the EPC SEPA payment schemes. However, please note that in the context of ISO, the term “bank” is still used.

**Note:** The term ‘Customer’ is to be understood as ‘Payment Service User’ (PSU), meaning a natural or legal person making use of a payment service in the capacity of payer, payee, or both. Such person can take up the role of Creditor and/or Debtor under the Scheme.

<!-- page 5 -->

### **1** **<u>INTRODUCTION</u>**

This document sets out the SEPA rules for implementing the inter-PSP direct debit ISO 20022 XML message standards. The SEPA Direct Debit Core Scheme Rulebook defines data sets which are implemented in the relevant ISO 20022 XML message standard as follows.

|**SEPA Direct Debit Scheme Rulebook**|**ISO 20022 XML Message Standards**|
|---|---|
|DS-01_The Mandate_|Not applicable as this refers to the paper<br>mandate|
|DS-02_The dematerialised Mandate_|For electronic Mandate see the e-Mandate<br>Service Implementation Guidelines|
|DS-04_The inter-PSP Collection_|FI to FI Customer Direct Debit<br>(pacs.003.001.08)|
|DS-05_Direct Debit Rejection_,_Return or_<br>_Refund of a Collection or a Reversal_|Return or Refund – Payment Return<br>(pacs.004.001.09)<br>Reject – Payment Status Report<br>(pacs.002.001.10)|
|DS-06<br>_PSP-to-Customer_<br>_Direct_<br>_Debit_<br>_Information_|Statements/advice ISO 20022 XML<br>standards are covered separately.|
|DS-07_The inter-PSP Reversal for a_<br>_Collection by the Creditor_|Reversal –Payment Reversal<br>(pacs.007.001.09)|
|DS-08<br>_The_<br>_request_<br>_and_<br>_response_<br>_message for a claim for the Refund of an_<br>_unauthorised transaction_|Not applicable as there is no specific XML<br>message available|
|DS-09<br>_The_<br>_request_<br>_and_<br>_response_<br>_template for a claim for the Refund of an_<br>_unauthorised transaction_|Not applicable as this refers to a paper<br>based exchange|
|DS-10_The request message for obtaining_<br>_a copy of a Mandate_|Not applicable as there is no specific XML<br>message available yet|
|DS-11_The template for the request and_<br>_the response for obtaining a copy of a_<br>_Mandate_|Not applicable as this refers to a paper<br>based exchange|

The Guidelines for the inter-PSP direct debit message standards are mandatory.

#### **1.1 Coverage of the SEPA Implementation Guidelines**

The purpose of the SEPA inter-PSP Implementation Guidelines, hereafter referred to as the Guidelines, is to provide guidance on the use of the Global ISO 20022 XML standards in making SEPA Direct Debit Core payments as defined in the SEPA Direct Debit Core Scheme Rulebook and supplemented by processing requirements.

The Guidelines are fully aligned to the SEPA Direct Debit Core requirements as defined in the Rulebook and identify message elements needed for inter-PSP processing while recognising message elements that may be available for use in Additional Optional Services (AOS), as shown below.

<!-- page 6 -->

<!-- Start of picture text -->
Global ISO 20022 XML Message Standards<br>Message  Message elements that  Message  Message<br>elements from  are mandatory in the  elements from  elements<br>the ISO  ISO messages or  the ISO  from ISO<br>messages  needed for Inter-PSP  messages  messages<br>corresponding to  Processing available for  not<br>Rulebook   use by AOS  applicable to<br>requirements within an EPC  SEPA<br>Governance<br>framework<br>EPC Implementation Guidelines for SEPA  To be  Not available<br>Core Mandatory subset, identifying  developed and  for use in<br>elements  documented by  SEPA<br>- to be used as defined in ISO AOS  payments<br>Communities<br>-<br>to be used with SEPA usage rules<br>(from or completing the Rulebook)<br>Note: yellow fields can be used in a<br>specific way for an AOS.<br>SEPA Payments<br><!-- End of picture text -->

Figure 1

These Guidelines define the SEPA Core Mandatory Subset<sup>2</sup> of the Global ISO 20022 XML standard that consists of message elements:

- required in the Rulebook as business requirements

- needed for processing by PSPs and clearing and settlement mechanisms

These message elements define the **SEPA Core service** and are denoted by yellow shading in the message structures given in the following chapters. Only these elements are further detailed with relevant SEPA Core requirements, such as the use of the message element, its components or the values that must be used. Usage rules, for example, may indicate limits on the number of repetitions, or code value restrictions, while format rules may be used to indicate the allowable combinations of components of a message element.

These Guidelines also recognise message elements and the usage rules in the ISO 20022 XML standard that may be available for use in an AOS, subject to a governance framework to be defined by the EPC. The definition and documentation of these message elements are a matter for the AOS communities involved. These message elements are denoted by white shading.

Where there are message elements that do not apply to SEPA payments, these are denoted with red shading in the right-most column of the message structures. To date, few such message elements have been identified.

> 2 The SEPA Core Mandatory subset is hereafter known as the SEPA Core service.

<!-- page 7 -->

- **1.2 Use of these Guidelines by the instructing and instructed parties**<sup>**3**</sup>

   - SEPA Core payments are executed using messages only containing message elements defined as part of the SEPA Core Mandatory Subset (shaded yellow in Figure 2).

   - Payments that include message elements that are defined and documented by AOS communities (shaded white/yellow in Figure 2) are considered as SEPA payments, but not as SEPA Core payments.

   - It is the responsibility of the instructing PSP of the message to ensure that message elements defined for use in an AOS are only included in messages sent to AOS community members.

   - The instructed PSP receiving a message containing AOS-related message elements, but which is not a member of the AOS community, may ignore the information, that is, not use it for processing, nor forward it to the next party in the chain. The instructed PSP, however, may reject the message for this reason.

#### **1.3 Notation Conventions**

The Guidelines are presented in a similar format than the one used in the ISO 20022 XML standard.

|**#**|**SEPA**<br>**Mult**|**Message Element**|**SEPA Core Requirements**|
|---|---|---|---|
|1.00|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2|**_SEPA Usage Rule(s)_**<br>_(e.g. Mandatory)_<br>**_SEPA Format Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>(Yellow: Message Element that is part of the SEPA<br>Core Service)|
||1..1||**XML Tag**<br>xs:choice|
|1.01|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2<br>++++Sublevel 3|**_SEPA Rulebook_** _(Attribute used in Rulebook)_<br>**_SEPA Usage Rule(s)_**<br>(_e.g. Only ‘SEPA’ is allowed.)_<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>(Yellow: Message Element that is part of the SEPA<br>Core Service)|
||||**_SEPA Code restrictions_**|
||||**_SEPA_**<br>_SingleEuroPaymentsArea_<br>_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|

> 3 Instructing and instructed parties include CSMs.

<!-- page 8 -->

|1.02|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2<br>++++Sublevel 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>(White: Message Element that is not part of the<br>Core Service but is available for use in a SEPA AOS)|
|---|---|---|---|
|1.0n|0..1|Message root<br>+Group Header<br>++Sublevel 1|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>(Red: Message Element that is not to be used in<br>SEPA Payments)|

Figure 2

#### Where:

- Column 1 indicates the message element Index number specific to these Implementation Guidelines.

   - Components of message elements that are not allowed in SEPA payments or where no SEPA requirements are defined are not displayed in full as the ISO 20022 XML standard applies.

- Column 2 indicates the mandatory or optional status and the number of repetitions defined by the SEPA Core Requirements, e.g.:

      - 0..1 element is optional and may only be present once

      - 0..n element is optional with unlimited repetition

      - 1..1 element is mandatory and must be present exactly once

      - 1..n element is mandatory with unlimited repetition

The displayed SEPA multiplicity may thus differ from the one of the ISO 20022 XML standard. When an element is shaded yellow, possible remaining ISO 20022 occurrences are available for use in an AOS.

Empty elements are not allowed (i.e. a message shall not contain elements without content).

- Column 3 indicates the full path of an element where the last line contains the name of the message element as defined in the ISO 20022 XML standard. When an element contains sub-elements these are indented to the right and noted with a plus sign (+) per level.

- Column 4 specifies in italic characters the SEPA Core Requirements as additional rules to those specified in the ISO 20022 XML standard, which are shown in non-italic characters.

   - When defined in the Rulebook, the attribute is indicated by the attribute name and where applicable, the number, i.e., AT-XXXX. Those message elements are shaded yellow.

   - When the message element relates to inter-PSP processing requirements, it is shaded yellow.

   - When the message element specified in the ISO 20022 XML standard is used for SEPA payments without change (regarding the definition and any usage rules), no specific SEPA Core requirements are provided and is shaded yellow.

<!-- page 9 -->

- When the message element is specified in the ISO 20022 XML standard as optional, but is mandatory in SEPA Core requirements, this is specified as ‘Mandatory’ and is shaded yellow.

- When the message element is not available for use in SEPA payments, this is indicated with red shading. Note that these message elements are similarly not available for use in an AOS.

- The SEPA length is indicated for every message element (if applicable), even if it is the same length as in the ISO 20022 XML standard.

Column 4 may also indicate conditional relations between message components or elements, e.g. either component 1 or component 2 must be present, component 1 and component 2 are mutually exclusive. For XML Tag “xs:choice” (containing just one subsequent component or element due to applied restrictions on subsequent components or elements) column 4 may indicate, that the “choice” nature is lost due to applied restrictions i.e. only one element is shaded yellow.

#### **1.4 Character Set**

The character set issue centres on the use of the full set of characters in the message elements. Two considerations are:

- While PSPs must be allowed to use the character set currently in use at national level,

- PSPs throughout SEPA cannot be required to support the full character set used in SEPA countries.

Therefore:

- The ISO 20022 XML messages allow for the full range of global language requirements (UTF-8)

- PSPs must be able to support the Latin character set commonly used in international communication, as follows: a b c d e f g h i j k l m n o p q r s t u v w x y z A B C D E F G H I J K L M N O P Q R S T U V W X Y Z 0 1 2 3 4 5 6 7 8 9 / - ? : ( ) . , '  + Space

- References, identifications and identifiers must respect the following [11]:

   - Content is restricted to the Latin character set as defined above

   - Content must not start or end with a ‘/’

   - Content must not contain ‘//’s

Note: When a slash is used as delimiter between the attribute number (AT-XXXX) or code (ABCD) and the data content, no space is allowed directly after this slash.

However, there may be bilateral or multilateral agreements to support one or more sets of characters beyond the Latin character set referred to above.

- **1.5 General Message Element Specifications**

- **1.5.1 BIC**

The BIC used to identify financial institutions (Agents in the ISO 20022 XML standards) may be either BIC 11 or BIC 8.

<!-- page 10 -->

#### **1.5.2 Identifier of the Creditor (AT-E005)**

The Creditor is identified in the scheme by an identifier as defined below. In these Guidelines, this identifier is indicated in the ISO 20022 data element ‘Creditor Scheme Identification’. The creditor can be a legal entity, or an association that is not a legal entity, or a person.

This identifier must be stable over time, to enable the Debtor and the Debtor PSP to come back to the Creditor for Refunds and complaints, and to check the existence of a valid Mandate at the presentation of Collections by the Creditor.

The Creditor identifier has the attributes defined in the Rulebook under AT-E005.

This section also applies to AT-M003 ‘The identifier of the original Creditor who issued the Mandate’.

The data element is case and space insensitive.

#### _Format Rule_ :

Positions 1 and 2 contain the ISO country code

- Positions 3 and 4 contain the check digits

- Positions 5 to 7 contain the Creditor Business Code. When the Creditor Business Code is not used, then the value is set to ‘ZZZ’. The Creditor Business Code cannot contain spaces.

- Positions 8 up to 35 contain the country-specific identifier

- Note: the calculation of the check digit requires the following preliminary steps:

   - Disregard positions 5 to 7

   - Take the country-specific part, positions 8 to 35, and delete all nonalphanumeric characters

   - Add the ISO country code and ‘00’ to the right-hand end

   - Convert letters to digits in accordance with conversion table 1

   - Apply the check character system MOD 97-10 (see ISO 7064)

|A|=|10|G|=|16|M|=|22|S|=|28|Y|=|34|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|B|=|11|H|=|17|N|=|23|T|=|29|Z|=|35|
|C|=|12|I|=|18|O|=|24|U|=|30||||
|D|=|13|J|=|19|P|=|25|V|=|31||||
|E|=|14|K|=|20|Q|=|26|W|=|32||||
|F|=|15|L|=|21|R|=|27|X|=|33||||

Table 1

#### **1.5.3 Mandate Identification (AT-M001 The Unique Mandate Reference)**

This data element is case insensitive. For example: Mandate Identification 123AAa45678, 123aaA45678, 123aaa45678 and 123AAA45678 shall be considered identical.

#### **1.6 Implementation of ISO 20022 XML rules**

This document should be read in conjunction with the ISO 20022 XML message standards.

<!-- page 11 -->

#### **1.7 Change-Over Date**

As from the change-over date, receiving PSPs may only receive messages, including the r-messages, in the new version.

**Note: As of 22 November 2026, only the use of structured and hybrid addresses will be allowed (i.e. the provision of unstructured addresses is no longer allowed as from this date). For further details, please see EPC Guidance Document “Provision of Addresses under the EPC Payment Schemes” [12].**

<!-- page 12 -->

### **2** **<u>MANDATORY PSP-TO-PSP MESSAGES</u>**

- **2.1 Inter-PSP Collection (DS-04)**

#### **2.1.1 Use of the FI to FI Customer Direct Debit (pacs.003.001.08)**

This message is used to transport the Direct Debit Collection instruction from the Creditor PSP to the Debtor PSP, directly or through intermediaries.

The message caters for bulk and single direct debit instructions.

**Note:** The use case is implied by the name of the message ‘pacs.003.001.08’ and ‘Local Instrument’ under ‘Payment Type Information’ set to “Core” (SEPA Direct Debit - Core).

<!-- page 13 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FICustomer Direct Debit V08|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FICustomer Direct Debit V08<br>Scope<br>The<br>FinancialInstitutionToFinancialInstitutionCustom<br>erDirectDebit message is sent by the creditor<br>agent to the debtor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system.<br>It is used to collect funds from a debtor account<br>for a creditor.<br>FIToFICstmrDrctDbt<br>FIToFICustomerDirectDebitV08|
|1.0|1..1|FITo FICustomer Direct Debit V08<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>|
||||**Type**|GroupHeader94|
|1.1|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn|
||||**Type**|Authorisation1Choice|
|1.4|0..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg<br>BatchBookingIndicator|

<!-- page 14 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.5|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|<br>Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|1.6|0..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_|
||||**TotalDigits**|18|
|1.7|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Total Interbank Settlement Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>_The fractional part has a maximum of two digits._<br>Total Interbank Settlement Amount<br>Total amount of money moved between the<br>instructing agent and the instructed agent.<br>TtlIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999999999.99_|
|1.8|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T051 The Settlement Date of the Collection._<br>**_s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt|
||||**Type**|ISODate|
|1.9|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Information<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>SttlmInf|
||||**Type**|SettlementInstruction8|
|1.10|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Settlement Information<br>+++Settlement Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Method<br>Method used to settle the (batch of) payment<br>instructions.<br>SttlmMtd<br>SettlementMethod2Code|
|1.11|0..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct<br>CashAccount38|
|1.12|0..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys<br>ClearingSystemIdentification3Choice|

<!-- page 15 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.13|0..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _‘Payment Type Information’ must be present_<br>_either in ‘Group Header’ or in ‘Direct Debit_<br>_Transaction Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||**Type**|PaymentTypeInformation27|
|1.14|0..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>|
||||**Type**|Priority2Code|
|1.15|0..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl|
||||**Type**|ClearingChannel2Code|
|1.16|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _Mandatory._<br>_Only one occurence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.|
||||**XML Tag**|SvcLvl|
||||<br>**Type**|ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|1.17|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_|
|||||_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|1.18|1..1|FITo FICustomer Direct Debit V08<br>+Group Header|**ISO Name**<br>**ISO Definition**|Proprietary<br>Specifies a pre-agreed service or level of service|
|||++Payment Type Information<br>+++Service Level<br>++++Proprietary|**XML Tag**<br>**Type**<br>**ISO Length**|between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
|1.19|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Length_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_1_<br>_.._ _35_<br>**_(s)_** _Mandatory._<br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm|
||1..1||**Type**<br>**XML Tag**|LocalInstrument2Choice<br>xs:choice|

<!-- page 16 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|
|1.20|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**_SEPA Rulebook_**<br>_AT-T001 The identification code of the Scheme._<br>**_SEPA Usage Rule(s)_** _Only "CORE" is allowed._<br>_The mixing of different Local Instrument values_<br>_is not allowed in the same message._<br>**ISO Name**<br>Code<br>**ISO Definition**<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalLocalInstrument1Code<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
||||**_SEPA Code Restrictions_**|
||||**_CORE_**<br>_SEPADirectDebitCore_<br>_Transaction is related to SEPAdirect debit -core._|
|1.21|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>Proprietary<br>**ISO Definition**<br>Specifies the local instrument, as a proprietary<br>code.<br>**XML Tag**<br>Prtry<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35|
|1.22|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Sequence Type|**_SEPA Length_**<br>_1_<br>_.._ _35_<br>**_SEPA Rulebook_**<br>_AT-M006 The Transaction / Sequence Type._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>_If ‘Amendment Indicator’ is "true", and ‘Original_<br>_Debtor Account’ is set to "SMNDA" (Same_<br>_Mandate with a New Debtor Account) , this_<br>_message element indicates either "FRST",_<br>_"RCUR", "FNAL" or "OOFF" (all four codes_<br>_allowed, no restrictions)._<br>**ISO Name**<br>Sequence Type<br>**ISO Definition**<br>Identifies the direct debit sequence, such as first,<br>recurrent, final or one-off.<br>**XML Tag**<br>SeqTp<br>**Type**<br>SequenceType3Code|
||||**_SEPA Code Restrictions_**|
||||**_FNAL_**<br>_Final_<br>_Final collection of a series of direct debit_<br>_instructions._|
||||**_FRST_**<br>_First_<br>_First collection of a series of direct debit_<br>_instructions._|
||||**_OOFF_**<br>_OneOff_<br>_Direct debit instruction where the debtor's_<br>_authorisation is used to initiate one single direct_<br>_debit transaction._|
||||**_RCUR_**<br>_Recurring_<br>_Direct debit instruction where the debtor's_<br>_authorisation is used for regular direct debit_<br>_transactions initiated by the creditor._|

<!-- page 17 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.23|0..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 The category purpose of the Collection._<br>**_(s)_** _Depending on the agreement between the_<br>_Creditor and the Creditor PSP, ‘Category_<br>_Purpose’ may be forwarded to the Debtor PSP._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp<br>CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|
|1.24|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|1.25|1..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.26|0..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.27|0..1|FITo FICustomer Direct Debit V08<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.0|1..n|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Direct Debit Transaction Information<br>Set of elements providing information specific to<br>the individual direct debit(s).<br>DrctDbtTxInf|
||||**Type**|DirectDebitTransactionInformation24|
|2.1|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Identification<br>Set of elements used to reference a payment<br>instruction.<br>PmtId<br>PaymentIdentification7|

<!-- page 18 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.2|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Identification<br>+++Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Instruction Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the instruction.<br>Usage: The instruction identification is a point to<br>point reference that can be used between the<br>instructing party and the instructed party to refer<br>to the individual instruction. It can be included in<br>several messages related to the instruction.<br>InstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.3|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Identification<br>+++End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>_AT-T015 The Creditor’s Reference of the Direct_<br>_Debit Transaction._<br>**_(s)_** _A customer reference that must be passed on in_<br>_the end-to-end payment chain. In the event that_<br>_no reference was given, "NOTPROVIDED" must_<br>_be used._<br>End To End Identification<br>Unique identification, as assigned by the<br>initiating party, to unambiguously identify the<br>transaction. This identification is passed on,<br>unchanged, throughout the entire end-to-end<br>chain.<br>Usage: The end-to-end identification can be used<br>for reconciliation or to link tasks relating to the<br>transaction. It can be included in several<br>messages related to the transaction.<br>Usage: In case there are technical limitations to<br>pass on multiple references, the end-to-end<br>identification must be passed on throughout the<br>entire end-to-end chain.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.4|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Identification<br>+++Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T055 The Creditor PSP’s reference of the_<br>_collection._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Creditor PSP and is unique over time._<br>Transaction Identification<br>Unique identification, as assigned by the first<br>instructing agent, to unambiguously identify the<br>transaction that is passed on, unchanged,<br>throughout the entire interbank chain.<br>Usage: The transaction identification can be used<br>for reconciliation, tracking or to link tasks<br>relating to the transaction on the interbank level.<br>Usage: The instructing agent has to make sure<br>that the transaction identification is unique for a<br>pre-agreed period.<br>TxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 19 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.5|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Identification<br>+++UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|2.6|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Identification<br>+++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|2.7|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _‘Payment Type Information’ must be present_<br>_either in ‘Group Header’ or in ‘Direct Debit_<br>_Transaction Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||**Type**|PaymentTypeInformation27|
|2.8|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty|
||||**Type**|Priority2Code|
|2.9|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl|
||||<br>**Type**|ClearingChannel2Code|
|2.10|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>_Only one occurence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||||<br>**Type**|ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|2.11|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_<br>_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|

<!-- page 20 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|
|2.12|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>Proprietary<br>**ISO Definition**<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>**XML Tag**<br>Prtry<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br> <br><br>|
|2.13|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Length_**<br>_1_<br>_.._ _35_<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Local Instrument<br>**ISO Definition**<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>**XML Tag**<br>LclInstrm<br>**Type**<br>LocalInstrument2Choice|
||1..1||**XML Tag**<br>xs:choice|
|2.14|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**_SEPA Rulebook_**<br>_AT-T001 The identification code of the Scheme._<br>**_SEPA Usage Rule(s)_** _Only "CORE" is allowed._<br>_The mixing of different Local Instrument values_<br>_is not allowed in the same message._<br>**ISO Name**<br>Code<br>**ISO Definition**<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalLocalInstrument1Code<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
||||**_SEPA Code Restrictions_**|
||||**_CORE_**<br>_SEPADirectDebitCore_<br>_Transaction is related to SEPAdirect debit -core._|
|2.15|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>Proprietary<br>**ISO Definition**<br>Specifies the local instrument, as a proprietary<br>code.<br>**XML Tag**<br>Prtry<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br> <br><br>|
|2.16|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Sequence Type|**_SEPA Length_**<br>_1_<br>_.._ _35_<br>**_SEPA Rulebook_**<br>_AT-M006 The Transaction / Sequence Type._<br>**_SEPA Usage Rule(s)_** _Mandatory_<br>_If ‘Amendment Indicator’ is "true", and ‘Original_<br>_Debtor Account’ is set to "SMNDA" (Same_<br>_Mandate with a New Debtor Account) , this_<br>_message element indicates either "FRST",_<br>_"RCUR", "FNAL" or "OOFF" (all four codes_<br>_allowed, no restrictions)._<br>**ISO Name**<br>Sequence Type<br>**ISO Definition**<br>Identifies the direct debit sequence, such as first,<br>t fil  ff|
||||recurren, na or one-o.<br>**XML Tag**<br>SeqTp<br>**Type**<br>SequenceType3Code|
||||**_SEPA Code Restrictions_**|
||||**_FNAL_**<br>_Final_<br>_Final collection of a series of direct debit_<br>_instructions_|
||||_._<br>**_FRST_**<br>_First_<br>_First collection of a series of direct debit_<br>_instructions._|
||||**_OOFF_**<br>_OneOff_<br>_Direct debit instruction where the debtor's_<br>_authorisation is used to initiate one single direct_<br>_debit transaction._|

<!-- page 21 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_RCUR_**|_Recurring_|
|||||_Direct debit instruction where the debtor's_<br>_authorisation is used for regular direct debit_<br>_transactions initiated by the creditor._|
|2.17|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T008 The category purpose of the Collection._<br>**_(s)_** _Depending on the agreement between the_<br>_Creditor and the Creditor PSP, ‘Category_<br>_Purpose’ May be forwarded to the Debtor PSP._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp|
||||**Type**|CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|
|2.18|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.19|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|2.20|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Interbank Settlement Amount|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>|<br>_AT-T002 The amount of the Collection in euro._<br>**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._|
||||**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br> <br>_2_<br>18|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|2.21|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|2.22|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.<br>SttlmPrty<br>Priority3Code|

<!-- page 22 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.23|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn<br>SettlementDateTimeIndication1|
|2.24|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Instructed Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Instructed Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>InstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18|
||||**_SEPA Inclusive_**|_0_|
|2.25|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Exchange Rate|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|**..**<br>Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_<br>11|
|2.26|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Charge Bearer|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _Only ‘SLEV’ is allowed._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>ChrgBr<br>ChargeBearerType1Code|
||||**_SEPA Code Restric_**|**_tions_**|
||||**_SLEV_**|_FollowinServiceLevel_|
|||||_g_<br>_Charges are to be applied following the rules_|
|||||<br>_agreed in the service level and/or scheme._|
|2.27|0..n|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Charges Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the payment<br>transaction.<br>ChrgsInf|
||||<br>**Type**|Charges7|
|2.28|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Requested Collection Date|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T013 The Due Date of the Collection._<br>**_s)_** _Mandatory._<br>Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|2.29|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _Mandatory._<br>Direct Debit Transaction<br>Provides information specific to the direct debit<br>mandate.<br>DrctDbtTx<br>DirectDebitTransaction10|

<!-- page 23 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.30|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_le(s)_** _Mandatory._<br>Mandate Related Information<br>Provides further details of the direct debit<br>mandate signed between the creditor and the<br>debtor.<br>MndtRltdInf<br>|
||||**Type**|MandateRelatedInformation14|
|2.31|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Mandate Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-M001 The unique Mandate reference._<br>**_le(s)_** _Mandatory._<br>Mandate Identification<br>Unique identification, as assigned by the creditor,<br>to unambiguously identify the mandate.<br>MndtId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.32|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Date Of Signature|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-M008 The Date of Signing of the Mandate._<br>**_le(s)_** _Mandatory._<br>Date Of Signature<br>Date on which the direct debit mandate has been<br>signed by the debtor.<br>DtOfSgntr<br>ISODate|
|2.33|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++AmendmentIndicator|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amendment Indicator<br>Indicator notifying whether the underlying<br>mandate is amended or not.<br>AmdmntInd<br>TrueFalseIndicator|
|2.34|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-M007 The Reason for amendment of the_<br>_Mandate._<br>_The reason from the Rulebook is indicated by_<br>_using the following message sub-elements:_<br>**_le(s)_** _Mandatory if ‘Amendment Indicator’ is "true"._<br>Amendment Information Details<br>List of mandate elements that have been<br>modified.<br>AmdmntInfDtls<br>|
||||**Type**|AmendmentInformationDetails13|
|2.35|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Mandate Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|_AT-M005 The unique Mandate reference as given_<br>_by the original Creditor who issued the Mandate._<br>**_le(s)_** _Mandatory if changes occur in ‘Mandate_<br>_Identification’, otherwise not to be used._<br>Original Mandate Identification<br>Unique identification, as assigned by the creditor,<br>to unambiguously identify the original mandate.<br>OrgnlMndtId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.36|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Creditor Scheme<br>Identification|**_g_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>**_le(s)_** _Mandatory if changes occur in ‘Creditor Scheme_<br>_Identification’ and or 'Name', otherwise not to be_<br>_used._<br>Original Creditor Scheme Identification<br>Original creditor scheme identification that has<br>been modified.<br>OrgnlCdtrSchmeId<br>PartyIdentification135|

<!-- page 24 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.37|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Creditor Scheme<br>Identification<br>++++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_Original AT-E001 The name of the Creditor._<br>**_e(s)_** _If present, the new name must be specified under_<br>_Creditor._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.38|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Creditor Scheme<br>Identification<br>++++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.39|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Creditor Scheme<br>Identification<br>++++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-M004 The identifier of the original Creditor_<br>_who issued the Mandate._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.40|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Creditor Scheme<br>Identification<br>++++++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|||+++++++Organisation Identification|||
|2.41|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Creditor Scheme<br>Identification<br>++++++Identification<br>+++++++PrivateIdentification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Private Identification is used to identify either an_<br>_organisation or a private person._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|
|2.42|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Creditor Scheme<br>Identification<br>++++++Identification<br>+++++++Private Identification<br>++++++++DateAndPlace Of Birth|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date And Place Of Birth<br>Date and place of birth of a person.<br>DtAndPlcOfBirth<br>DateAndPlaceOfBirth1|

<!-- page 25 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.43|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Creditor Scheme<br>Identification<br>++++++Identification<br>+++++++Private Identification<br>++++++++Other|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>**_e(s)_** _Mandatory._<br>_Only one occurrence of ‘Other’ is allowed, and_<br>_no other sub-elements are allowed._<br>_‘Identification’ must be used with an identifier_<br>_described in General Message Element_<br>_Specifications, Chapter 1.5.2._<br>_‘Proprietary’ under ‘Scheme Name’ must specify_<br>_"SEPA"._<br>Other<br>Unique identification of a person, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>GenericPersonIdentification1|
|2.44|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Creditor Scheme<br>Identification<br>++++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{22}|
|2.45|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Creditor Scheme<br>Identification<br>++++++ContactDetails|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|,<br>Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.46|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++OriginalCreditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creditor Agent<br>Original creditor agent that has been modified.<br>OrgnlCdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.47|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++OriginalCreditor AgentAccount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creditor Agent Account<br>Original creditor agent account that has been<br>modified.<br>OrgnlCdtrAgtAcct<br>CashAccount38|
|2.48|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Debtor<br>Original debtor that has been modified.<br>OrgnlDbtr<br>PartyIdentification135|
|2.49|0..1|<br>FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Debtor Account|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _To use ‘Identification’ under ‘Other’ under_<br>_‘Identification’ with code "SMNDA" (Same_<br>_Mandate with a New Debtor Account) to indicate_<br>_same mandate with new Debtor Account. Or_<br>_In case of an account change within the same_<br>_PSP, IBAN is allowed._<br>Original Debtor Account<br>Original debtor account that has been modified.<br>OrgnlDbtrAcct<br>CashAccount38|

<!-- page 26 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.50|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Debtor Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>**_(s)_** _Not to be used if element Original Debtor_<br>_Account is populated with "SMNDA" (Same_<br>_Mandate with a New Debtor Account)._<br>Original Debtor Agent<br>Original debtor agent that has been modified.<br>OrgnlDbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.51|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Debtor AgentAccount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Debtor Agent Account<br>Original debtor agent account that has been<br>modified.<br>OrgnlDbtrAgtAcct<br>CashAccount38|
|2.52|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original FinalCollection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Final Collection Date<br>Original final collection date that has been<br>modified.<br>OrgnlFnlColltnDt<br>ISODate|
|2.53|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Frequency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Frequency<br>Original frequency that has been modified.<br>OrgnlFrqcy<br>Frequency36Choice|
|2.54|0..1|<br>FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original Reason|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Reason<br>Original reason for the mandate to allow the user<br>to distinguish between different mandates for the<br>same creditor.<br>OrgnlRsn<br>MandateSetupReason1Choice|
|2.55|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Amendment Information Details<br>+++++Original TrackingDays|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Tracking Days<br>Original number of tracking days that has been<br>modified.<br>OrgnlTrckgDays<br>Exact2NumericText<br>[0-9]{2}|
|2.56|0..1|<br>FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Electronic Signature|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-M010 The placeholder for the electronic_<br>_signature data, if applicable._<br>_AT-M002 The type of Mandate (paper or e-_<br>_mandate)._<br>_AT-M013 The reference of the validation made_<br>_by the Debtor PSP (if present in DS-03)._<br>**_(s)_** _If the direct debit is based on an EPC electronic_<br>_mandate, this data element must contain AT-_<br>_M013 which is the reference to the Mandate_<br>_Acceptance Report made by the Debtor PSP._<br>_This data element is not to be used if the mandate_<br>_is a paper mandate._<br>Electronic Signature<br>Additional security provisions, such as a digital<br>signature, as provided by the debtor.<br>ElctrncSgntr<br>Max1025Text<br>1<br>**..** 1025<br>_1_<br>_1025_|
|2.57|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++First Collection Date|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>First Collection Date<br>Date of the first collection of a direct debit as per<br>the mandate.<br>FrstColltnDt<br>ISODate|

<!-- page 27 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.58|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++FinalCollection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Final Collection Date<br>Date of the final collection of a direct debit as per<br>the mandate.<br>FnlColltnDt<br>ISODate|
|2.59|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Frequency<br>Regularity with which direct debit instructions<br>are to be created and processed.<br>Frqcy<br>|
|||++++Frequency|**Type**|Frequency36Choice|
|2.60|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Reason|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Reason<br>Reason for the direct debit mandate to allow the<br>user to distinguish between different mandates for<br>the same creditor.<br>Rsn|
||||<br>**Type**|MandateSetupReason1Choice|
|2.61|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Mandate Related Information<br>++++Tracking Days|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tracking Days<br>Specifies the number of days the direct debit<br>instruction must be tracked.<br>TrckgDays<br>Exact2NumericText|
||||**Pattern**|[0-9]{2}|
|2.62|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Creditor Scheme Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|2.63|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Creditor Scheme Identification<br>++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140|
||||**_SEPA Length_**|_1_<br>_..140_|
|2.64|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Creditor Scheme Identification|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr|
|||++++Postal Address|**Type**|PostalAddress24|
|2.65|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Creditor Scheme Identification<br>++++Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E005 The identifier of the Creditor._<br>**_e(s)_** _Mandatory._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.66|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Creditor Scheme Identification<br>++++Identification<br>+++++Oranisation Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|2.67|1..1|g <br>FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Creditor Scheme Identification<br>++++Identification<br>+++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Private Identification is used to identify either an_<br>_organisation or a private person._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 28 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.68|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Creditor Scheme Identification<br>++++Identification<br>+++++Private Identification<br>++++++DateAndPlace Of Birth|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date And Place Of Birth<br>Date and place of birth of a person.<br>DtAndPlcOfBirth<br>DateAndPlaceOfBirth1|
|2.69|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Creditor Scheme Identification<br>++++Identification<br>+++++Private Identification<br>++++++Other|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>_Only one occurrence of ‘Other’ is allowed, and_<br>_no other sub-elements are allowed._<br>_‘Identification’ must be used with an identifier_<br>_described in General Message Element_<br>_Specifications, Chapter 1.5.2._<br>_‘Proprietary’ under ‘Scheme Name’ must specify_<br>_"SEPA"._<br>Other<br>Unique identification of a person, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>GenericPersonIdentification1|
|2.70|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Creditor Scheme Identification<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>|
||||**Pattern**|[A-Z]{2,2}|
|2.71|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Creditor Scheme Identification<br>++++ContactDetails|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.72|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Pre Notification Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Pre Notification Identification<br>Unique and unambiguous identification of the<br>pre-notification which is sent separately from the<br>direct debit instruction.<br>Usage: The direct debit pre-notification is used to<br>reconcile separately sent collection information<br>with the direct debit transaction information.<br>PreNtfctnId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.73|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Direct Debit Transaction<br>+++Pre Notification Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Pre Notification Date<br>Date on which the creditor notifies the debtor<br>about the amount and date on which the direct<br>debit instruction will be presented to the debtor's<br>agent.<br>PreNtfctnDt<br>ISODate|
|2.74|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>PartyIdentification135|

<!-- page 29 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.75|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-E001 The name of the Creditor._<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.76|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E004 The Address of the Creditor._<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.77|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.78|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.79|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.80|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 30 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.81|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.82|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Building Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|2.83|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Floor|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.84|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.85|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Room|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.86|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.87|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Town Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|_.._ <br>Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.88|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Town Location Name|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.89|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++District Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 31 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.90|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.91|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Country|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_.._ <br>Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|
|2.92|0..2|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70|
||||**_SEPA Length_**|_1_<br>_.._ _70_|
|2.93|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
|2.94|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{22}|
|2.95|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|,<br>Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
||||**Te**|Contact4|
|2.96|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor Account|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|_AT-C001 The account number (IBAN) of the_<br>_Creditor._<br>**_e(s)_** _Mandatory._<br>_Only IBAN is allowed._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>ChAt38|
|2.97|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor Agent|**ype**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|asccoun<br>_AT-C002 BIC code of the Creditor PSP (only to_<br>_be provided if the Creditor PSP explicitly_<br>_requests this BIC and this Creditor PSP is_<br>_located in a non-EEA SEPA country or territory)._<br>**_e(s)_** _Only 'BICFI' is allowed._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 32 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.98|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|<br>Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|2.99|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Creditor|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory if given by the Creditor in ‘pain.008’_<br>_and must be forwarded through the payment_<br>_chain up to the Debtor._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>PartyIdentification135|
|2.100|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Creditor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-E007 The name of the Creditor Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.101|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Creditor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.102|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Creditor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML T**|_AT-E010 The identification code of the Creditor_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**ag**<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.103|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Creditor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|2.104|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Creditor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|
|2.105|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 33 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.106|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.107|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Initiating Party<br>Party that initiates the payment.<br>Usage: This can be either the creditor or a party<br>that initiates the direct debit on behalf of the<br>creditor.<br>InitgPty<br>PartyIdentification135|
|2.108|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Instructing Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.109|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Instructed Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.110|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Intermediary Agent 1|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 1<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If more than one intermediary agent is<br>present, then IntermediaryAgent1 identifies the<br>agent between the DebtorAgent and the<br>IntermediaryAgent2.<br>IntrmyAgt1|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.111|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Intermediary Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 1Account<br>Unambiguous identification of the account of the<br>intermediary agent 1 at its servicing agent in the<br>payment chain.<br>IntrmyAgt1Acct|
||||**Type**|CashAccount38|
|2.112|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Intermediary Agent 2|**ISO Name**<br>**ISO Definition**|Intermediary Agent 2<br>Agent between the debtor's agent and the<br>creditor's agent.|
||||**XML Tag**|Usage: If more than two intermediary agents are<br>present, then IntermediaryAgent2 identifies the<br>agent between the IntermediaryAgent1 and the<br>IntermediaryAgent3.<br>IntrmyAgt2|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|2.113|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Intermediary Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 2Account<br>Unambiguous identification of the account of the<br>intermediary agent 2 at its servicing agent in the<br>payment chain.<br>IntrmyAgt2Acct<br>CashAccount38|

<!-- page 34 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.114|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Intermediary Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 3<br>Agent between the debtor agent and creditor<br>agent.<br>Usage: If IntermediaryAgent3 is present, then it<br>identifies the agent between the intermediary<br>agent 2 and the debtor agent.<br>IntrmyAgt3<br>BranchAndFinancialInstitutionIdentification6|
|2.115|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Intermediary Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 3Account<br>Unambiguous identification of the account of the<br>intermediary agent 3 at its servicing agent in the<br>payment chain.<br>IntrmyAgt3Acct<br>CashAccount38|
|2.116|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>PartyIdentification135|
|2.117|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P001 The name of the Debtor._<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>_In case of a mandate generated using data from a_<br>_payment card at the point of sale which results in_<br>_a direct debit to and from a payment account,_<br>_and where the name of the Debtor is not_<br>_available, the attribute “Name of the Debtor”_<br>_must be filled in with “/CDGM” (note: Card_<br>_Data Generated Mandate), followed by “/card_<br>_number”, “/sequence number” and “/expiry date_<br>_of the card” (note: this means that the_<br>_information parts are delimited by “/”) or, if_<br>_these data elements are not available, by any_<br>_other data element(s) that would uniquely_<br>_identify the Debtor to the Debtor PSP._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|

<!-- page 35 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.118|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P005 The Address of the Debtor._<br>**_(s)_** _'Postal Address' is optional but mandatory if_<br>_provided in DS-03 or when Creditor PSP or the_<br>_Debtor PSP is located in a non-EEA SEPA_<br>_country or territory._<br>_STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden. The use of ‘Country’ is_<br>_mandatory when either the Debtor Agent or_<br>_Creditor Agent is located in a non-EEA SEPA_<br>_country or territory._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.119|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.120|0..1|<br>FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_70_|
|2.121|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Sub Department|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_70_|
|2.122|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Street Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_..70_|
|2.123|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Building Number|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|

<!-- page 36 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.124|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Building Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.125|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.126|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.127|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Room|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.128|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.129|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Town Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.130|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Town Location Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.131|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.132|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 37 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.133|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|
|2.134|0..2|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.135|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P004 Debtor identification code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.136|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|2.137|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>|
||||**Type**|PersonIdentification13|
|2.138|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode|
||||**Pattern**|[A-Z]{22}|
|2.139|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|,<br>Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.140|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor Account|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The account number (IBAN) of the_<br>_Debtor._<br>**_e(s)_** _Only IBAN is allowed._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|

<!-- page 38 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.141|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 BIC code of the Debtor’s PSP (only to_<br>_be provided when the Creditor PSP explicitly_<br>_requests the BIC of the Debtor PSP whereby at_<br>_least one of the two PSPs is located in a non-_<br>_EEA SEPA country or territory)._<br>**_e(s)_** _Only 'BICFI' is allowed._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.142|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct|
||||**Type**|CashAccount38|
|2.143|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Debtor|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Mandatory if given by the Creditor in ‘pain.008’_<br>_and must be forwarded through the payment_<br>_chain up to the Debtor._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||<br>**Type**|PartyIdentification135|
|2.144|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P006 The name of the Debtor Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.145|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Debtor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.146|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Debtor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**|_AT-P007 The identification code of the Debtor_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.|
||||**XML Tag**|Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.147|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation Identification|<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML T**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OId|
||||**ag**<br>**Type**|rg<br>OrganisationIdentification29|
|2.148|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 39 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.149|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|<br>Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.150|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Ultimate Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.151|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the Collection._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers,<br>that is initiating party, (ultimate) debtor,<br>(ultimate) creditor to provide information<br>concerning the nature of the payment. Purpose is<br>a content element, which is not used for<br>processing by any of the agents involved in the<br>payment chain.<br>Purp<br>Purpose2Choice|
||1..1||**XML Tag**|xs:choice|
|2.152|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Purpose<br>+++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Underlying reason for the payment transaction, as<br>published in an external purpose code list.<br>Cd<br>ExternalPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.153|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Purpose<br>+++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.154|0..<br>10|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Regulatory Reporting|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Regulatory Reporting<br>Information needed due to regulatory and<br>statutory requirements.<br>RgltryRptg|
||||**Type**|RegulatoryReporting3|
|2.155|0..<br>10|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Related Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Related Remittance Information<br>Provides information related to the handling of<br>the remittance information by any of the agents in<br>the transaction processing chain.<br>RltdRmtInf<br>RemittanceLocation7|
|2.156|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T012 The Remittance Information sent by the_<br>_Creditor to the Debtor in the Collection._<br>**_(s)_** _Either ‘Structured’ or ‘Unstructured’ may be_<br>_present._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|

<!-- page 40 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.157|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Unstructured|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Only one occurrence of ‘Unstructured’ is_<br>_allowed._<br>_‘Unstructured’ may carry structured remittance_<br>_information, as agreed between the Creditor and_<br>_the Debtor._<br>_If the commercial trade name of the payee is_<br>_different from its legal name (AT-E001 The name_<br>_of the Creditor), then the commercial trade name_<br>_must be provided here. The location of where the_<br>_transaction took place (if different from AT-E004_<br>_The address of the Creditor) as well as the_<br>_transaction date and time can also be provided_<br>_here. Each piece of information must be followed_<br>_by a slash to clearly differentiate from the other_<br>_information included under this data element (a_<br>_special character other than a slash can be used_<br>_instead (e.g., “+”) in case the slash is used for_<br>_other purposes). [Example: The Shopping_<br>_Paradise/Boulevard des Marchands 123/2020-_<br>_12-24T11:37/Purchase Nr 1234567890AZ -_<br>_Merry Christmas.] For further information,_<br>_please refer to “EPC088-22 EPC Guidance_<br>_Document – Improve Transparency for Retail_<br>_Payment End-Users”._<br>Unstructured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in an<br>unstructured form.<br>Ustrd<br>Max140Text<br>1<br>**..** 140|
||||**_SEPA Length_**|_1_<br>_.._ _140_|
|2.158|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured|**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Only one occurrence of ‘Structured’ is allowed._<br>_‘Structured’ can be used, provided the tags and_<br>_the data within the ‘Structured’ element do not_<br>_exceed 140 characters in length._<br>Structured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in a<br>structured form.<br>Strd|
||||<br>**Type**|StructuredRemittanceInformation16|
|2.159|0..n|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Referred Document Information<br>Provides the identification and the content of the<br>referred document.<br>RfrdDocInf|
|||++++ReferredDocumentInformation|**Type**|ReferredDocumentInformation7|
|2.160|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured<br>++++ReferredDocumentAmount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Amount<br>Provides details on the amounts of the referred<br>document.<br>RfrdDocAmt<br>RemittanceAmount2|

<!-- page 41 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.161|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _When present, the Debtor PSP is not obliged to_<br>_validate the reference information._<br>_When used both ‘Type’ and ‘Reference’ must be_<br>_present._<br>Creditor Reference Information<br>Reference information provided by the creditor to<br>allow the identification of the underlying<br>documents.<br>CdtrRefInf<br>CreditorReferenceInformation2|
|2.162|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>Type<br>Specifies the type of creditor reference.<br>Tp<br>CreditorReferenceType2|
|2.163|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Code Or Proprietary<br>Coded or proprietary format creditor reference<br>type.<br>CdOrPrtry<br>CreditorReferenceType1Choice|
|||++++++Code Or Proprietary|||
||1..1||**XML Tag**|xs:choice|
|2.164|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary<br>+++++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restr_**|**_(s)_** _Only "SCOR" is allowed._<br>Code<br>Type of creditor reference, in a coded form.<br>Cd<br>DocumentType3Code<br>**_ictions_**|
||||**_SCOR_**|_StructuredCommunicationReference_<br>_Document is a structured communication_<br>_reference provided by the creditor to identify the_<br>|
|||||_referred transaction._|
|2.165|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary<br>+++++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Creditor reference type, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.166|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Issuer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Issuer<br>Entity that assigns the credit reference type.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 42 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.167|1..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>_If a 'Reference' contains a check digit, the_<br>_receiving PSP is not required to validate this._<br>_If the receiving PSP validates the check digit and_<br>_if this validation fails, the PSP may continue its_<br>_processing and send the transaction to the next_<br>_party in the chain._<br>_RF Creditor Reference may be used (ISO 11649)._<br>Reference<br>Unique reference, as assigned by the creditor, to<br>unambiguously refer to the payment transaction.<br>Usage: If available, the initiating party should<br>provide this reference in the structured remittance<br>information, to enable reconciliation by the<br>creditor upon receipt of the amount of money.<br>If the business context requires the use of a<br>creditor reference or a payment remit<br>identification, and only one identifier can be<br>passed through the end-to-end chain, the<br>creditor's reference or payment remittance<br>identification should be quoted in the end-to-end<br>transaction identification.<br>Ref<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.168|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured|**ISO Name**<br>**ISO Definition**|Invoicer<br>Identification of the organisation issuing the<br>invoice, when it is different from the creditor or<br>ultimate creditor.|
|||++++Invoicer|**XML Tag**|Invcr|
||||<br>**Type**|PartyIdentification135|
|2.169|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured<br>|**ISO Name**<br>**ISO Definition**<br>|Invoicee<br>Identification of the party to whom an invoice is<br>issued, when it is different from the debtor or<br>ultimate debtor.<br>|
|||++++Invoicee|**XML Tag**|Invcee|
||||<br>**Type**|PartyIdentification135|
|2.170|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Tax Remittance<br>Provides remittance information about a payment<br>made for tax-related purposes.<br>TaxRmt|
|||++++Tax Remittance|<br>**Type**|TaxInformation7|
|2.171|0..1|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Garnishment Remittance<br>Provides remittance information about a payment<br>for garnishment-related purposes.<br>GrnshmtRmt|
|||++++GarnishmentRemittance|<br>**Type**|Garnishment3|
|2.172|0..3|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Additional Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Remittance Information<br>Additional information, in free text form, to<br>complement the structured remittance<br>information.<br>AddtlRmtInf<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|

<!-- page 43 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.173|0..n|FITo FICustomer Direct Debit V08<br>+Direct Debit Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|3.0|0..n|FITo FICustomer Direct Debit V08<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 44 -->

#### **2.2 Inter-PSP Direct Debit Return/Refund of a Collection (DS-05)**

#### **2.2.1 Use of the Payment Return (pacs.004.001.09)**

The Payment Return is the message used to transport the direct debit return/refund instruction from the Debtor PSP to the Creditor PSP, directly or through intermediaries. If the ‘Return Originator’ contains a ‘Name’, this means that the message is being used as a Refund. If the ‘Return Originator’ contains a BIC, this means that the message is being used as a Return.

This message caters for Interchange Fees in the return of a collection.

This message caters for bulk and single direct debit return/refund instructions.

**Note** : Attribute AT-R001 ‘Type of “R” message’ is implied by the Message Name, ‘pacs.004.001.09’ and the ‘Original Message Name Identification’ must begin with ‘pacs.003’ (the addition of a variant number and version number is optional) and ‘Local Instrument’ under ‘Payment Type Information’ set to “Core” (SEPA Direct Debit - Core).

**Note** : Message elements under the ‘Original Transaction Reference’ sequence are based on DS-04 attributes.

**Note** : The mixing of different ‘Local Instrument’ values under ‘Original Transaction Reference’ is not allowed in the same message.

<!-- page 45 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Payment Return V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Return V09<br>Scope<br>The PaymentReturn message is sent by an agent<br>to the previous agent in the payment chain to<br>undo a payment previously settled.<br>PmtRtr<br>PaymentReturnV09|
|1.0|1..1|Payment Return V09<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader90|
|1.1|1..1|Payment Return V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Message Identification<br>Point to point reference, as assigned by the<br>instructing party and sent to the next party in the<br>chain, to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Payment Return V09<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|Payment Return V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn<br>Authorisation1Choice|
|1.4|0..1|Payment Return V09<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg|
||||**Type**|BatchBookingIndicator|
|1.5|1..1|Payment Return V09<br>+Group Header<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 46 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.6|0..1|Payment Return V09<br>+Group Header<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>|
||||**TotalDigits**|18|
|1.7|0..1|Payment Return V09<br>+Group Header<br>++Group Return|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Group Return<br>Indicates whether the return applies to the whole<br>group of transactions or to individual transactions<br>within the original group(s).<br>GrpRtr|
||||**Type**|TrueFalseIndicator|
|1.8|1..1|Payment Return V09<br>+Group Header<br>++Total Returned Interbank Settlement<br>Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rl_**|**_s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>_The fractional part has a maximum of two digits._|
||||**_ue(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Total Returned Interbank Settlement Amount<br>Total amount of money moved between the<br>instructing agent and the instructed agent in the<br>return message.<br>TtlRtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999999999.99_|
|1.9|1..1|Payment Return V09<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R005 The Settlement Date for the Return or_<br>_Refund Instruction_<br>**_s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt|
||||**Type**|ISODate|
|1.10|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Information<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>SttlmInf|
||||<br>**Type**|SettlementInstruction7|
|1.11|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Method|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_s)_** _Only "CLRG", "INGA" and "INDA" are allowed._<br>Settlement Method<br>Method used to settle the (batch of) payment<br>instructions.<br>SttlmMtd|
||||<br>**Type**<br>|SettlementMethod1Code<br>|
||||**_SEPA Code Restri_**|**_ctions_**|
||||**_CLRG_**|_ClearingSystem_|
|||||_Settlement is done through a payment clearing_<br>_system._|
||||**_INDA_**|_InstructedAgent_<br>_Settlement is done by the agent instructed to_<br>_execute a payment instruction._|
||||**_INGA_**|_InstructingAgent_<br>_Settlement is done by the agent instructing and_<br>_forwarding the payment to the next party in the_<br>_payment chain._|

<!-- page 47 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.12|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct<br>CashAccount38|
|1.13|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys|
||||<br>**Type**|ClearingSystemIdentification3Choice|
||1..1||**XML Tag**|xs:choice|
|1.14|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Code|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Infrastructure through which the payment<br>instruction is processed, as published in an<br>external clearing system identification code list.<br>Cd<br>ExternalCashClearingSystem1Code<br>1<br>**..** 3<br>_1_<br>_.._ _3_|
|1.15|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Clearing system identification in a proprietary<br>form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|1.16|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>Instructing Reimbursement Agent<br>Agent through which the instructing agent will<br>reimburse the instructed agent.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstgRmbrsmntAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.17|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructing reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstgRmbrsmntAgtAcct<br>CashAccount38|
|1.18|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Instructed Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If InstructedReimbursementAgent<br>contains a branch of the InstructedAgent, then the<br>party in InstructedAgent will claim<br>reimbursement from that branch/will be paid by<br>that branch.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstdRmbrsmntAgt<br>BrnhAndFinnilIntittinIdntifitin6|
|1.19|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent<br>Account|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|acacasuoecao<br>Instructed Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructed reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstdRmbrsmntAgtAcct<br>CashAccount38|

<!-- page 48 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.20|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Third Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If ThirdReimbursementAgent contains a<br>branch of the InstructedAgent, then the party in<br>InstructedAgent will claim reimbursement from<br>that branch/will be paid by that branch.<br>ThrdRmbrsmntAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|1.21|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct<br>CashAccount38|
|1.22|0..1|Payment Return V09<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.23|0..1|Payment Return V09<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.0|0..1|Payment Return V09<br>+Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Element ‘Original Group Information’ must be_<br>_present either here or under ‘+Transaction_<br>_Information’_<br>Original Group Information<br>Information concerning the original group of<br>transactions, to which the message refers.<br>OrgnlGrpInf<br>OriginalGroupHeader18|
|2.1|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Must begin with ‘pacs.003’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|2.3|0..1|Payment Return V09<br>+Original Group Information<br>++Original Creation Date Time|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 49 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.4|0..n|Payment Return V09<br>+Original Group Information<br>++Return Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Return Reason Information<br>Provides detailed information on the return<br>reason.<br>RtrRsnInf<br>PaymentReturnReason6|
|3.0|1..n|Payment Return V09<br>+Transaction Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transactions,<br>to which the return message refers.<br>TxInf|
||||**Type**|PaymentTransaction112|
|3.1|1..1|Payment Return V09<br>+Transaction Information<br>++Return Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-R003 Specific Reference of the PSP Initiating_<br>_the Return/Refund._<br>**_(s)_** _Mandatory._<br>Return Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the returned transaction.<br>Usage: The instructing party is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>RtrId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|3.2|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Element ‘Original Group Information’ must be_<br>_present either here or in '+Original Group_<br>_Information’._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>|
||||**Type**|OriginalGroupInformation29|
|3.3|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|3.4|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Must begin with ‘pacs.003’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.5|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 50 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.6|0..1|Payment Return V09<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.7|1..1|Payment Return V09<br>+Transaction Information<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T015 The Creditor’s Reference of the Direct_<br>_Debit Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.8|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T055 The Creditor PSP’s reference of the_<br>_Collection._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Creditor PSP and is unique over time._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.9|0..1|Payment Return V09<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.10|0..1|Payment Return V09<br>+Transaction Information<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 51 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.11|1..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the Collection in euro._<br>**_(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.12|0..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Original Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the OriginalInterbankSettlementDate is<br>the interbank settlement date of the original<br>instruction return message, and not of the return<br>message.<br>OrgnlIntrBkSttlmDt|
||||**Type**|ISODate|
|3.13|1..1|Payment Return V09<br>+Transaction Information<br>++Returned Interbank Settlement Amount|**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>|**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_Element is equal to the sum of ‘Original_<br>_Interbank Settlement Amount’, 'Compensation_<br>_Amount' and ‘Amount’ in ‘Charges Information’._<br>_The fractional part has a maximum of two digits._<br>Returned Interbank Settlement Amount<br>Amount of money to be moved between the<br>instructing agent and the instructed agent in the<br>returned instruction.<br>RtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br> <br>_2_<br>18<br><br>|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|3.14|0..1|Payment Return V09<br>+Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the InterbankSettlementDate is the<br>interbank settlement date of the return message,<br>and not of the original instruction.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 52 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.15|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.<br>Usage: the SettlementPriority is the settlement<br>priority of the return message, and not of the<br>original instruction.<br>SttlmPrty<br>Priority3Code|
|3.16|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn<br>|
||||**Type**|SettlementDateTimeIndication1|
|3.17|0..1|Payment Return V09<br>+Transaction Information<br>++Returned Instructed Amount|**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_(s)_** _Only allowed in the case an Interchange Fee is_<br>_included, i.e., ‘Amount’ under ‘Charges_<br>_Information’ is used._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Returned Instructed Amount<br>Amount of money to be moved between the<br>debtor and the creditor, before deduction of<br>charges, in the returned transaction.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>RtrdInstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.18|0..1|Payment Return V09<br>+Transaction Information<br>++Exchange Rate|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_<br>11|
|3.19|0..1|Payment Return V09<br>+Transaction Information<br>++Compensation Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-R006 The Refund compensation recovered by_<br>_the Debtor PSP from the Creditor PSP._<br>**_(s)_** _‘Compensation Amount’ only applies to refunds,_<br>_which is indicated by the presence of ‘Name’ in_<br>_‘Return Originator’._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Compensation Amount<br>Amount of money asked or paid as compensation<br>for the processing of the instruction.<br>CompstnAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 53 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.20|0..1|Payment Return V09<br>+Transaction Information<br>++Charge Bearer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restr_**|**_(s)_** _Only "SLEV" is allowed._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>Usage: The ChargeBearer applies to the return<br>message, not to the original instruction.<br>ChrgBr<br>ChargeBearerType1Code<br>**_ictions_**|
||||**_SLEV_**|_FollowingServiceLevel_<br>_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|3.21|0..1|Payment Return V09<br>+Transaction Information<br>++Charges Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only one occurrence is allowed._<br>Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the processing of<br>the return transaction.<br>ChrgsInf<br>Charges7|
|3.22|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**|_AT-R007 The amount of the Interchange Fee._<br>**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._|
||||**ISO Name**<br>**ISO Definition**|Amount<br>Transaction charges to be paid by the charge<br>bearer.|
||||**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|Amt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_|
||||<br>**TotalDigits**|<br>18|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|3.23|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Agent<br>Agent that takes the transaction charges or to<br>which the transaction charges are due.<br>Agt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.24|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Financial Institution Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D002 BIC code of the Debtor PSP._<br>**_(s)_** _Only 'BICFI' is allowed._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId|
||||<br>**Type**|FinancialInstitutionIdentification18|
|3.25|0..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId<br>BranchData3|

<!-- page 54 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.26|0..1|Payment Return V09<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by the clearing<br>system, to unambiguously identify the return<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.27|0..1|Payment Return V09<br>+Transaction Information<br>++Instructing Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>InstgAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.28|0..1|Payment Return V09<br>+Transaction Information<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.29|0..1|Payment Return V09<br>+Transaction Information<br>++Return Chain|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Return Chain<br>Provides all parties (agents and non-agents)<br>involved in a return transaction.<br>RtrChain|
||||<br>**Type**|TransactionParties7|
|3.30|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _Mandatory._<br>_Only one occurrence of ‘Return Reason_<br>_Information’ is allowed._<br>Return Reason Information<br>Provides detailed information on the return<br>reason|
||||**XML Tag**|.<br>RtrRsnInf|
||||<br>**Type**|PaymentReturnReason6|
|3.31|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_AT-R002 Identification of the type of party_<br>_initiating the Return/Refund._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP_<br>_originating the return (including the refusal_<br>_returned after settlement) or to 'Name' to identify_<br>_the Debtor in case of refunds._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the return.|
||||**XML Tag**<br>**T**|Orgtr<br>PtIdtifiti135|
|3.32|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason|**ype**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Tpe**|aryencaon<br>_AT-R004 The reason code for non-acceptance._<br>**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the return.<br>Rsn<br>ReturnReason5Choice|
||1..1||**y**<br>**XML Tag**|xs:choice|

<!-- page 55 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.33|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_See Message Element Specifications below._<br>Code<br>Reason for the return, as published in an external<br>reason code list.<br>Cd<br>ExternalReturnReason1Code<br>1<br>**..** 4<br>_1_<br>_..4_|
|3.34|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Proprietary|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Proprietary<br>Reason for the return, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.35|0..n|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Additional Information<br>Further details on the return reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _105_|
|3.36|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|_An exact copy of all attributes of the received_<br>_DS-04 which is being returned._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriinalTransactionReference28|
|3.37|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|g<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.38|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.39|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the Collection._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.40|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T013 Due date of the Collection._<br>Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|

<!-- page 56 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.41|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.42|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Scheme Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E005 The identifier of the Creditor._<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.43|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.44|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T001 The identification code of the Scheme._<br>_AT-M006 The transaction / Sequence Type._<br>_AT-T008 The category purpose of the Collection._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||**Type**|PaymentTypeInformation27|
|3.45|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>|
||||**Type**|PaymentMethod4Code|
|3.46|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-M001 The unique Mandate reference._<br>_AT-M010 The placeholder for the electronic_<br>_signature, if applicable._<br>_AT-M002 The type of Mandate (paper, e-_<br>_Mandate)._<br>_AT-M004 The identifier of the original Creditor_<br>_who issued the Mandate._<br>_AT-M005 The unique Mandate reference as given_<br>_by the original Creditor who issued the Mandate._<br>_AT-M007 The reason for amendment of the_<br>_Mandate._<br>_AT-M008 The Date of Signing of the Mandate._<br>_AT-M013 The reference of the validation made_<br>_by the Debtor PSP (if present in DS-03)._<br>Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.47|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T012 The Remittance Information sent by the_<br>_Creditor to the Debtor in the Collection._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|

<!-- page 57 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.48|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P006 The name of the Debtor Reference_<br>_Party._<br>_AT-P007 The identification code of the Debtor_<br>_Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||**Type**|Party40Choice|
|3.49|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P001 The name of the Debtor._<br>_AT-P004 Debtor Identification Code._<br>_AT-P005 The address of the Debtor._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||<br>**Type**|Party40Choice|
|3.50|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The account number (IBAN) of the_<br>_Debtor._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|3.51|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D002 BIC code of the Debtor PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|3.52|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct|
||||**Type**|CashAccount38|
|3.53|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 BIC code of the Creditor PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.54|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||<br>**Te**|CashAccount38|
|3.55|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 The name of the Creditor._<br>_AT-E004 The address of the Creditor._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|

<!-- page 58 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Direct Debit Return of a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.56|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The account number (IBAN) of the_<br>_Creditor._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|3.57|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Creditor Reference_<br>_Party._<br>_AT-E010 The identification code of the Creditor_<br>_Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|3.58|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the Collection._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.59|0..n|Payment Return V09<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|Payment Return V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 59 -->

#### **2.2.2 Message Element Specifications**

The reasons for an inter-PSP **Return** specified in the Rulebook are mapped to the ISO codes as follows:

|**ISO**<br>**Code**|**ISO Name**|**SEPA Reason as specified in the**<br>**Rulebook**|
|---|---|---|
|AC01|IncorrectAccountNumber|Account identifier incorrect (i.e. invalid<br>IBAN)|
|AC04|ClosedAccountNumber|Account closed|
|AC06|BlockedAccount|Account blocked<br>Account blocked for direct debit by the<br>Debtor|
|AG01|TransactionForbidden|Direct debit forbidden on this account for<br>regulatory reasons|
|AG02|InvalidBankOperationCode|Operation code/transaction<br>code/sequence type incorrect, invalid file<br>format<br>_Usage Rule_: To be used to indicate an<br>incorrect<br>‘operation<br>code/transaction<br>code/sequence type’|
|AM04|InsufficientFunds|Insufficient funds|
|AM05|Duplication|Duplicate collection|
|BE05|UnrecognisedInitiatingParty|Identifier of the Creditor incorrect|
|MD01|NoMandate|No valid Mandate|
|MD07|EndCustomerDeceased|Debtor deceased|
|MS02|NotSpecifiedReasonCustomer<br>Generated|Refusal by the Debtor|
|MS03|NotSpecifiedReasonAgentGenerated|Reason not specified|
|RC01|BankIdentifierIncorrect|PSP identifier incorrect (i.e. invalid BIC)|
|RR01|MissingDebtorAccountOrIdentification|Regulatory Reason|
|RR02|MissingDebtorNameOrAddress|Regulatory Reason|
|RR03|MissingCreditorNameOrAddress|Regulatory Reason|
|RR04|RegulatoryReason|Regulatory Reason|
|SL01|SpecificServiceOfferedByDebtorAgent|Due to specific service offered by the<br>Debtor PSP.|

<!-- page 60 -->

The reasons for an inter-PSP **Refund** specified in the Rulebook are mapped to the ISO codes as follows:

|**ISO Code**|**ISO Name**|**SEPA Reason as specified in the**<br>**Rulebook**|
|---|---|---|
|MD01|NoMandate|Unauthorised transaction|
|MD06|RefundRequestByEndCustomer|Disputed authorised transaction|

<!-- page 61 -->

#### **2.3 Inter-PSP Direct Debit Reject Dataset (DS-05)**

#### **2.3.1 Use of the FI to FI Payment Status Report (pacs.002.001.10)**

When the code “RJCT” (Rejected) is used in ‘Status Reason’ the message transports the Direct Debit Rejection instruction between PSPs, directly or through intermediaries.

The message caters for bulk and single reject instructions.

**Note** : Attribute AT-R001 ‘Type of “R” message’ in DS-05 is implied by the ‘Message Name’, ‘pacs.002.001.10’, the ‘Original Message Name Identification’ must begin with ‘pacs.003’ (the addition of a variant number and version number is optional), ‘Local Instrument’ under ‘Payment Type Information’ in ‘Original Transaction Reference’ set to “Core” (SEPA Direct Debit - Core)  and ‘Status’ set to “RJCT”.

**Note** : Attribute AT-R005 ‘The Settlement Date for the Return or Refund instruction (DS-05) or the Reversal (DS-07)’ is not applicable.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-04 attributes.

<!-- page 62 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**|Document|
||||**Type**|Document|
||1..1|FITo FIPayment Status Report V10|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FIPayment Status Report V10<br>Scope<br>The FIToFIPaymentStatusReport message is sent<br>by an instructed agent to the previous party in the<br>payment chain. It is used to inform this party<br>about the positive or negative status of an<br>instruction (either single or file). It is also used to<br>report on a pending instruction.<br>FIToFIPmtStsRpt<br>FIToFIPaymentStatusReportV10|
|1.0|1..1|FITo FIPayment Status Report V10<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the status report<br>message.<br>GrpHdr<br>GroupHeader91|
|1.1|1..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Message Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-R003 Specific reference of the PSP initiating_<br>_the Reject._<br>Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt|
||||<br>**Te**|BranchAndFinancialInstitutionIdentification6|
|1.4|0..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Instructed Agent|**yp**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Original Group Information And Status<br>Original group information concerning the group<br>of transactions, to which the status report<br>message refers to.<br>OrgnlGrpInfAndSts<br>OriginalGroupHeader17|

<!-- page 63 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Message Name Identification|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_s)_** _Must begin with ‘pacs.003’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|2.4|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original message.<br>OrgnlNbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|2.5|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>|Original Control Sum<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>_17_<br>|
||||**TotalDigits**|18|
|2.6|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Group Status|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R001 Type of "R" Message._<br>**_s)_** _Only "RJCT" and "PART" are allowed._<br>Group Status<br>Specifies the status of a group of transactions.<br>GrpSts<br>ExternalPaymentGroupStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restri_**|**_ctions_**|
||||**_PART_**|_PartiallyAccepted_<br>_A number of transactions have been accepted,_<br>_whereas another number of transactions have not_<br>_yet achieved 'accepted' status._|
||||**_RJCT_**|_Rejected_<br>_Payment initiation or individual transaction_<br>_included in the payment initiation has been_<br>_rejected._|

<!-- page 64 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.7|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only one occurrence of ‘Status Reason_<br>_Information’ is allowed._<br>_‘Status Reason Information’ must be present_<br>_either in ‘Original Group Information and_<br>_Status’ or in ‘Transaction Information and_<br>_Status’._<br>Status Reason Information<br>Provides detailed information on the status<br>reason.<br>StsRsnInf<br>StatusReasonInformation12|
|2.8|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R002 Identification of the type of party_<br>_initiating the Reject._<br>**_e(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_originating the status or ‘Name’ to indicate the_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Orgtr|
||||**Type**|PartyIdentification135|
|2.9|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R004 The reason code for non-acceptance._<br>**_e(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.<br>Rsn|
||||<br>**Type**|StatusReason6Choice|
||1..1||**XML Tag**|xs:choice|
|2.10|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_See Message Element Specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4|
||||**_SEPA Length_**|_1_<br>_.._ _4_|
|2.11|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|2.12|0..n|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Additional Information|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|<br>Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_105_|
|2.13|0..n|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Number Of Transactions Per Status|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Number Of Transactions Per Status<br>Detailed information on the number of<br>transactions for each identical transaction status.<br>NbOfTxsPerSts<br>NumberOfTransactionsPerStatus5|
|3.0|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Transaction Information And Status<br>Information concerning the original transactions,<br>to which the status report message refers.<br>TxInfAndSts<br>PaymentTransaction110|

<!-- page 65 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.1|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R003 Specific reference of the PSP initiating_<br>_the Reject._<br>**_le(s)_** _Mandatory._<br>Status Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the reported status.<br>Usage: The instructing party is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>StsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.2|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|3.3|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Instruction Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|3.4|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|<br>_AT-T015 The Creditor’s Reference of the Direct_<br>_Debit Transaction._<br>**_le(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.5|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Identification|**_g_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|_.._ <br>_AT-T055 The Creditor PSP’s reference of the_<br>_Collection._<br>**_le(s)_** _Mandatory._<br>_Must contain a reference that is unique over time._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.6|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original UETR|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_.._ <br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|

<!-- page 66 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.7|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Transaction Status|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-R001 Type of "R" message._<br>**_e(s)_** _Only "RJCT" is allowed._<br>Transaction Status<br>Specifies the status of a transaction, in a coded<br>form.<br>TxSts<br>ExternalPaymentTransactionStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_RJCT_**|_Rejected_<br>_Payment instruction has been rejected._|
|3.8|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only one occurrence is allowed._<br>_‘Status Reason Information’ must be present_<br>_either in ‘Original Group Information and_<br>_Status’ or in ‘Transaction Information and_<br>_Status’._<br>Status Reason Information<br>Provides detailed information on the status<br>reason.<br>StsRsnInf<br>StatusReasonInformation12|
|3.9|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-R002 Identification of the type of party_<br>_initiating the Reject._<br>**_e(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_originating the status or ‘Name’ to indicate the_<br>_Debtor or CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Orgtr<br>|
||||**Type**|PartyIdentification135|
|3.10|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R004 The reason code for non-acceptance._<br>**_e(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.<br>Rsn|
||||**Type**|StatusReason6Choice|
||1..1||**XML Tag**|xs:choice|
|3.11|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_See Message Element Specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4<br>_1_<br>_..4_|
|3.12|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Proprietary|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 67 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.13|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|3.14|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Charges Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only one occurrence is allowed._<br>Charges Information<br>Provides information on the charges related to the<br>processing of the rejection of the instruction.<br>Usage: This is passed on for information<br>purposes only. Settlement of the charges will be<br>done separately.<br>ChrgsInf<br>Charges7|
|3.15|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Charges Information<br>+++Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**|_AT-R007 The amount of the Interchange Fee._<br>**_e(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Amount<br>Transaction charges to be paid by the charge<br>bearer.|
||||**XML Tag**<br>**Type**<br>**_SEPA FractDigit_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Amt<br>ActiveOrHistoricCurrencyAndAmount<br>**_s_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.16|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Charges Information<br>+++Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Agent<br>Agent that takes the transaction charges or to<br>which the transaction charges are due.<br>Agt<br>BranchAndFinancialInstitutionIdentification6|
|3.17|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Charges Information<br>+++Agent<br>++++Financial Institution Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D002 BIC code of the Debtor PSP._<br>**_e(s)_** _Only 'BICFI' is allowed._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId|
||||**Type**|FinancialInstitutionIdentification18|
|3.18|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Charges Information<br>+++Agent<br>++++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId<br>BranchData3|

<!-- page 68 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.19|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Acceptance Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime|
|3.20|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Effective Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Effective Interbank Settlement Date<br>Date and time at which a transaction is completed<br>and cleared, that is, payment is effected.<br>FctvIntrBkSttlmDt<br>DateAndDateTime2Choice|
|3.21|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Account Servicer Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Account Servicer Reference<br>Unique reference, as assigned by the account<br>servicing institution, to unambiguously identify<br>the instruction.<br>AcctSvcrRef<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.22|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|3.23|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Instructing Agent|<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|<br>**_e(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).|
||||**XML Tag**<br>**Type**|Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.24|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Instructed Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.25|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of the received_<br>_DS-04 which is being rejected._<br>**_e(s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|

<!-- page 69 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.26|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the Collection in euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>**_ts_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.27|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.28|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the Collection._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.29|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Requested Collection Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T013 The Due Date of the Collection._<br>Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|3.30|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.31|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Scheme Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E005 The identifier of the Creditor._<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.32|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.33|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 The identification code of the Scheme._<br>_AT-M006 The transaction / Sequence Type._<br>_AT-T008 The category purpose of the Collection._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|

<!-- page 70 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.34|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.35|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Mandate Related Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-M001 The unique Mandate reference._<br>_AT-M010 The placeholder for the electronic_<br>_signature, if applicable._<br>_AT-M002 The type of Mandate (paper, e-_<br>_Mandate)._<br>_AT-M004 The identifier of the original Creditor_<br>_who issued the Mandate._<br>_AT-M005 The unique Mandate reference as given_<br>_by the original Creditor who issued the Mandate._<br>_AT-M007 The reason for amendment of the_<br>_Mandate._<br>_AT-M008 The Date of Signing of the Mandate._<br>_AT-M013 The reference of the validation made_<br>_by the Debtor PSP (if present in DS-03)._<br>Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf|
||||**Type**|MandateRelatedInformation14|
|3.36|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T012 The Remittance Information sent by the_<br>_Creditor to the Debtor in the Collection._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.37|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|_AT-P006 The name of the Debtor Reference_<br>_Party._<br>_AT-P007 The identification code of the Debtor_<br>_Reference Party._<br>**_le(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>P40Chi|
|3.38|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor|**ype**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|artyoce<br>_AT-P001 The name of the Debtor._<br>_AT-P005 The address of the Debtor._<br>_AT-P004 Debtor Identification Code._<br>**_le(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.39|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The account number (IBAN) of the_<br>_Debtor._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|

<!-- page 71 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.40|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 BIC code of the Debtor PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.41|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct|
||||**Type**|CashAccount38|
|3.42|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 BIC code of the Creditor PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|3.43|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|3.44|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 The name of the Creditor._<br>_AT-E004 The address of the Creditor._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|3.45|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The account number (IBAN) of the_<br>_Creditor._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|3.46|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Tpe**|_AT-E007 The name of the Creditor Reference_<br>_Party._<br>_AT-E010 The identification code of the Creditor_<br>_Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Part40Choice|
|3.47|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Purpose|**y**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>_AT-T007 The purpose of the Collection._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|

<!-- page 72 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.48|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|FITo FIPayment Status Report V10<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 73 -->

#### **2.3.2 Message Element Specifications**

The reasons for an inter-PSP **Reject** specified in the Rulebook are mapped to the ISO codes as follows:

|**ISO**<br>**Code**|**ISO Name**|**SEPA Reason as specified in the**<br>**Rulebook**|
|---|---|---|
|AC01|IncorrectAccountNumber|Account identifier incorrect (i.e. invalid<br>IBAN)|
|AC04|ClosedAccountNumber|Account closed|
|AC06|BlockedAccount|Account blocked<br>Account blocked for direct debit by the<br>Debtor|
|AG01|TransactionForbidden|Direct debit forbidden on this account<br>for regulatory reasons|
|AG02|InvalidBankOperationCode|Operation code/transaction<br>code/sequence type incorrect, invalid<br>file format<br>_Usage Rule_: To be used to indicate an<br>incorrect ‘operation code/transaction<br>code/sequence type’|
|AM04|InsufficientFunds|Insufficient funds|
|AM05|Duplication|Duplicate collection|
|BE05|UnrecognisedInitiatingParty|Identifier of the Creditor Incorrect|
|ED05|SettlementFailed|Settlement of the Collection failed|
|FF01|InvalidFileFormat|Operation/transaction code incorrect,<br>invalid file format<br>_Usage Rule_: To be used to indicate an<br>invalid file format.|
|MD01|NoMandate|No valid Mandate|
|MD02|MissingMandatoryInfomationInMandate|Mandate data missing or incorrect|
|MD07|EndCustomerDeceased|Debtor deceased|
|MS02|NotSpecifiedReasonCustomerGenerated|Refusal by the Debtor|
|MS03|NotSpecifiedReasonAgentGenerated|Reason not specified|
|RC01|BankIdentifierIncorrect|PSP identifier incorrect (i.e. invalid<br>BIC)|
|RR01|MissingDebtorAccountOrIdentification|Regulatory Reason|
|RR02|MissingDebtorNameOrAddress|Regulatory Reason|
|RR03|MissingCreditorNameOrAddress|Regulatory Reason|
|RR04|RegulatoryReason|Regulatory Reason|

<!-- page 74 -->

|**ISO**<br>**Code**|**ISO Name**|**SEPA Reason as specified in the**<br>**Rulebook**|
|---|---|---|
|SL01|SpecificServiceOfferedByDebtorAgent|Due to specific Service offered by the<br>Debtor PSP.|
|DNOR|DebtorBankIsNotRegistered|Debtor PSP is not registered under this<br>BIC in the CSM|
|CNOR|CreditorBankIsNotRegistered|Creditor PSP is not registered under<br>this BIC in the CSM|

<!-- page 75 -->

#### **2.4 Inter-PSP Reversal Instruction for a Collection (DS-07)**

#### **2.4.1 Use of the Payment Reversal (pacs.007.001.09)**

The message is used to transport the Inter-PSP Reversal Instruction for a Collection sent by the Creditor PSP to the Debtor PSP, directly or through intermediaries.

The message caters for bulk and single reversal instructions.

**Note** : Attribute AT-R001 ‘Type of “R” message’ in DS-07 is implied by the ‘Message Name’, ‘pacs.007.001.09’, the ‘Original Message Name Identification, must begin with ‘pacs.003’ (the addition of a variant number and version number is optional) and ‘Local Instrument’ under ‘Payment Type Information’ in ‘Original Transaction Reference’ set to “Core” (SEPA Direct Debit - Core).

**Note** : Attribute AT-R002 ‘Identification of the type of party initiating the “R” message’ is indicated by the combination of the Reversal ‘Originator’ with the Reversal ‘Reason’.

**Note** : ‘Original’ message elements are based on DS-04 attributes.

<!-- page 76 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FIPayment Reversal V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FIPayment Reversal V09<br>Scope<br>The<br>FinancialInstitutionToFinancialInstitutionPayme<br>ntReversal message is sent by an agent to the next<br>party in the payment chain. It is used to reverse a<br>payment previously executed.<br>FIToFIPmtRvsl<br>FIToFIPaymentReversalV09|
|1.0|1..1|FITo FIPayment Reversal V09<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader89|
|1.1|1..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|FITo FIPayment Reversal V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn<br>Authorisation1Choice|
|1.4|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg<br>BthBkiIdit|
|1.5|1..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Number Of Transactions|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|acoongncaor<br>Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 77 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|
|1.6|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Control Sum|**ISO Name**<br>Control Sum<br>**ISO Definition**<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>**XML Tag**<br>CtrlSum<br>**Type**<br>DecimalNumber<br>**_SEPA FractDigits_**<br>_17_<br>**TotalDigits**<br>18|
|1.7|1..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Group Reversal|**_SEPA Usage Rule(s)_** _Mandatory._<br>_Only "false" is allowed._<br>**ISO Name**<br>Group Reversal<br>**ISO Definition**<br>Indicates whether the reversal applies to the<br>whole group of transactions or to individual<br>transactions within the original group.<br>**XML Tag**<br>GrpRvsl<br>|
||||**Type**<br>TrueFalseIndicator|
|1.8|1..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Total Reversed Interbank Settlement<br>Amount|**_SEPA Rulebook_**<br>_AT-R042 The amount of the Reversal in euro._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>**_SEPA Format_**<br>_The fractional part has a maximum of two digits._<br>**_Rule(s)_**<br>**ISO Name**<br>Total Reversed Interbank Settlement Amount<br>**ISO Definition**<br>Total amount of money moved between the<br>instructing agent and the instructed agent in the<br>reversal message.<br>**XML Tag**<br>TtlRvsdIntrBkSttlmAmt<br>**Type**<br>ActiveCurrencyAndAmount<br>**_SEPA FractDiits_**<br>_2_|
||||**_g_**<br><br>**TotalDigits**<br>18<br>**_SEPA Inclusive_**<br>_001_<br>_99999999999999999_|
|1.9|1..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Interbank Settlement Date|<br>_._<br>**..** _._<br>**_SEPA Rulebook_**<br>_AT-R005 The Settlement Date for the Reversal._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Interbank Settlement Date<br>**ISO Definition**<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>**XML Tag**<br>IntrBkSttlmDt|
||||**Type**<br>ISODate|
|1.10|1..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information|**ISO Name**<br>Settlement Information<br>**ISO Definition**<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>**XML Tag**<br>SttlmInf|
||||<br>**Te**<br>SettlementInstruction7|
|1.11|1..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Sl Mhd|**yp**<br><br>**_SEPA Rulebook_**<br>_Only "CLRG", "INGA" and "INDA" are allowed._<br>**ISO Name**<br>Settlement Method<br>**ISO Definition**<br>Method used to settle the (batch of) payment<br>ii|
|||ettement eto|nstructons.<br>**XML Tag**<br>SttlmMtd<br><br>|
||||**Type**<br>SettlementMethod1Code<br>**_SEPA Code Restrictions_**|
||||**_CLRG_**<br>_ClearingSystem_|
||||_Settlement is done through a payment clearing_<br>_sstem_|
||||_y._<br>**_INDA_**<br>_InstructedAgent_<br>_Settlement is done by the agent instructed to_<br>_execute a payment instruction._|
||||**_INGA_**<br>_InstructingAgent_<br>_Settlement is done by the agent instructing and_<br>_forwarding thepayment to the nextparty in the_|

<!-- page 78 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
||||**_SEPA Code Restr_**|**_ictions_**|
|||||_payment chain._<br>|
|1.12|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct<br>|
||||**Type**|CashAccount38|
|1.13|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys<br>ClearingSystemIdentification3Choice|
||1..1||**XML Tag**|xs:choice|
|1.14|1..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Infrastructure through which the payment<br>instruction is processed, as published in an<br>external clearing system identification code list.<br>Cd<br>ExternalCashClearingSystem1Code<br>1<br>**..** 3<br>_1_<br>_.._ _3_|
|1.15|1..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Proprietary<br>Clearing system identification in a proprietary<br>form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.16|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Reimbursement Agent<br>Agent through which the instructing agent will<br>reimburse the instructed agent.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstgRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.17|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructing reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstgRmbrsmntAgtAcct<br>CashAccount38|
|1.18|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If InstructedReimbursementAgent<br>contains a branch of the InstructedAgent, then the<br>party in InstructedAgent will claim<br>reimbursement from that branch/will be paid by<br>that branch.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstdRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 79 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.19|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructed reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstdRmbrsmntAgtAcct<br>CashAccount38|
|1.20|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Third Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If ThirdReimbursementAgent contains a<br>branch of the InstructedAgent, then the party in<br>InstructedAgent will claim reimbursement from<br>that branch/will be paid by that branch.<br>ThrdRmbrsmntAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.21|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct|
||||**Type**|CashAccount38|
|1.22|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).|
||||**XML Tag**|Usage: The instructing agent is the party sending<br>the reversal message and not the party that sent<br>the original instruction that is being reversed.<br>InstgAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.23|0..1|FITo FIPayment Reversal V09<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the reversal message and not the party that<br>received the original instruction that is being<br>reversed.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..1|FITo FIPayment Reversal V09<br>+Original Group Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Original Group Information<br>Information concerning the original group of<br>transactions, to which the message refers.<br>OrgnlGrpInf|
||||**Type**|OriginalGroupHeader16|
|2.1|1..1|FITo FIPayment Reversal V09<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 80 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.2|1..1|FITo FIPayment Reversal V09<br>+Original Group Information<br>++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|**_e(s)_** _Must begin with ‘pacs.003’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.3|0..1|FITo FIPayment Reversal V09<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|2.4|0..1|FITo FIPayment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_e(s)_** _‘Reversal Reason Information’ must be present_<br>_either in ‘Original Group Information’ or_<br>_‘Transaction Information’._<br>_‘Reversal Reason Information’ is to be used to_<br>_indicate reversal reason of one or more_<br>_individual transactions._<br>_Only one occurrence of ‘Reversal Reason_<br>_Information’ is allowed._<br>Reversal Reason Information<br>Provides detailed information on the reversal<br>reason.<br>RvslRsnInf<br>|
||||**Type**|PaymentReversalReason9|
|2.5|1..1|FITo FIPayment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R002 Identification of the type of party_<br>_initiating the Reversal._<br>**_e(s)_** _Mandatory if ‘Reversal Reason Information’ is_<br>_used at this level._<br>_Limited to 'AnyBIC' (for the Creditor PSP) or_<br>_'Name' (for the Creditor)._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the reversal.<br>Orgtr|
||||**Type**|PartyIdentification135|
|2.6|1..1|FITo FIPayment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Ta**|_AT-R041 The Reversal reason code._<br>**_e(s)_** _Mandatory if ‘Reversal Reason Information’ is_<br>_used at this level._<br>Reason<br>Specifies the reason for the reversal.<br>Rsn|
||||**g**<br>**Type**|ReversalReason4Choice|
||1..1||**XML Tag**|xs:choice|
|2.7|1..1|FITo FIPayment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information<br>+++Reason<br>++++Code|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Only "AM05", "MS02" and "MS03" are allowed._<br>Code<br>Reason for the reversal, as published in an<br>external reason code list.<br>Cd<br>ExternalReversalReason1Code<br>1<br>**..** 4|
||||**_SEPA Length_**|_1_<br>_.._ _4_|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_AM05_**|_Duplication_|
|||||_Duplication_|
||||**_MS02_**|_NotSpecifiedReasonCustomerGenerated_|
|||||_Reason has not been specified by end customer_|
||||**_MS03_**|_NotSpecifiedReasonAgentGenerated_<br>_Reason has not been specified by agent._|

<!-- page 81 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.8|1..1|FITo FIPayment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Proprietary<br>Reason for the reversal, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.9|0..n|FITo FIPayment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Information<br>Further details on the reversal reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|3.0|1..n|FITo FIPayment Reversal V09<br>+Transaction Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory_<br>Transaction Information<br>Information concerning the original transactions,<br>to which the reversal message refers.<br>TxInf|
||||**Type**|PamentTransaction111|
|3.1|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Reversal Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|y<br>_AT-R043 The specific reference of the Creditor_<br>_PSP for the Reversal._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Creditor PSP._<br>Reversal Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the reversed transaction.<br>Usage: The instructing party is the party sending<br>the reversal message and not the party that sent<br>the original instruction that is being reversed.<br>RvslId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|3.2|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Group Information|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>|
||||**Type**|OriginalGroupInformation29|
|3.3|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|3.4|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-T015 The Creditor’s Reference of the Direct_<br>_Debit Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 82 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.5|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T055 The Creditor PSP's reference of the_<br>_Collection._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Creditor PSP and is unique over time._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|3.6|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original UETR|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|<br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.7|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.8|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The amount of the Collection in euro._<br>**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..**_999999999.99_|
|3.9|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Reversed Interbank Settlement Amount|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|<br>_AT-R042 The amount of the Reversal in euro._<br>**_(s)_** _‘Reversed Interbank Settlement Amount must be_<br>_the same as the amount of the Collection (AT-_<br>_T002) plus any charges._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Reversed Interbank Settlement Amount<br>Amount of money to be moved between the<br>instructing agent and the instructed agent in the<br>reversed instruction.<br>RvsdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 83 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.10|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: The InterbankSettlementDate is the<br>interbank settlement date of the reversal message,<br>and not of the original instruction.<br>IntrBkSttlmDt<br>|
||||**Type**|ISODate|
|3.11|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.|
||||**XML Tag**|Usage: the SettlementPriority is the settlement<br>priority of the reversal message, and not of the<br>original instruction.<br>SttlmPrty|
||||**Type**|Priority3Code|
|3.12|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn<br>|
||||**Type**|SettlementDateTimeIndication1|
|3.13|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Reversed Instructed Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_s)_** _Only allowed in the case an Interchange Fee is_<br>_included, i.e., ‘Amount’ under ‘Charges_<br>_Information’ is used._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Reversed Instructed Amount<br>Amount of money to be moved between the<br>debtor and the creditor, before deduction of<br>charges, in the reversed transaction.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>RvsdInstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_001_<br>_99999999999_|
|3.14|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Exchange Rate|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|_._<br>**..** _._<br>Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_<br>11|

<!-- page 84 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|
|3.15|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Compensation Amount|<br>**ISO Name**<br>Compensation Amount<br>**ISO Definition**<br>Amount of money asked or paid as compensation<br>for the processing of the instruction.<br>**XML Tag**<br>CompstnAmt<br>**Type**<br>ActiveOrHistoricCurrencyAndAmount<br>**_SEPA FractDigits_**<br>_5_<br>**TotalDigits**<br>18<br>**_SEPA Inclusive_**<br>_0_<br>**..**|
|3.16|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Charge Bearer|**_SEPA Usage Rule(s)_** _Only "SLEV" is allowed._<br>**ISO Name**<br>Charge Bearer<br>**ISO Definition**<br>Specifies if the creditor and/or debtor will bear<br>the charges associated with the processing of the<br>payment transaction.|
||||Usage: The ChargeBearer applies to the reversal<br>message, not to the original instruction.<br>**XML Tag**<br>ChrgBr<br>**Type**<br>ChargeBearerType1Code<br>**_SEPA Code Restrictions_**|
||||**_SLEV_**<br>_FollowingServiceLevel_<br>_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|3.17|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Charges Information|**_SEPA Usage Rule(s)_** _Only one occurrence is allowed._<br>**ISO Name**<br>Charges Information<br>**ISO Definition**<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the processing of<br>the reversal transaction.<br>**XML Tag**<br>ChrgsInf|
||||**Type**<br>Charges7|
|3.18|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Charges Information<br>+++Amount|**_SEPA Rulebook_**<br>_AT-R007 The amount of the Interchange Fee._<br>**_SEPA Usage Rule(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>**_SEPA Format_**<br>_The fractional part has a maximum of two digits._<br>**_Rule(s)_**<br>**ISO Name**<br>Amount<br>**ISO Definition**<br>Transaction charges to be paid by the charge<br>bearer.<br>**XML Tag**<br>Amt<br>**Type**<br>ActiveOrHistoricCurrencyAndAmount<br>**_SEPA FractDigits_**<br>_2_<br>**TotalDigits**<br>18<br>**_SEPA Inclusive_**<br>_0.01_<br>**..** _999999999.99_|
|3.19|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Charges Information<br>+++Agent|**ISO Name**<br>Agent<br>**ISO Definition**<br>Agent that takes the transaction charges or to<br>which the transaction charges are due.<br>**XML Tag**<br>Agt<br>**Type**<br>BranchAndFinancialInstitutionIdentification6|
|3.20|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Financial Institution Identification|**_SEPA Rulebook_**<br>_AT-D002 BIC code of the Debtor PSP._<br>**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Financial Institution Identification<br>**ISO Definition**<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>**XML Tag**<br>FinInstnId<br>**Type**<br>FinancialInstitutionIdentification18|

<!-- page 85 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.21|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId<br>BranchData3|
|3.22|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Instructing Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the reversal message and not the party that sent<br>the original instruction that is being reversed.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.23|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the reversal message and not the party that<br>received the original instruction that is being<br>reversed.<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.24|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Reversal Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _‘Reversal Reason Information’ must be present_<br>_either in ‘Original Group Information’ or_<br>_‘Transaction Information’._<br>_‘Reversal Reason Information’ is to be used to_<br>_indicate a reversal reason of the individual_<br>_transaction._<br>_Only one occurrence of ‘Reversal Reason_<br>_Information’ is allowed._<br>Reversal Reason Information<br>Provides detailed information on the reversal<br>reason.<br>RvslRsnInf<br>PaymentReversalReason9|
|3.25|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Reversal Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|_AT-R002 Identification of the type of party_<br>_initiating the Reversal._<br>**_(s)_** _Mandatory if ‘Reversal Reason Information’ is_<br>_used at this level._<br>_Limited to 'AnyBIC' (for the Creditor PSP) or_<br>_'Name' (for the Creditor)._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the reversal.<br>Orgtr<br>PIdifii135|
|3.26|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Reversal Reason Information<br>+++Reason|**ype**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|artyentcaton<br>_AT-R041 The Reversal reason code._<br>**_(s)_** _Mandatory if ‘Reversal Reason Information’ is_<br>_used at this level._<br>Reason<br>Specifies the reason for the reversal.<br>Rsn<br>RrlRn4Chi|
||1..1||**ype**<br>**XML Tag**|evesaeasooce<br>xs:choice|

<!-- page 86 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.27|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Reversal Reason Information<br>+++Reason<br>++++Code|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_s)_** _Only "AM05", "MS02" and "MS03" are allowed._<br>Code<br>Reason for the reversal, as published in an<br>external reason code list.<br>Cd<br>ExternalReversalReason1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restric_**<br>**_AM05_**|**_tions_**<br>_Duplication_<br>_Duplication_|
||||**_MS02_**<br>**_MS03_**|_NotSpecifiedReasonCustomerGenerated_<br>_Reason has not been specified by end customer_<br>_NotSpecifiedReasonAgentGenerated_<br>_Reason has not been specified by agent._|
|3.28|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Reversal Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the reversal, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.29|0..n|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Reversal Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Additional Information<br>Further details on the reversal reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105|
||||**_SEPA Length_**|_1_<br>_..105_|
|3.30|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>_An exact copy of all attributes of the received_<br>_DS-04 being reversed._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.31|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.32|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AtT4Chi|
|3.33|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**ype**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|mounypeoce<br>_AT-T051 The Settlement Date of the Collection._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 87 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.34|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T013 The Due Date of the Collection._<br>Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|3.35|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.36|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Scheme Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E005 The identifier of the Creditor._<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.37|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>|
||||**Type**|SettlementInstruction7|
|3.38|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T001 The identification code of the Scheme._<br>_AT-M006 The Transaction / Sequence Type._<br>_AT-T008 The category purpose of the Collection._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation27|
|3.39|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd|
||||**Type**|PaymentMethod4Code|
|3.40|1..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-M001 The unique Mandate reference._<br>_AT-M010 The placeholder for the electronic_<br>_signature, if applicable._<br>_AT-M002 The type of Mandate (paper, e-_<br>_Mandate)._<br>_AT-M004 The identifier of the original Creditor_<br>_who issued the Mandate._<br>_AT-M005 The unique Mandate reference as given_<br>_by the original Creditor who issued the Mandate._<br>_AT-M007 The reason for amendment of the_<br>_Mandate._<br>_AT-M008 The Date of Signing of the Mandate._<br>_AT-M013 The reference of the validation made_<br>_by the Debtor PSP (if present in DS-03)._<br>Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|

<!-- page 88 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.41|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T012 The remittance Information sent by the_<br>_Creditor to the Debtor in the Collection._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.42|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Debtor Reference_<br>_Party._<br>_AT-P007 The identification code of the Debtor_<br>_Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|3.43|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Ta**|_AT-P001 The name of the Debtor._<br>_AT-P005 The address of the Debtor._<br>_AT-P004 Debtor identification code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||**g**<br>**Type**|Party40Choice|
|3.44|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The account number (IBAN) of the_<br>_Debtor._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||<br>**Te**|CashAccount38|
|3.45|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Ta**|_AT-D002 BIC code of the Debtor PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAt|
||||**g**<br>**Type**|g<br>BranchAndFinancialInstitutionIdentification6|
|3.46|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct|
||||**Te**|CashAccount38|
|3.47|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 BIC code of the Creditor PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.48|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>CashAccount38|

<!-- page 89 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.49|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E001 The name of the Creditor._<br>_AT-E004 The address of the Creditor._<br>**_(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>|
||||**Type**|Party40Choice|
|3.50|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C001 The account number (IBAN) of the_<br>_Creditor._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||**Type**|CashAccount38|
|3.51|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E007 The name of the Creditor Reference_<br>_Party._<br>_AT-E010 The identification code of the Creditor_<br>_Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr|
||||**Type**|Party40Choice|
|3.52|0..1|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T007 The purpose of the Collection._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>|
||||**Type**|Purpose2Choice|
|3.53|0..n|FITo FIPayment Reversal V09<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData|
||||**Type**|SupplementaryData1|
|4.0|0..n|FITo FIPayment Reversal V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 90 -->

- **3** **<u>LIST OF CHANGES IN THE SDD CORE INTER-PSP IMPLEMENTATION GUIDELINES RELATIVE TO 2023 V1.1</u>**

**_Note: This list is for informational purposes only. The changes included in the body of the document are the ones in effect._**

#### **SYMBOLS USED**

1. Column one contains the identification number of the Change

2. Column two contains the reference(s) to the relevant Index Number

3. Column three contains the reference(s) to the relevant section or message element (including full path)

4. Column four contains a description of the change

5. Column five contains the type of change:

   - TYPO:  Typing and layout errors

   - CLAR:  Clarification of the text

   - CHAN:  Change in or further alignment with the Rulebook content

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
|1.||0.1 References|Inclusion of the following references:<br>-<br>EPC153-22 EPC Guidance Document: Provision of<br>Addresses under the EPC Payment Schemes<br>-<br>EPC088-22 EPC Guidance Document – Improve<br>Transparency for Retail Payment End-Users|CHAN|
|2.||1.7 Change over date|Inclusion of note: As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed<br>(i.e. the provision of unstructured addresses is no<br>longer allowed as from this date). For further details,<br>please see EPC Guidance Document “Provision of<br>Addresses under the EPC Payment Schemes”.|CHAN|
|**2.1 In**|**ter-P**|**SP Collection (DS-04)**|||

<!-- page 91 -->

|3.|2.76|FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction<br>Information<br>++Creditor<br>+++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory. At<br>least one occurrence of ‘Address line’ is mandatory.<br>UNSTRUCTURED: (As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed -<br>based on available information at the moment of<br>publication): At least one occurrence of ‘Address line’ is<br>mandatory. ‘Postal Address’ sub-elements other than<br>‘Address Line’ and ‘Country’ are forbidden.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed.~~<br>~~If 'Address Line' is not used, then at least 'Town Name'~~<br>~~and 'Country' must be used.~~|CHAN|
|---|---|---|---|---|
|4.|2.92|FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction<br>Information<br>++Creditor<br>+++Postal Address<br>++++Address Line|SEPA Usage Rule updated as follows:<br>“Up to two occurrences are allowed.”<br>~~Only two occurrences are allowed. If ‘Address Line’ is~~<br>~~used, then ‘Postal Address’ sub-elements other than~~<br>~~‘Country’ are forbidden. A combination of ‘Address Line’~~<br>~~and 'Country’ is allowed.~~|CHAN|
||2.97|FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction|Inclusion of further clarification in line with rulebook<br>(see bold text):|CLAR|
|5.||Information<br>++Creditor Agent|“AT-C002 BIC code of the Creditor PSP**(only to be**<br>**provided if the Creditor PSP explicitly requests**<br>**this BIC and this Creditor PSP is located in a non-**<br>**EEA SEPA country or territory)**.”||
|6.|2.99|FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction<br>Information<br>++Ultimate Creditor|Update of SEPA Usage Rule (see bold text):<br>“Mandatory if given by the Creditor in<br>‘pain.008**~~.001.08’~~**and must be forwarded through the<br>payment chain up to the Debtor.”|CLAR|
|7.|2.118|FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction<br>Information<br>++Debtor<br>+++Postal Address|Correction typo in SEPA Usage Rule (see bold text):<br>“'Postal Address' is optional but mandatory if provided<br>in DS-0**~~32~~**or when Creditor PSP or the Debtor PSP is<br>located in a non-EEA SEPA country or territory”|TYPO|

<!-- page 92 -->

|8.|2.118|FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction<br>Information<br>++Debtor<br>+++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory. At<br>least one occurrence of ‘Address line’ is mandatory.<br>UNSTRUCTURED: (As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed -<br>based on available information at the moment of<br>publication): At least one occurrence of ‘Address line’ is<br>mandatory. ‘Postal Address’ sub-elements other than<br>‘Address Line’ and ‘Country’ are forbidden. The use of<br>‘Country’ is mandatory when either the Debtor Agent or<br>Creditor Agent is located in a non-EEA SEPA country or<br>territory.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed it~~<br>~~is recommended when either the Debtor Agent or~~<br>~~Creditor Agent is a non-EEA SEPA PSP. If 'Address Line'~~<br>~~is not used, then at least 'Town Name' and 'Country'~~<br>~~must be used.~~|CHAN|
|---|---|---|---|---|
|9.|2.134|FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction<br>Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|SEPA Usage Rule updated as follows:<br>“Up to two occurrences are allowed.”<br>~~Only two occurrences are allowed. If ‘Address Line’ is~~<br>~~used, then ‘Postal Address’ sub-elements other than~~<br>~~‘Country’ are forbidden. A combination of ‘Address Line’~~<br>~~and 'Country’ is allowed; it is recommended when~~<br>~~either Debtor Agent or Creditor Agent is a non-EEA~~<br>~~SEPA PSP.~~|CHAN|
|10.|2.136|FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction<br>Information<br>++Debtor<br>+++Identification<br>++++Organisation Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of ‘Other’<br>is allowed.”|CHAN|
||2.141|<br>FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction|Inclusion of further clarification in line with rulebook<br>(see bold text):|CLAR|
|11.||Information<br>++Debtor Agent|“AT-D002 BIC code of the Debtor’s PSP**(only to be**<br>**provided when the Creditor PSP explicitly**<br>**requests the BIC of the Debtor PSP whereby at**<br>**least one of the two PSPs is located in a non-EEA**<br>**SEPA country or territory).”**||
|12.|2.143|FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction<br>Information<br>++Ultimate Debtor|Update of SEPA Usage Rule (see bold text):<br>“Mandatory if given by the Creditor in<br>‘pain.008**~~.001.08’~~**and must be forwarded through the<br>payment chain up to the Debtor.”|CLAR|
|13.|2.147|FITo FICustomer Direct Debit<br>V08<br>+Direct Debit Transaction<br>Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of ‘Other’<br>is allowed.”|CHAN|

<!-- page 93 -->

|**2.2**<br>14.|**Inter-P**|**SP Direct Debit Return/Re**<br>2.2.1|**fund of a Collection (DS-05)**<br>Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘Type of “R” message’ is implied by<br>the Message Name, ‘pacs.004.001.09’ and the ‘Original<br>Message Name Identification’**must begin with**<br>**‘pacs.003’ (the addition of a variant number and**<br>**version number is optional)****~~set to~~**<br>**~~‘pacs.003.001.08’~~** and ‘Local Instrument’ under<br>‘Payment Type Information’ set to “Core” (SEPA Direct<br>Debit - Core).|CHAN|
|---|---|---|---|---|
|15. <br>**2.3**|2.2<br>3.4<br>**Inter-P**|Payment Return V09<br>+Original Group Information<br>++Original Message Name<br>Identification<br>Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Name<br>Identification<br>**SP Direct Debit Reject Dat**<br>|SEPA Usage Rule updated as follows:<br>~~“Only pacs.003.001.08 is allowed~~. Must begin with<br>‘pacs.003’. The addition of a variant number and<br>version number is optional.”<br>**aset (DS-05)**|CHAN|
|16.||2.3.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘Type of “R” message’ in DS-05 is<br>implied by the ‘Message Name’, ‘pacs.002.001.10’, the<br>‘Original Message Name Identification’**must begin**<br>**with ‘pacs.003’ (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.003.001.08’~~**~~,~~‘Local Instrument’ under ‘Payment<br>Type Information’ in ‘Original Transaction Reference’<br>set to “Core” (SEPA Direct Debit - Core)  and ‘Status’<br>set to “RJCT”.|CHAN|
|17.|2.2|FITo FIPayment Status Report<br>V10<br>+Original Group Information<br>And Status<br>++Original Message Name|SEPA Usage Rule updated as follows:<br>~~“Only pacs.003.001.08 is allowed~~. Must begin with<br>‘pacs.003’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.4**|**Inter-P**|Identification<br>**SP Reversal Instruction fo**<br>|<br>**r a Collection (DS-07)**||
|18.||2.4.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘Type of “R” message’ in DS-07 is<br>implied by the ‘Message Name’, ‘pacs.007.001.09’, the<br>‘Original Message Name Identification,**must begin**<br>**with ‘pacs.003’ (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.003.001.08’~~**~~a~~nd ‘Local Instrument’ under<br>‘Payment Type Information’ in ‘Original Transaction<br>Reference’ set to “Core” (SEPA Direct Debit - Core).”|CHAN|
|19.|2.2|FITo FIPayment Reversal V09<br>+Original Group Information<br>++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.003.001.08 is allowed.~~Must begin with<br>‘pacs.003’. The addition of a variant number and<br>version number is optional.”|CHAN|
