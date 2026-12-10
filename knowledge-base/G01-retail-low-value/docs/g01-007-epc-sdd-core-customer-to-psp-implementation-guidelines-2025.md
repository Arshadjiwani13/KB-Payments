---
document_id: g01-007
title: EPC — SDD Core Customer-to-PSP Implementation Guidelines (2025 v1.0)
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
source_url: https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC130-08%20SDD%20Core%20C2PSP%20IG%202025%20V1.0.pdf
format: pdf
page_count: 80
retrieved: '2026-12-10'
retrieval_status: OK
sha256: d656c77ad888abc37de56019544525dfb394dc356bf02661e6bde335b1e0eb34
converter: pymupdf4llm/2.0
tags:
- epc
- eu
- g01
- iso20022
- specification
---

# EPC — SDD Core Customer-to-PSP Implementation Guidelines (2025 v1.0)

> **Publisher:** European Payments Council · **Jurisdiction:** EU · **Type:** specification · **Tier:** 1A · **Status:** in-force · **Date:** 2025-10-05  
> **Source:** <https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC130-08%20SDD%20Core%20C2PSP%20IG%202025%20V1.0.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 80 · **Original:** [g01-007-epc-sdd-core-customer-to-psp-implementation-guidelines-2025.pdf](../originals/g01-007-epc-sdd-core-customer-to-psp-implementation-guidelines-2025.pdf)  
> ISO 20022 (2019) pain.008 collection file and pain.002 status report usage rules for SDD Core; bulk/batch booking fields

---

<!-- page 1 -->

**Published on 30 September 2026**

## **<u>Important update</u>**

**The EPC has decided to delay the end date for the unstructured address format, from 15 November 2026 (initially 22 November 2026) to a future still to be defined date. The new end date will be determined in due course based on market and payment industry developments.**

**Accordingly, the EPC will continue to support unstructured addresses beyond the previously announced deadline, and any reference to the 22 November 2026 deadline in this document should be disregarded.**

**SEPA Direct Debit Core Scheme Customer-to-PSP Implementation Guidelines EPC130-08 / 2025 Version 1.0 / Date issued: 28 November 2024 / Date effective: 5 October 2025 Public**

## **Abstract**

This document sets out the rules for implementing Version 1.1 of the 2025 SEPA Direct Debit Core Scheme Rulebook based on the 2019 message version of the ISO 20022 standard.

<!-- page 2 -->

# **TABLE OF CONTENTS**

|**0**<br>**DOCUMENT INFORMATION  … 2**|
|---|
|0.1 REFERENCES … 2|
|0.2 CHANGEHISTORY … 2|
|0.3 PURPOSE OFDOCUMENT … 3|
|**1**<br>**INTRODUCTION  … 4**|
|1.1 COVERAGE OF THESEPA CUSTOMER-TO-PSP IMPLEMENTATIONGUIDELINES … 4|
|1.2 USE OF THESEGUIDELINES BY THE INSTRUCTING AND INSTRUCTED PARTIES … 6|
|1.3 NOTATIONCONVENTIONS … 6|
|1.4 CHARACTERSET … 8|
|1.5 GENERALMESSAGEELEMENTSPECIFICATIONS … 8|
|_1.5.1_<br>_BIC  … 8_|
|_1.5.2_<br>_Identifier of the Creditor (AT-E005)  … 9_|
|_1.5.3_<br>_Mandate Identification (AT-M001 The Unique Mandate Reference)  … 9_|
|1.6 IMPLEMENTATION OFISO 20022 XMLRULES … 10|
|1.7 CHANGEOVERDATE … 10|
|**2**<br>**MANDATORY CUSTOMER-TO-PSP AND PSP-TO-CUSTOMER MESSAGES  … 11**|
|2.1 CUSTOMER-TO-PSP DIRECTDEBITCOLLECTIONDATASET(DS-03)  … 11|
|_2.1.1_<br>_Use of Customer Direct Debit Initiation (pain.008.001.08)  … 11_|
|2.2 CUSTOMER-TO-PSP REVERSALINSTRUCTION FOR ACOLLECTION(BASED ONDS-07ANDDS-03) .<br> … 48|
|_2.2.1_<br>_Use of the Customer-to-PSP Payment Reversal (pain.007.001.09)  … 48_|
|_2.2.2_<br>_Message Element Specifications  … 61_|
|2.3 PSP-TO-CUSTOMERDIRECTDEBITREJECTDATASET(BASED ONDS-05)  … 62|
|_2.3.1_<br>_Use of the Payment Status Report (pain.002.001.10)  … 62_|
|_2.3.2_<br>_Message Element Specifications  … 74_|
|**3**<br>**LIST OF CHANGES IN THE SDD CORE C2PSP IMPLEMENTATION GUIDELINES -**<br>**RELATIVE TO 2023 V1.1  … 76**|

<!-- page 3 -->

## **0** **<u>DOCUMENT INFORMATION</u>**

## **0.1 References**

This section lists relevant documents of interest.

||**Document Number**|**Title**|**Issued by:**|
|---|---|---|---|
|[1]|EPC016-06|SEPA Direct Debit Core Scheme Rulebook<br>2025 Version 1.1|EPC|
|[2]|-|ISO 20022 XML Direct Debits and Related<br>messages:<br>•<br>Initiation<br>•<br>Clearing and Settlement<br>Note: The 2025 IGs are based on the 2019<br>message version of ISO 20022.|ISO 20022|
|[3]|ISO 3166|Country Codes|ISO|
|[4]|ISO 4217|Currency Code List|ISO|
|[5]|ISO 9362|Business Identifier Codes (BIC)|ISO|
|[6]|ISO 13616|IBAN: International Bank Account Number|ISO<sup>1</sup>|
|[7]|ISO/IEC 7064|Information technology - Security techniques<br>- Check character systems|ISO|
|[8]|EPC002-09|SEPA Core Direct Debit Scheme E-Mandate<br>Service Implementation Guidelines|EPC|
|[9]|ISO 11649|Structured creditor reference to remittance<br>information|ISO|
|[10]|EPC217-08|SEPA Requirements for an Extended<br>Character Set|EPC|
|[11]|EPC230-15|Clarification Paper on the Use of Slashes in<br>References, Identifications and Identifiers|EPC|
|[12]|EPC153-22|EPC Guidance Document: Provision of<br>Addresses under the EPC Payment Schemes|EPC|
|[13]|EPC088-22|EPC Guidance Document – Improve<br>Transparency for Retail Payment End-Users|EPC|

## **0.2 Change History**

|**Issue number**|**Dated**|**Reason for revision**|
|---|---|---|
|V3.2|2009|EPC Plenary approval December 2008|
|V3.3|20090402|EPC Plenary approval March 2009|

> 1 See also <u>https://www.swift.com/standards/data-standards/iban-international-bank-accountnumber</u>

<!-- page 4 -->

|V3.4|20091101|EPC Plenary approval October 2009|
|---|---|---|
|V4.0|20091101|EPC Plenary approval October 2009|
|V5.0|20101101|EPC Plenary approval September 2010|
|V6.0|20111117|EPC Plenary approval September 2011|
|V7.0|20121130|EPC Plenary approval September 2012|
|V8.0|20141125|EPC Plenary approval October 2014|
|V9.0|20150126|EPC Plenary approval December 2014|
|2017 V1.0|20161103|Scheme Management Board approval November 2016|
|2019 V1.0|20181217|Scheme Management Board approval October 2018|
|2021 V1.0|20201029|Scheme Management Board approval October 2020|
|2023 V1.0|20220428|Scheme Management Board approval April 2022|
|2025 V1.0|20241031|Approval<br>by<br>the<br>October<br>2024<br>Payment<br>Scheme<br>Management Board (PSMB)|

## **0.3 Purpose of Document**

The objective of these Guidelines is to define the rules to be applied to the ISO 20022 XML message standards for the implementation of the SEPA Direct Debits in the customer-to-Payment Service Provider (PSP) (C2PSP) space.

**Note:** The term “bank” has been replaced by “PSP” in all the EPC SEPA payment scheme rulebooks and associated implementation guidelines to formally reflect the changes introduced by the Payment Services Directive (PSD) to the categories of institutions that can offer payment services, and the variety in PSP categories that are eligible to adhere to the EPC SEPA payment schemes. However, please note that in the context of ISO, the term “bank” is still used.

**Note:** The term ‘Customer’ is to be understood as ‘Payment Service User’ (PSU), meaning a natural or legal person making use of a payment service in the capacity of payer, payee, or both. Such person can take up the role of Creditor and/or Debtor under the Scheme.

<!-- page 5 -->

## **1** **<u>INTRODUCTION</u>**

This document sets out the SEPA rules for implementing the Core customer-to-PSP direct debit ISO 20022 XML initiation message standards. The SEPA Direct Debit Core Scheme Rulebook defines data sets which are implemented in the relevant ISO 20022 XML message standard of which the following are covered:

|**SEPA Direct Debit Scheme Rulebook**|**ISO 20022 XML Message Standards**|
|---|---|
|DS-03_Customer-to-PSP Collection_|Customer Direct Debit Initiation<br>(pain.008.001.08)|
|DS-06<br>_PSP-to-Customer_<br>_Direct_<br>_Debit_<br>_Information_|Statements/advice ISO 20022 XML<br>standards are covered separately.|
|DS-07_The inter-PSP Reversal instruction_<br>_for a Collection by the Creditor_|Reversal –Payment Reversal<br>(pacs.007.001.09)<br>Reversal – Customer Payment Reversal<br>(pain.007.001.09) in combination with<br>DS-03|
|_Reject based on DS-05 for the PSP-to-_<br>_Customer space_|Reject – Customer Payment Status<br>Report (pain.002.001.10)|

The Guidelines for the customer-to-PSP and PSP-to-customer XML standards are mandatory. Only when the Creditor PSP offers to its Creditors the service of accepting and processing electronically bundled Customer-to-PSP Collections, the Creditor PSP is obliged to accept at least but not exclusively the messages as described in these guidelines.

- **1.1 Coverage of the SEPA Customer-to-PSP Implementation Guidelines**

The purpose of the SEPA customer-to-PSP Implementation Guidelines, hereafter referred to as the Guidelines, is to provide guidance on the use of the payment initiation ISO 20022 XML standards (the ‘pain’ messages) in initiating SEPA Core payments as defined in the SEPA scheme rulebooks and supplemented by processing requirements.

The Guidelines are fully aligned to the SEPA Core requirements when defined in the Rulebook and identify message elements needed for initiating SEPA payments while recognising message elements that may be available for use in Additional Optional Services (AOS), as shown below.

<!-- page 6 -->

<!-- Start of picture text -->
Global ISO 20022 XML Message Standards<br>Message  Message elements that  Message  Message<br>elements from  are mandatory in the  elements from  elements<br>the ISO  ISO messages or  the ISO  from ISO<br>messages  needed for Processing messages  messages<br>corresponding to  available for  not<br>Rulebook   use by AOS  applicable to<br>requirements within an EPC  SEPA<br>Governance<br>framework<br>EPC Implementation Guidelines for SEPA  To be  Not available<br>Core subset, identifying elements  developed and  for use in<br>- to be used as defined in ISO documented by  SEPA<br>AOS  payments<br>-<br>to be used with SEPA usage rules  Communities<br>(from or completing the Rulebook)<br>Note: yellow fields can be used in a<br>specific way for an AOS.<br>SEPA Payments<br><!-- End of picture text -->

Figure 1

These Guidelines define the SEPA Core Mandatory Subset<sup>2</sup> of the Global ISO 20022 XML standard that consists of message elements:

- required in the Rulebook as business requirements

- needed for processing by PSPs, clearing and settlement mechanisms and PSP customers

Elements needed for specific national regulatory requirements are not considered in these guidelines. They have to be dealt with at national level without being regarded as an AOS.

These message elements define the **SEPA Core service** and are denoted by yellow shading in the message structures given in the following chapters. Only these elements are further detailed with relevant SEPA Core requirements, such as the use of the message element, its components or the values that must be used. Usage rules, for example, may indicate limits on the number of repetitions, or code value restrictions, while format rules may be used to indicate the allowable combinations of components of a message element.

These Guidelines also recognise message elements and the usage rules in the ISO 20022 XML standard that may be available for use in an AOS, subject to a governance framework to be defined by the EPC. The definition and documentation of these message elements are a matter for the AOS communities involved. These message elements are denoted by white shading.

Where there are message elements that do not apply to SEPA payments, these are denoted with red shading in the right-most column of the message structures. To date, few such message elements have been identified.

> 2 The SEPA Core Mandatory subset is hereafter known as the SEPA Core service.

<!-- page 7 -->

- **1.2 Use of these Guidelines by the instructing and instructed parties**<sup>**3**</sup>

   - SEPA Core payments are executed using messages only containing message elements defined as part of the SEPA Core Subset (shaded yellow in Figure 2).

   - Payments that include message elements that are defined and documented by AOS communities (shaded white/yellow in Figure 2) are considered as SEPA payments, but not as SEPA Core payments.

   - It is the responsibility of the instructing customer and instructed PSP of the message to ensure that message elements defined for use in an AOS are only included in messages sent to AOS community members.

   - The instructed PSP receiving a message containing AOS message elements, but which is not a member of this AOS community, may ignore the information, that is, not use it for processing, nor forward it to the next party in the chain. The instructed PSP, however, may reject the message for this reason.

## **1.3 Notation Conventions**

The Guidelines are presented in a similar format than the one used in the ISO 20022 XML standard.

|**#**|**SEPA**<br>**Mult**|**Message Element**|**SEPA Core Requirements**|
|---|---|---|---|
|1.00|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2|**_SEPA Usage Rule(s)_**<br>_(e.g. Mandatory)_<br>**_SEPA Format Rule(s)_**<br>**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>(Yellow: Message Element that is part of the SEPA Core<br>Service)|
||1..1||**XML Tag**<br>xs:choice|
|1.01|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2<br>++++Sublevel 3|**_SEPA Rulebook_** _(Attribute used in Rulebook)_<br>**_SEPA Usage Rule(s)_**<br>(_e.g. Only ‘SEPA’ is allowed.)_<br>**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>(Yellow: Message Element that is part of the SEPA Core<br>Service)|
||||**_SEPA Code restrictions_**|
||||**_SEPA_**<br>_SingleEuroPaymentsArea_<br>_Payment must be executed following the Single Euro_<br>_Payments Area scheme._|

<!-- page 8 -->

|1.02|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2<br>++++Sublevel 3|**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>(White: Message Element that is not part of the Core<br>Service but is available for use in a SEPA AOS)|
|---|---|---|---|
|1.0n|0..1|Message root<br>+Group Header<br>++Sublevel 1|**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>(Red: Message Element that is not to be used in SEPA<br>Payments)|

Figure 2

## Where:

- Column 1 indicates the message element Index number specific to these Implementation Guidelines. Components of message elements that are not allowed in SEPA payments or where no SEPA requirements are defined are not displayed in full as the ISO 20022 XML standard applies.

- Column 2 indicates the mandatory or optional status and the number of repetitions defined by the SEPA Core Requirements, e.g.:

   - 0..1 element is optional and may only be present once

   - `o` 0..n element is optional with unlimited repetition `o` 1..1 element is mandatory and must be present exactly once `o` 1..n element is mandatory with unlimited repetition

The displayed SEPA multiplicity may thus differ from the one of the ISO 20022 XML standard. When an element is shaded yellow, possible remaining ISO 20022 occurrences are available for use in an AOS.

Empty elements are not allowed (i.e. a message shall not contain elements without content).

- Column 3 indicates the full path of an element where the last line contains the name of the message element as defined in the ISO 20022 XML standard. When an element contains sub-elements these are indented to the right and noted with a plus sign (+) per level.

- Column 4 specifies in italic characters the SEPA Core Requirements as additional rules to those specified in the ISO 20022 XML standard, which are shown in non-italic characters.

   - When defined in the Rulebook, the attribute is indicated by the attribute name and where applicable, the number, i.e., AT-XXXX. Those message elements are shaded yellow.

   - When the message element relates to inter-PSP processing requirements, it is shaded yellow.

   - When the message element specified in the ISO 20022 XML standard is used for SEPA payments without change (regarding the definition and any usage rules), no specific SEPA Core requirements are provided and is shaded yellow.

   - When the message element is specified in the ISO 20022 XML standard as optional, but is mandatory in SEPA Core requirements, this is specified as ‘Mandatory’ and is shaded yellow.

<!-- page 9 -->

- When the message element is not available for use in SEPA payments, this is indicated with red shading. Note that these message elements are similarly not available for use in an AOS.

- The SEPA length is indicated for every message element (if applicable), even if it is the same length as in the ISO 20022 XML standard.

Column 4 may also indicate conditional relations between message components or elements, e.g. either component 1 or component 2 must be present, component 1 and component 2 are mutually exclusive. For XML Tag “xs:choice” (containing just one subsequent component or element due to applied restrictions on subsequent components or elements) column 4 may indicate, that the “choice” nature is lost due to applied restrictions i.e. only one element is shaded yellow.

## **1.4 Character Set**

The character set issue centres on the use of the full set of characters in the message elements. Two considerations are:

- While PSPs and their customers must be allowed to use the character set currently in use at national level,

- PSPs and their customers throughout SEPA cannot be required to support the full character set used in SEPA countries.

Therefore:

- The ISO 20022 XML messages allow for the full range of global language requirements (UTF-8)

- PSPs and their customers must be able to support the Latin character set commonly used in international communication, as follows: a b c d e f g h i j k l m n o p q r s t u v w x y z A B C D E F G H I J K L M N O P Q R S T U V W X Y Z 0 1 2 3 4 5 6 7 8 9 / - ? : ( ) . , '  +

Space

- References, identifications and identifiers must respect the following [11] :

   - Content is restricted to the Latin character set as defined above

   - Content must not start or end with a ‘/’

   - Content must not contain ‘//’s

Note: When a slash is used as delimiter between the attribute number (AT-XXXX) or code (ABCD) and the data content, no space is allowed directly after this slash.

However, there may be bilateral or multilateral agreements to support one or more sets of characters beyond the Latin character set referred to above.

## **1.5 General Message Element Specifications**

## **1.5.1 BIC**

The BIC used to identify financial institutions (Agents in the ISO 20022 XML standards) may be either BIC 11 or BIC 8.

<!-- page 10 -->

## **1.5.2 Identifier of the Creditor (AT-E005)**

The Creditor is identified in the scheme by an identifier as defined below. In these Guidelines, this identifier is indicated in the ISO 20022 data element ‘Creditor Scheme Identification’. The creditor can be a legal entity, or an association that is not a legal entity, or a person.

This identifier must be stable over time, to enable the Debtor and the Debtor PSP to come back to the Creditor for Refunds and complaints, and to check the existence of a valid Mandate at the presentation of Collections by the Creditor.

The Creditor identifier has the attributes defined in the Rulebook under AT-E005.

This section also applies to AT-M003 ‘The identifier of the original Creditor who issued the Mandate’.

The data element is case and space insensitive.

Format _Rule_ :

- Positions 1 and 2 contain the ISO country code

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

## **1.5.3 Mandate Identification (AT-M001 The Unique Mandate Reference)**

This data element is case insensitive. For example: Mandate Identification 123AAa45678, 123aaA45678, 123aaa45678 and 123AAA45678 shall be considered identical.

<!-- page 11 -->

## **1.6 Implementation of ISO 20022 XML rules**

This document should be read in conjunction with the ISO 20022 XML message standards.

## **1.7 Change Over Date**

As from the change-over date, receiving PSPs may only receive messages, including the r-messages, in the new version.

**Note: As of 22 November 2026, only the use of structured and hybrid addresses will be allowed (i.e. the provision of unstructured addresses is no longer allowed as from this date). For further details, please see EPC Guidance Document “Provision of Addresses under the EPC Payment Schemes” [12].**

<!-- page 12 -->

## **2** **<u>MANDATORY CUSTOMER-TO-PSP AND PSP-TO-CUSTOMER MESSAGES</u>**

## **2.1 Customer-to-PSP Direct Debit Collection Dataset (DS-03)**

## **2.1.1 Use of Customer Direct Debit Initiation (pain.008.001.08)**

The message is used to transport the Direct Debit Collection instruction from the Creditor to the Creditor PSP.

The message caters for bulk and single direct debit instructions.

**Note:** The use case is implied by the name of the message ‘pain.008.001.08’ and ‘Local Instrument’ under ‘Payment Type Information’ set to “Core” (SEPA Direct Debit – Core).

<!-- page 13 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Customer Direct Debit Initiation V08|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Customer Direct Debit Initiation V08<br>Scope<br>The CustomerDirectDebitInitiation message is<br>sent by the initiating party to the forwarding<br>agent or creditor agent. It is used to request single<br>or bulk collection(s) of funds from one or various<br>debtor's account(s) for a creditor.<br>CstmrDrctDbtInitn<br>CustomerDirectDebitInitiationV08|
|1.0|1..1|Customer Direct Debit Initiation V08<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr|
||||**Type**|GroupHeader83|
|1.1|1..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**|Message Identification<br>Point to point reference, assigned by the<br>instructing party and sent to the next party in the<br>chain, to unambiguously identify the message.|
||||**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>|
||||**Type**|ISODateTime|
|1.3|0..2|Customer Direct Debit Initiation V08<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Authorisation<br>User identification or any user key that allows to<br>check if the initiating party is allowed to initiate<br>transactions from the account specified in the<br>initiation.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side. The authorisation element can<br>typically be used in relay scenarios, payment<br>initiations, payment returns or payment reversals<br>that are initiated on behalf of a different party<br>than the initiating party.<br>Authstn|
||||<br>**Type**|Authorisation1Choice|
|1.4|1..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Number Of Transactions|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|**_e(s)_** _The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 14 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.5|1..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Control Sum|**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**|**_e(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>_The fractional part has a maximum of two digits_<br>Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>**_ts_**<br>_2_|
||||<br>**TotalDigits**|<br><br>18|
|1.6|1..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Initiating Party<br>Party that initiates the payment.<br>Usage: This can either be the creditor or a party<br>that initiates the direct debit on behalf of the<br>creditor.<br>InitgPty<br>PartyIdentification135|
|1.7|0..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Initiating Party<br>+++Name|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|1.8|0..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Initiating Party<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|1.9|0..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Initiating Party<br>+++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|1.10|1..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Initiating Party<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC’, 'LEI' or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|1.11|1..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Initiating Party<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||**Type**|PersonIdentification13|
|1.12|0..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Initiating Party<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 15 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.13|0..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Initiating Party<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|1.14|0..1|Customer Direct Debit Initiation V08<br>+Group Header<br>++Forwarding Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Forwarding Agent<br>Financial institution that receives the instruction<br>from the initiating party and forwards it to the<br>next agent in the payment chain for execution.<br>FwdgAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..n|Customer Direct Debit Initiation V08<br>+Payment Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Information<br>Set of characteristics that apply to the credit side<br>of the payment transactions included in the direct<br>debit transaction initiation.<br>PmtInf|
||||**Type**|PaymentInstruction29|
|2.1|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Information Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Payment Information Identification<br>Unique identification, as assigned by a sending<br>party, to unambiguously identify the payment<br>information group within the message.<br>PmtInfId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.2|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd|
||||**Type**|PaymentMethod2Code|
|2.3|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Batch Booking|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _If present and contains "true", batch booking is_<br>_requested. If present and contains "false",_<br>_booking per transaction is requested._<br>_If element is not present, pre-agreed customer-_<br>_to-PSP conditions apply._<br>Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg|
||||**Type**|BatchBookingIndicator|
|2.4|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Number Of Transactions|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|**_e(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>Number Of Transactions<br>Number of individual transactions contained in<br>the payment information group.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 16 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.5|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Control Sum|**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>|**_(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>_The fractional part has a maximum of two digits_<br>Control Sum<br>Total of all individual amounts included in the<br>group, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br> <br>_2_<br>|
||||**TotalDigits**|18|
|2.6|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _‘Payment Type Information’ must be present_<br>_either here or under ‘Direct Debit Transaction_<br>_Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation29|
|2.7|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information<br>+++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>|
||||**Type**|Priority2Code|
|2.8|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _Mandatory._<br>_Only one occurence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.|
||||**XML Tag**<br>|SvcLvl<br>|
||||**Type**|ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|2.9|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SinleEuroPamentsArea_|
|||||_gy_<br>_Payment must be executed following the Single_|
|||||<br>_Euro Payments Area scheme._|
|2.10|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 17 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.11|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm<br>LocalInstrument2Choice|
||1..1||**XML Tag**|xs:choice|
|2.12|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the Scheme._<br>**_(s)_** _Only "CORE" is allowed._<br>_The mixing of different Local Instrument values_<br>_is not allowed in the same message._<br>Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_CORE_**|_SEPADirectDebitCore_|
|||||_Transaction is related to SEPAdirect debit -core._|
|2.13|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.14|1..1|Customer Direct Debit Initiation V08<br>+Payment Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**|_AT-M006 The Transaction / Sequence Type._<br>**_(s)_** _Mandatory._|
|||++Payment Type Information<br>+++Sequence Type|**ISO Name**<br>**ISO Definition**|_If ‘Amendment Indicator’ is "true", and ‘Original_<br>_Debtor Account’ is set to "SMNDA" (Same_<br>_Mandate with a New Debtor Account), this_<br>_message element indicates either "FRST",_<br>_"RCUR", "FNAL" or "OOFF" (all four codes_<br>_allowed, no restrictions)._<br>Sequence Type<br>Identifies the direct debit sequence, such as first,<br>recurrent, final or one-off.|
||||**XML Tag**<br>|SeqTp<br>|
||||**Type**|SequenceType3Code|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_FNAL_**|_Final_|
|||||_Final collection of a series of direct debit_<br>_instructions_|
||||**_FRST_**|_._<br>_First_<br>_First collection of a series of direct debit_<br>_instructions._|
||||**_OOFF_**|_OneOff_<br>_Direct debit instruction where the debtor's_<br>_authorisation is used to initiate one single direct_<br>_debit transaction._|
||||**_RCUR_**|_Recurring_<br>_Direct debit instruction where the debtor's_<br>_authorisation is used for regular direct debit_<br>_transactions initiated by the creditor._|

<!-- page 18 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.15|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 The Category purpose of the Collection._<br>**_(s)_** _Depending on the agreement between the_<br>_Creditor and the Creditor PSP, ‘Category_<br>_Purpose’ may be forwarded to the Debtor PSP._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp<br>CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|
|2.16|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.17|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.18|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Requested Collection Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T013 The Due Date of the Collection._<br>Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|2.19|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>PartyIdentification135|
|2.20|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-E001 The Name of the Creditor._<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|

<!-- page 19 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.21|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E004 The Address of the Creditor._<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>|
||||**Type**|PostalAddress24|
|2.22|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.23|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.24|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.25|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.26|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.27|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Building Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 20 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.28|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.29|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.30|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Room|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.31|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.32|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.33|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Town Location Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|2.34|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++District Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.35|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.36|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 21 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.37|0..2|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.38|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>|
||||**Type**|Party38Choice|
|2.39|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.40|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>|
||||**Type**|Contact4|
|2.41|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C001 The account number (IBAN) of the_<br>_Creditor._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>|
||||**Type**|CashAccount38|
|2.42|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Account<br>+++Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id<br>AccountIdentification4Choice|
|2.43|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Account<br>+++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Type<br>Specifies the nature, or use of the account.<br>Tp<br>CashAccountType2Choice|
|2.44|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Account<br>+++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|

<!-- page 22 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.45|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Account<br>+++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.46|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Account<br>+++Proxy|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.<br>Prxy<br>ProxyAccountIdentification1|
|2.47|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.48|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Either 'BICFI' or ‘Other/Identification’ must be_<br>_used._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId|
||||**Type**|FinancialInstitutionIdentification18|
|2.49|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution Identification<br>++++BICFI|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-C002 BIC code of the Creditor PSP (only to_<br>_be provided if the Creditor PSP explicitly_<br>_requests this BIC and this Creditor PSP is_<br>_located in a non-EEA SEPA country or territory)._<br>BICFI<br>Code allocated to a financial institution by the<br>ISO 9362 Registration Authority as described in<br>ISO 9362 "Banking - Banking<br>telecommunication messages - Business identifier<br>code (BIC)".<br>BICFI<br>BICFIDec2014Identifier<br>[A-Z0-9]{4,4}[A-Z]{2,2}[A-Z0-9]{2,2}([A-<br>Z0-9]{33}){01}|
|2.50|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution Identification<br>++++Clearing System Member Identificatio|n<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|,,<br>Clearing System Member Identification<br>Information used to identify a member within a<br>clearing system.<br>ClrSysMmbId<br>ClearingSystemMemberIdentification2|
|2.51|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution Identification<br>++++LEI|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|LEI<br>Legal entity identifier of the financial institution.<br>LEI<br>LEIIdentifier<br>[A-Z0-9]{18,18}[0-9]{2,2}|

<!-- page 23 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.52|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution Identification<br>++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name by which an agent is known and which is<br>usually used to identify that agent.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|
|2.53|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution Identification<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>|
|||++++Postal Address|**Type**|PostalAddress24|
|2.54|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution Identification<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Other<br>Unique identification of an agent, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>|
|||++++Other|**Type**|GenericFinancialIdentification1|
|2.55|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution Identification<br>++++Other<br>+++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Only "NOTPROVIDED" is allowed._<br>Identification<br>Unique and unambiguous identification of a<br>person.<br>Id<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|2.56|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution Identification<br>++++Other<br>+++++Scheme Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Scheme Name<br>Name of the identification scheme.<br>SchmeNm<br>FinancialIdentificationSchemeName1Choice|
|2.57|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Issuer<br>Entity that assigns the identification.<br>Issr<br>Max35Text<br>1<br>**..** 35|
|||+++++Issuer|**_SEPA Length_**|_1_<br>_.._ _35_|
|2.58|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId<br>BranchData3|
|2.59|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent in the<br>payment chain.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|2.60|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Ultimate Creditor|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _This data element may be present either at_<br>_'Payment Information' or at 'Direct Debit_<br>_Transaction Information' level._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>PartyIdentification135|

<!-- page 24 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.61|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Ultimate Creditor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-E007 The Name of the Creditor Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140|
||||**_SEPA Length_**|_1_<br>_..70_|
|2.62|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Ultimate Creditor<br>+++Postal Address|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.63|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Ultimate Creditor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E010 The Identification code of the Creditor_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.64|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Ultimate Creditor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Either ‘AnyBIC’, 'LEI' or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.|
||||**XML Tag**|OrgId|
||||**Type**|OrganisationIdentification29|
|2.65|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Ultimate Creditor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||<br>**Type**|PersonIdentification13|
|2.66|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Ultimate Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>|
||||**Pattern**|[A-Z]{2,2}|
|2.67|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Ultimate Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.68|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Charge Bearer|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only "SLEV" is allowed._<br>_It is recommended that this element be specified_<br>_at ‘Payment Information’ level._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>ChrgBr<br>ChargeBearerType1Code|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_SLEV_**|_FollowingServiceLevel_<br>_Charges are to be applied following the rules_|

<!-- page 25 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
||||**_SEPA Code Restr_**|**_ictions_**<br>_agreed in the service level and/or scheme._|
|2.69|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Charges Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Charges Account<br>Account used to process charges associated with<br>a transaction.<br>Usage: Charges account should be used when<br>charges have to be booked to an account different<br>from the account identified in debtor's account.<br>ChrgsAcct<br>CashAccount38|
|2.70|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Charges Account Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Charges Account Agent<br>Agent that services a charges account.<br>Usage: Charges account agent should only be<br>used when the charges account agent is different<br>from the creditor agent.<br>ChrgsAcctAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.71|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Scheme Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _It is recommended that all transactions within the_<br>_same ‘Payment Information’ block have the same_<br>_‘Creditor Scheme Identification’._<br>_This data element must be present at either_<br>_‘Payment Information’ or ‘Direct Debit_<br>_Transaction’ level._<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId|
||||**Type**|PartyIdentification135|
|2.72|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Scheme Identification<br>+++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>140|
||||<br>**_SEPA Length_**|**..** <br>_1_<br>_.._ _140_|
|2.73|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Scheme Identification<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.74|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Scheme Identification<br>+++Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E005 The Identifier of the Creditor._<br>**_(s)_** _Mandatory._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.75|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Scheme Identification<br>+++Identification<br>++++OitiIdtifiti|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OitiIdtifiti29|
|2.76|1..1|rgansaonencaon<br>Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Scheme Identification<br>+++Identification<br>++++Private Identification|**ype**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|rgansaonencaon<br>**_(s)_** _Mandatory._<br>_Private Identification is used to identify either an_<br>_organisation or a private person._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 26 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.77|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Scheme Identification<br>+++Identification<br>++++Private Identification<br>+++++DateAndPlace Of Birth|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date And Place Of Birth<br>Date and place of birth of a person.<br>DtAndPlcOfBirth<br>DateAndPlaceOfBirth1|
|2.78|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Scheme Identification<br>+++Identification<br>++++Private Identification<br>+++++Other|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>_Only one occurrence of ‘Other’ is allowed, and_<br>_no other sub-elements are allowed._<br>_'Identification' must be used with an identifier_<br>_described in General Message Element_<br>_Specifications, Chapter 1.5.2._<br>_‘Proprietary’ under ‘Scheme Name’ must specify_<br>_"SEPA"._<br>Other<br>Unique identification of a person, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>GenericPersonIdentification1|
|2.79|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Scheme Identification<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.80|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Creditor Scheme Identification<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>|
||||**Type**|Contact4|
|2.81|1..n|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Direct Debit Transaction Information<br>Provides information on the individual<br>transaction(s) included in the message.<br>DrctDbtTxInf|
||||**Type**|DirectDebitTransactionInformation23|
|2.82|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Identification<br>Set of elements used to reference a payment<br>instruction.<br>PmtId<br>PaymentIdentification6|
|2.83|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Identification<br>++++Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Instruction Identification<br>Unique identification as assigned by an<br>instructing party for an instructed party to<br>unambiguously identify the instruction.<br>Usage: The instruction identification is a point to<br>point reference that can be used between the<br>instructing party and the instructed party to refer<br>to the individual instruction. It can be included in<br>several messages related to the instruction.<br>InstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 27 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.84|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Identification<br>++++End To End Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T015 The Creditor’s reference of the Direct_<br>_Debit Transaction._<br>End To End Identification<br>Unique identification assigned by the initiating<br>party to unambiguously identify the transaction.<br>This identification is passed on, unchanged,<br>throughout the entire end-to-end chain.<br>Usage: The end-to-end identification can be used<br>for reconciliation or to link tasks relating to the<br>transaction. It can be included in several<br>messages related to the transaction.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.85|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Identification<br>++++UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>|
|||||f0-9]{3}-[a-f0-9]{12}|
|2.86|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _‘Payment Type Information’ must be present_<br>_either here or directly under ‘Payment_<br>_Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation29|
|2.87|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>Priority2Code|
|2.88|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Service Level|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>_Only one occurence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||||<br>**Type**|ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|2.89|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Service Level<br>+++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_<br>_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|

<!-- page 28 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.90|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Service Level<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.91|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Local Instrument|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm|
||||<br>**Type**|LocalInstrument2Choice|
||1..1<br>||**XML Tag**<br>|xs:choice<br>|
|2.92|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Local Instrument<br>+++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the Scheme._<br>**_(s)_** _Only "CORE" is allowed._<br>_The mixing of different Local Instrument values_<br>_is not allowed in the same message._<br>Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.93|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Local Instrument<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.94|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Sequence Type|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_AT-M006 The Transaction / Sequence Type._<br>**_(s)_** _Mandatory._<br>_If ‘Amendment Indicator’ is "true", and ‘Original_<br>_Debtor Account’ is set to "SMNDA" (Same_<br>_Mandate with a New Debtor Account), this_<br>_message element indicates either "FRST",_<br>_"RCUR", "FNAL" or "OOFF" (all four codes_<br>_allowed, no restrictions)._<br>Sequence Type<br>Identifies the direct debit sequence, such as first,<br>recurrent final or one-off|
||||**XML Tag**<br>**T**|,   .<br>SeqTp<br>ST3Cd|
||||**ype**|equenceypeoe|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_FNAL_**|_Final_|
|||||_Final collection of a series of direct debit_<br>_instructions_|
||||**_FRST_**|_._<br>_First_<br>_First collection of a series of direct debit_<br>_instructions._|
||||**_OOFF_**|_OneOff_<br>_Direct debit instruction where the debtor's_<br>_authorisation is used to initiate one single direct_<br>_debit transaction._|
||||**_RCUR_**|_Recurring_<br>_Direct debit instruction where the debtor's_<br>_authorisation is used for regular direct debit_|

<!-- page 29 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|
||||**_SEPA Code Restrictions_**<br>|
||||_transactions initiated by the creditor._|
|2.95|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Category Purpose|**_SEPA Rulebook_**<br>_AT-T008 The Category purpose of the Collection._<br>**_SEPA Usage Rule(s)_** _Depending on the agreement between the_<br>_Creditor and the Creditor PSP, ‘Category_<br>_Purpose’ may be forwarded to the Debtor PSP._<br>**ISO Name**<br>Category Purpose<br>**ISO Definition**<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>**XML Tag**<br>CtgyPurp|
||||**Type**<br>CategoryPurpose1Choice|
||1..1<br>||**XML Tag**<br>xs:choice<br> <br>|
|2.96|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Category Purpose<br>+++++Code|**ISO Name**<br>Code<br>**ISO Definition**<br>Category purpose, as published in an external<br>category purpose code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalCategoryPurpose1Code<br>**ISO Length**<br>1<br>**..** 4<br>**_SEPA Length_**<br>_1_<br>_.._ _4_|
|2.97|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Payment Type Information<br>++++Category Purpose<br>|**ISO Name**<br>Proprietary<br>**ISO Definition**<br>Category purpose, in a proprietary form.<br>**XML Tag**<br>Prtry<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br> <br><br>|
|||+++++Proprietary|**_SEPA Length_**<br>_1_<br>_.._ _35_|
|2.98|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Instructed Amount|**_SEPA Rulebook_**<br>_AT-T002 The Amount of the Collection in Euro._<br>**_SEPA Usage Rule(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>**_SEPA Format_**<br>_The fractional part has a maximum of two digits._<br>**_Rule(s)_**<br>**ISO Name**<br>Instructed Amount<br>**ISO Definition**<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>**XML Tag**<br>InstdAmt<br>**Type**<br>ActiveOrHistoricCurrencyAndAmount<br>**_SEPA FractDigits_**<br>_2_<br>**TotalDigits**<br>18<br>**_SEPA Inclusive_**<br>_0.01_<br>**..** _999999999.99_|
|2.99|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Charge Bearer|**_SEPA Usage Rule(s)_** _Only "SLEV" is allowed._<br>**ISO Name**<br>Charge Bearer<br>**ISO Definition**<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>**XML Tag**<br>ChrgBr<br>**Type**<br>ChargeBearerType1Code|
||||**_SEPA Code Restrictions_**|
||||**_SLEV_**<br>_FollowingServiceLevel_<br>_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|

<!-- page 30 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.100|1..1|Customer Direct Debit Initiation V08|**_SEPA Usage Ru_**|**_le(s)_** _Mandatory._|
|||+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Direct Debit Transaction<br>Provides information specific to the direct debit<br>mandate.<br>DrctDbtTx<br>DirectDebitTransaction10|
|2.101|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>Mandate Related Information<br>Provides further details of the direct debit<br>mandate signed between the creditor and the<br>debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|2.102|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Mandate Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-M001 The Unique Mandate Reference._<br>**_le(s)_** _Mandatory._<br>Mandate Identification<br>Unique identification, as assigned by the creditor,<br>to unambiguously identify the mandate.<br>MndtId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.103|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Date Of Signature|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-M008 The Date of Signing of the Mandate._<br>**_le(s)_** _Mandatory._<br>Date Of Signature<br>Date on which the direct debit mandate has been<br>signed by the debtor.<br>DtOfSgntr<br>ISODate|
|2.104|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++AmendmentIndicator|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amendment Indicator<br>Indicator notifying whether the underlying<br>mandate is amended or not.<br>AmdmntInd<br>TrueFalseIndicator|
|2.105|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-M007 The Reason for Amendment of the_<br>_Mandate._<br>_The reason from the Rulebook is indicated by_<br>_using the following message sub-elements._<br>**_le(s)_** _Mandatory if ‘Amendment Indicator’ is "true"._<br>Amendment Information Details<br>List of mandate elements that have been<br>modified.<br>AmdmntInfDtls|
||||<br>**Type**|AmendmentInformationDetails13|
|2.106|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Mandate Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-M005 The Unique Mandate Reference as_<br>_given by the Original Creditor who issued the_<br>_Mandate._<br>**_le(s)_** _Mandatory if changes occur in ‘Mandate_<br>_Identification’, otherwise not to be used._<br>Original Mandate Identification<br>Unique identification, as assigned by the creditor,<br>to unambiguously identify the original mandate.<br>OrgnlMndtId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 31 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.107|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Creditor Scheme<br>Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory if changes occur in ‘Creditor Scheme_<br>_Identification’ and or ‘Name’, otherwise not to_<br>_be used._<br>Original Creditor Scheme Identification<br>Original creditor scheme identification that has<br>been modified.<br>OrgnlCdtrSchmeId<br>PartyIdentification135|
|2.108|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Creditor Scheme<br>Identification<br>+++++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_Original AT-E001 The Name of the Creditor._<br>**_e(s)_** _If present the new’ Name’ must be specified_<br>_under ‘Creditor’._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.109|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Creditor Scheme<br>Identification<br>+++++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.110|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Creditor Scheme<br>Identification<br>+++++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-M004 The Identifier of the original Creditor_<br>_who issued the Mandate._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.111|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Creditor Scheme<br>Identification<br>+++++++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|||++++++++Organisation Identification|||
|2.112|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Creditor Scheme<br>Identification<br>+++++++Identification<br>++++++++PrivateIdentification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Private Identification is used to identify either an_<br>_organisation or a private person._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 32 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.113|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Creditor Scheme<br>Identification<br>+++++++Identification<br>++++++++Private Identification<br>+++++++++DateAndPlace Of Birth|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date And Place Of Birth<br>Date and place of birth of a person.<br>DtAndPlcOfBirth<br>DateAndPlaceOfBirth1|
|2.114|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Creditor Scheme<br>Identification<br>+++++++Identification<br>++++++++Private Identification<br>+++++++++Other|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>_Only one occurrence of ‘Other’ is allowed, and_<br>_no other sub-elements are allowed._<br>_'Identification' must be used with an identifier_<br>_described in General Message Element_<br>_Specifications, Chapter 1.5.2._<br>_‘Proprietary’ under ‘Scheme Name’ must specify_<br>_"SEPA"._<br>Other<br>Unique identification of a person, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>GenericPersonIdentification1|
|2.115|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Creditor Scheme<br>Identification<br>+++++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.116|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Creditor Scheme<br>Identification<br>+++++++ContactDetails|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.117|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++OriginalCreditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creditor Agent<br>Original creditor agent that has been modified.<br>OrgnlCdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.118|0..1|<br>Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++OriginalCreditor AgentAccount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creditor Agent Account<br>Original creditor agent account that has been<br>modified.<br>OrgnlCdtrAgtAcct<br>CashAccount38|
|2.119|0..1|<br>Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Debtor<br>Original debtor that has been modified.<br>OrgnlDbtr<br>PartyIdentification135|

<!-- page 33 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.120|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Debtor Account|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _To use ‘Identification’ under ‘Other’ under_<br>_‘Identification’ with code "SMNDA" (Same_<br>_Mandate with a New Debtor Account) to indicate_<br>_same mandate with new Debtor Account. Or_<br>_In case of an account change within the same_<br>_PSP, IBAN is allowed._<br>Original Debtor Account<br>Original debtor account that has been modified.<br>OrgnlDbtrAcct<br>CashAccount38|
|2.121|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Oiil DbtAt|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|**_e(s)_** _Not to be used if element 'Original Debtor_<br>_Account' is populated with "SMNDA" (Same_<br>_Mandate with a New Debtor Account)._<br>Original Debtor Agent<br>Original debtor agent that has been modified.<br>OrgnlDbtrAgt<br>BhAdFiilItittiIdtifiti6|
|||rgna eorgen|**ype**|rancnnancansuonencaon|
|2.122|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Debtor AgentAccount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Debtor Agent Account<br>Original debtor agent account that has been<br>modified.<br>OrgnlDbtrAgtAcct<br>CashAccount38|
|2.123|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original FinalCollection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Final Collection Date<br>Original final collection date that has been<br>modified.<br>OrgnlFnlColltnDt<br>ISODate|
|2.124|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Frequency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Frequency<br>Original frequency that has been modified.<br>OrgnlFrqcy<br>Frequency36Choice|
|2.125|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original Reason|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Reason<br>Original reason for the mandate to allow the user<br>to distinguish between different mandates for the<br>same creditor.<br>OrgnlRsn<br>MandateSetupReason1Choice|
|2.126|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Amendment Information Details<br>++++++Original TrackingDays|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Tracking Days<br>Original number of tracking days that has been<br>modified.<br>OrgnlTrckgDays<br>Exact2NumericText<br>[0-9]{2}|

<!-- page 34 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.127|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Electronic Signature|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-M010 The Placeholder for the electronic_<br>_signature data, if applicable._<br>_AT-M002 The Type of Mandate (paper, e-_<br>_Mandate)._<br>_AT-M013 The Reference of the validation made_<br>_by the Debtor PSP (if present in DS-03)._<br>**_e(s)_** _If the direct debit is based on an EPC electronic_<br>_mandate, this data element must contain AT-_<br>_M013 which is the reference to the Mandate_<br>_Acceptance Report made by the Debtor PSP._<br>_This data element is not to be used if the mandate_<br>_is a paper mandate._<br>Electronic Signature<br>Additional security provisions, such as a digital<br>signature, as provided by the debtor.<br>ElctrncSgntr<br>Max1025Text<br>1<br>**..** 1025<br>_1_<br>_.._ _1025_|
|2.128|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++FirstCollection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|First Collection Date<br>Date of the first collection of a direct debit as per<br>the mandate.<br>FrstColltnDt<br>ISODate|
|2.129|0..1|<br>Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++FinalCollection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Final Collection Date<br>Date of the final collection of a direct debit as per<br>the mandate.<br>FnlColltnDt<br>ISODate|
|2.130|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++Frequency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Frequency<br>Regularity with which direct debit instructions<br>are to be created and processed.<br>Frqcy<br>Frequency36Choice|
|2.131|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Reason<br>Reason for the direct debit mandate to allow the<br>user to distinguish between different mandates for<br>the same creditor.<br>Rsn<br>|
|||+++++Reason|**Type**|MandateSetupReason1Choice|
|2.132|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Mandate Related Information<br>+++++TrackingDays|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Tracking Days<br>Specifies the number of days the direct debit<br>instruction must be tracked.<br>TrckgDays<br>Exact2NumericText<br>[0-9]{2}|
|2.133|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Creditor Scheme Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _It is recommended that all transactions within the_<br>_same ‘Payment Information’ block have the same_<br>_‘Creditor Scheme Identification’._<br>_This data element must be present at either_<br>_‘Payment Information’ or ‘Direct Debit_<br>_Transaction’ level._<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|

<!-- page 35 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2134|01|Customer Direct Debit Initiation V08|**ISO Name**|Name|
|.|..|<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Creditor Scheme Identification<br>+++++Name|<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|
|2.135|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Creditor Scheme Identification<br>+++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.136|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Creditor Scheme Identification<br>+++++Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E005 The Identifier of the Creditor._<br>**_e(s)_** _Mandatory._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.137|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Creditor Scheme Identification<br>+++++Identification<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|||++++++Organisation Identification|||
|2.138|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Creditor Scheme Identification<br>+++++Identification<br>++++++PrivateIdentification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Private Identification is used to identify either an_<br>_organisation or a private person._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|
|2.139|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Creditor Scheme Identification<br>+++++Identification<br>++++++Private Identification<br>+++++++DateAndPlace Of Birth|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date And Place Of Birth<br>Date and place of birth of a person.<br>DtAndPlcOfBirth<br>DateAndPlaceOfBirth1|
|2.140|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Creditor Scheme Identification<br>+++++Identification<br>++++++Private Identification<br>+++++++Other|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>_Only one occurrence of ‘Other’ is allowed, and_<br>_no other sub-elements are allowed._<br>_'Identification' must be used with an identifier_<br>_described in General Message Element_<br>_Specifications, Chapter 1.5.2._<br>_‘Proprietary’ under ‘Scheme Name’ must specify_<br>_"SEPA"._<br>Other<br>Unique identification of a person, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>GenericPersonIdentification1|

<!-- page 36 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.141|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Creditor Scheme Identification<br>+++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.142|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Creditor Scheme Identification<br>+++++ContactDetails|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.143|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Pre Notification Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Pre Notification Identification<br>Unique and unambiguous identification of the<br>pre-notification which is sent separately from the<br>direct debit instruction.<br>Usage: The direct debit pre-notification is used to<br>reconcile separately sent collection information<br>with the direct debit transaction information.<br>PreNtfctnId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Lenth_**|_1_<br>_35_|
|2.144|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Direct Debit Transaction<br>++++Pre Notification Date|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>Pre Notification Date<br>Date on which the creditor notifies the debtor<br>about the amount and date on which the direct<br>debit instruction will be presented to the debtor's<br>agent.<br>PreNtfctnDt|
||||**Type**|ISODate|
|2.145|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Creditor|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _This data element may be present either at_<br>_‘Payment Information’ or at ‘Direct Debit_<br>_Transaction Information’ level._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr|
||||**Type**|PartyIdentification135|
|2.146|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Creditor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|_AT-E007 The Name of the Creditor Reference_<br>_Party._<br>**_(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_70_|
|2.147|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Creditor<br>++++Postal Address|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.148|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Creditor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E010 The Identification code of the Creditor_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|

<!-- page 37 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
||1..1||**XML Tag**|xs:choice|
|2.149|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Creditor<br>++++Identification<br>+++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_e(s)_** _Either ‘AnyBIC’, 'LEI' or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>|
||||**Type**|OrganisationIdentification29|
|2.150|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Creditor<br>++++Identification<br>+++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|
|2.151|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Creditor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>|
||||**Pattern**|[A-Z]{2,2}|
|2.152|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
|||++++ContactDetails|**Type**|Contact4|
|2.153|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.154|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Financial Institution Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either 'BICFI' or ‘Other/Identification’ must be_<br>_used._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId|
||||<br>**Type**|FinancialInstitutionIdentification18|
|2.155|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Financial Institution Identification<br>+++++BICFI|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-D002 BIC code of the Debtor PSP (only to be_<br>_provided when the Creditor PSP explicitly_<br>_requests the BIC of the Debtor PSP whereby at_<br>_least one of the two PSPs is located in a non-_<br>_EEA SEPA country or territory)._<br>BICFI<br>Code allocated to a financial institution by the<br>ISO 9362 Registration Authority as described in<br>ISO 9362 "Banking - Banking<br>telecommunication messages - Business identifier<br>code (BIC)".<br>BICFI<br>BICFIDec2014Identifier<br>[A-Z0-9]{4,4}[A-Z]{2,2}[A-Z0-9]{2,2}([A-<br>Z0-9]{3,3}){0,1}|

<!-- page 38 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.156|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Financial Institution Identification<br>+++++Clearing System Member<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System Member Identification<br>Information used to identify a member within a<br>clearing system.<br>ClrSysMmbId<br>ClearingSystemMemberIdentification2|
|2.157|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Financial Institution Identification<br>+++++LEI|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|LEI<br>Legal entity identifier of the financial institution.<br>LEI<br>LEIIdentifier<br>[A-Z0-9]{18,18}[0-9]{2,2}|
|2.158|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Financial Institution Identification<br>+++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name by which an agent is known and which is<br>usually used to identify that agent.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|
|2.159|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Financial Institution Identification<br>+++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.160|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Financial Institution Identification<br>+++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Other<br>Unique identification of an agent, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>GenericFinancialIdentification1|
|2.161|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Fixed**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Only "NOTPROVIDED" is allowed._<br>Identification<br>Unique and unambiguous identification of a<br>person.<br>Id<br>Max35Text<br>NOTPROVIDED<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.162|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Scheme Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Scheme Name<br>Name of the identification scheme.<br>SchmeNm<br>FinancialIdentificationSchemeName1Choice|
|2.163|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Issuer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Issuer<br>Entity that assigns the identification.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 39 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.164|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent<br>++++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId|
||||**Type**|BranchData3|
|2.165|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|2.166|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||**Type**|PartyIdentification135|
|2.167|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P001 The Name of the Debtor._<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>_In case of a mandate generated using data from a_<br>_payment card at the point of sale which results in_<br>_a direct debit to and from a payment account,_<br>_and where the name of the Debtor is not_<br>_available, the attribute “Name of the Debtor”_<br>_must be filled in with “/CDGM” (note: Card_<br>_Data Generated Mandate), followed by “/card_<br>_number”, “/sequence number” and “/expiry date_<br>_of the card” (note: this means that the_<br>_information parts are delimited by “/”) or, if_<br>_these data elements are not available, by any_<br>_other data element(s) that would uniquely_<br>_identify the Debtor to the Debtor PSP._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|

<!-- page 40 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.168|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P005 The Address of the Debtor (only_<br>_mandatory when the Creditor PSP or the Debtor_<br>_PSP is located in a non-EEA SEPA country or_<br>_territory)._<br>**_e(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden. The use of ‘Country’ is_<br>_mandatory when either the Debtor Agent or_<br>_Creditor Agent is located in a non-EEA SEPA_<br>_country or territory._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.169|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.170|0..1|<br>Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.171|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_..70_|
|2.172|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Street Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.173|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|

<!-- page 41 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.174|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Building Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.175|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br><br>|
|||+++++Floor|**_SEPA Length_**|_1_<br>_.._ _70_|
|2.176|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.177|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br><br>|
|||+++++Room|**_SEPA Length_**|_1_<br>_.._ _70_|
|2.178|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.179|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.180|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br><br>|
|||+++++Town LocationName|**_SEPA Length_**|_1_<br>_.._ _35_|
|2.181|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.182|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 42 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.183|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|
|2.184|0..2|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Postal Address<br>+++++Address Line|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.185|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P004 Debtor identification code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.186|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Either ‘AnyBIC’, 'LEI' and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.|
|||+++++Organisation Identification|**XML Tag**|OrgId<br>|
||||**Type**|OrganisationIdentification29|
|2.187|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Identification<br>+++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||<br>**Type**|PersonIdentification13|
|2.188|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.189|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>|
|||++++ContactDetails|**Type**|Contact4|
|2.190|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Debtor Account|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The account number (IBAN) of the_<br>_Debtor._<br>**_e(s)_** _Only IBAN is allowed._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|

<!-- page 43 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Cust**|**omer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.191|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Debtor|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory, if provided by the Debtor in the_<br>_Mandate._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>PartyIdentification135|
|2.192|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Debtor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-P006 The Name of the Debtor Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>_Mandatory if provided by the Debtor in the_<br>_mandate._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _70_|
|2.193|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Debtor<br>++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.194|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Debtor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P007 The Identification code of the Debtor_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.195|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Debtor<br>++++Identification<br>+++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBICI’, 'LEI' and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|2.196|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Debtor<br>++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.|
|||+++++Private Identification|**XML Tag**<br>**Type**|PrvtId<br>PersonIdentification13|
|2.197|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Debtor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.198|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Ultimate Debtor<br>++++ContactDetails|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|

<!-- page 44 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.199|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Instruction For Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Instruction For Creditor Agent<br>Further information, related to the processing of<br>the payment instruction, that may need to be<br>acted upon by the creditor agent, depending on<br>agreement between creditor and the creditor<br>agent.<br>InstrForCdtrAgt<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_140_|
|2.200|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Purpose|<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>_AT-T007 The Purpose of the Collection._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers,<br>that is initiating party, (ultimate) debtor,<br>(ultimate) creditor to provide information<br>concerning the nature of the payment. Purpose is<br>a content element, which is not used for<br>processing by any of the agents involved in the<br>payment chain.<br>Purp|
||||<br>**Type**|Purpose2Choice|
||1..1||**XML Tag**|xs:choice|
|2.201|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Purpose<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Underlying reason for the payment transaction, as<br>published in an external purpose code list.<br>Cd<br>ExternalPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.202|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.203|0..<br>10|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Regulatory Reporting|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Regulatory Reporting<br>Information needed due to regulatory and<br>statutory requirements.<br>RgltryRptg<br>RegulatoryReporting3|
|2.204|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Tax|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax<br>Provides details on the tax.<br>Tax<br>TaxInformation8|
|2.205|0..<br>10|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Related Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Related Remittance Information<br>Provides information related to the handling of<br>the remittance information by any of the agents in<br>the transaction processing chain.<br>RltdRmtInf<br>RemittanceLocation7|
|2.206|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T012 The Remittance information sent by the_<br>_Creditor to the Debtor in the Collection._<br>**_(s)_** _Either ‘Structured’ or ‘Unstructured’, may be_<br>_present._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|

<!-- page 45 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.207|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Unstructured|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_(s)_** _‘Unstructured’ may carry structured remittance_<br>_information, as agreed between the Creditor and_<br>_the Debtor._<br>_Only one occurrence of ‘Unstructured’ is_<br>_allowed._<br>_If the commercial trade name of the payee is_<br>_different from its legal name (AT-E001 The name_<br>_of the Creditor), then the commercial trade name_<br>_must be provided here. The location of where the_<br>_transaction took place (if different from AT-E004_<br>_The address of the Creditor) as well as the_<br>_transaction date and time can also be provided_<br>_here. Each piece of information must be followed_<br>_by a slash to clearly differentiate from the other_<br>_information included under this data element (a_<br>_special character other than a slash can be used_<br>_instead (e.g., “+”) in case the slash is used for_<br>_other purposes). [Example: The Shopping_<br>_Paradise/Boulevard des Marchands 123/2020-_<br>_12-24T11:37/Purchase Nr 1234567890AZ -_<br>_Merry Christmas.] For further information,_<br>_please refer to “EPC088-22 EPC Guidance_<br>_Document – Improve Transparency for Retail_<br>_Payment End-Users”._<br>Unstructured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in an<br>unstructured form.<br>Ustrd<br>Max140Text<br>1<br>**..** 140|
||||**_SEPA Length_**|_1_<br>_.._ _140_|
|2.208|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _‘Structured’ can be used, provided the tags and_<br>_the data within the ‘Structured’ element do not_<br>_exceed 140 characters in length._<br>_Only one occurrence of ‘Structured’ is allowed._<br>Structured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in a<br>structured form.<br>Strd|
||||**Type**|StructuredRemittanceInformation16|
|2.209|0..n|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++ReferredDocumentInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Information<br>Provides the identification and the content of the<br>referred document.<br>RfrdDocInf<br>ReferredDocumentInformation7|
|2.210|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++ReferredDocumentAmount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Amount<br>Provides details on the amounts of the referred<br>document.<br>RfrdDocAmt<br>RemittanceAmount2|

<!-- page 46 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.211|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _When present, the Creditor PSP is not obliged to_<br>_validate the reference information._<br>_When used, both ‘Type’ and ‘Reference’ must be_<br>_present._<br>Creditor Reference Information<br>Reference information provided by the creditor to<br>allow the identification of the underlying<br>documents.<br>CdtrRefInf<br>|
||||**Type**|CreditorReferenceInformation2|
|2.212|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>Type<br>Specifies the type of creditor reference.<br>Tp<br>CreditorReferenceType2|
|2.213|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Code Or Proprietary<br>Coded or proprietary format creditor reference<br>type.<br>CdOrPrtry<br>CreditorReferenceType1Choice|
||1..1||**XML Tag**|xs:choice|
|2.214|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary<br>++++++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restr_**<br>|**_(s)_** _Only "SCOR" is allowed._<br>Code<br>Type of creditor reference, in a coded form.<br>Cd<br>DocumentType3Code<br>**_ictions_**<br>|
||||**_SCOR_**|_StructuredCommunicationReference_|
|||||_Document is a structured communication_<br>_reference provided by the creditor to identify the_<br>|
|||||_referred transaction._|
|2.215|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary<br>++++++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Creditor reference type, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.216|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Issuer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Issuer<br>Entity that assigns the credit reference type.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 47 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.217|1..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>_If ‘Creditor’ Reference contains a check digit, the_<br>_receiving PSP is not required to validate this._<br>_If the receiving PSP validates the check digit and_<br>_if this validation fails, the PSP may continue its_<br>_processing and send the transaction to the next_<br>_party in the chain._<br>_RF Creditor Reference may be used (ISO 11649)._<br>Reference<br>Unique reference, as assigned by the creditor, to<br>unambiguously refer to the payment transaction.<br>Usage: If available, the initiating party should<br>provide this reference in the structured remittance<br>information, to enable reconciliation by the<br>creditor upon receipt of the amount of money.<br>If the business context requires the use of a<br>creditor reference or a payment remit<br>identification, and only one identifier can be<br>passed through the end-to-end chain, the<br>creditor's reference or payment remittance<br>identification should be quoted in the end-to-end<br>transaction identification.<br>Ref<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.218|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Invoicer<br>Identification of the organisation issuing the<br>invoice, when it is different from the creditor or<br>ultimate creditor.<br>Invcr|
|||+++++Invoicer|<br>**Type**|PartyIdentification135|
|2.219|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>|**ISO Name**<br>**ISO Definition**<br>|Invoicee<br>Identification of the party to whom an invoice is<br>issued, when it is different from the debtor or<br>ultimate debtor.<br>|
|||++++Structured|**XML Tag**|Invcee|
|||+++++Invoicee|**Type**|PartyIdentification135|
|2.220|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Tax Remittance|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax Remittance<br>Provides remittance information about a payment<br>made for tax-related purposes.<br>TaxRmt<br>TaxInformation7|
|2.221|0..1|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++GarnishmentRemittance|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Garnishment Remittance<br>Provides remittance information about a payment<br>for garnishment-related purposes.<br>GrnshmtRmt<br>Garnishment3|
|2.222|0..3|<br>Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Additional Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Remittance Information<br>Additional information, in free text form, to<br>complement the structured remittance<br>information.<br>AddtlRmtInf<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|

<!-- page 48 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custo**|**mer-to-PSP Direct Debit Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.223|0..n|Customer Direct Debit Initiation V08<br>+Payment Information<br>++Direct Debit Transaction Information<br>+++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|3.0|0..n|Customer Direct Debit Initiation V08<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 49 -->

- **2.2 Customer-to-PSP Reversal Instruction for a Collection (Based on DS-07 and DS-03)**

## **2.2.1 Use of the Customer-to-PSP Payment Reversal (pain.007.001.09)**

The message is used to transport the Customer-to-PSP Reversal Instruction for a Collection sent by the Creditor to the Creditor PSP.

The message caters for bulk and single reversal instructions.

**Note:** Attribute AT-R001 ‘Type of “R” message’ in DS-07 is implied by the ‘Message Name’, ‘pain.007.001.09’, the ‘Original Message Name Identification must begin with ‘pain.008’ (the addition of a variant number and version number is optional) and ‘Local Instrument’ under ‘Payment Type Information’ in ‘Original Transaction Reference’ set to “Core” (SEPA Direct Debit – Core).

**Note:** Message elements under ‘Original Transaction Reference’ sequence are based on DS-03 attributes.

<!-- page 50 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Customer Payment Reversal V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Customer Payment Reversal V09<br>Scope<br>The CustomerPaymentReversal message is sent<br>by the initiating party to the next party in the<br>payment chain. It is used to reverse a payment<br>previously executed.<br>CstmrPmtRvsl|
||||**Type**|CustomerPaymentReversalV09|
|1.0|1..1|Customer Payment Reversal V09<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader88|
|1.1|1..1|Customer Payment Reversal V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|Customer Payment Reversal V09<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|Customer Payment Reversal V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn|
||||<br>**Type**|Authorisation1Choice|
|1.4|1..1|Customer Payment Reversal V09<br>+Group Header<br>++Number Of Transactions|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|**_e(s)_** _The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 51 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-t**|**o-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.5|1..1|Customer Payment Reversal V09<br>+Group Header<br>++Control Sum|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigit_**|**_e(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>**_s_**<br>_17_|
||||<br>**TotalDigits**|<br>18|
|1.6|0..1|Customer Payment Reversal V09<br>+Group Header<br>++Group Reversal|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _It is recommended that "false" is used._<br>Group Reversal<br>Indicates whether the reversal applies to the<br>whole group of transactions or to individual<br>transactions within the original group.<br>GrpRvsl|
||||**Type**|TrueFalseIndicator|
|1.7|1..1|Customer Payment Reversal V09<br>+Group Header<br>++Initiating Party|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Mandatory._<br>Initiating Party<br>Party that initiates the reversal message.<br>Usage: This can be either the creditor or a party<br>that initiates the reversal of the direct debit on<br>behalf of the creditor.<br>InitgPty|
||||**Type**|PartyIdentification135|
|1.8|0..1|Customer Payment Reversal V09<br>+Group Header<br>++Initiating Party<br>+++Name|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|1.9|0..1|Customer Payment Reversal V09<br>+Group Header<br>++Initiating Party<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>|
||||**Type**|PostalAddress24|
|1.10|0..1|Customer Payment Reversal V09<br>+Group Header<br>++Initiating Party<br>+++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|1.11|1..1|Customer Payment Reversal V09<br>+Group Header<br>++Initiating Party<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC’, 'LEI' or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|1.12|1..1|Customer Payment Reversal V09<br>+Group Header<br>++Initiating Party<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 52 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.13|0..1|Customer Payment Reversal V09<br>+Group Header<br>++Initiating Party<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|1.14|0..1|Customer Payment Reversal V09<br>+Group Header<br>++Initiating Party<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|1.15|0..1|Customer Payment Reversal V09<br>+Group Header<br>++Forwarding Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Forwarding Agent<br>Financial institution that receives the instruction<br>from the initiating party and forwards it to the<br>next agent in the payment chain.<br>FwdgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.16|0..1|Customer Payment Reversal V09<br>+Group Header<br>++Debtor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.17|0..1|Customer Payment Reversal V09<br>+Group Header<br>++Creditor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 BIC code of the Creditor PSP._<br>**_(s)_** _Only 'BICFI' is allowed._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..1|Customer Payment Reversal V09<br>+Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Original Group Information<br>Information concerning the original group of<br>transactions, to which the message refers.<br>OrgnlGrpInf|
||||**Type**|OriginalGroupHeader16|
|2.1|1..1|Customer Payment Reversal V09<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|Customer Payment Reversal V09<br>+Original Group Information<br>++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Must begin with ‘pain.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|Customer Payment Reversal V09<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 53 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.4|0..1|Customer Payment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only one occurrence is allowed._<br>_‘Reversal Reason Information’ must be present_<br>_either in ‘Original Group Information’, ‘Original_<br>_Payment Information and Reversal’ or_<br>_‘Transaction Information’._<br>Reversal Reason Information<br>Provides detailed information on the reversal<br>reason.<br>RvslRsnInf<br>PaymentReversalReason9|
|2.5|0..1|Customer Payment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Originator<br>Party that issues the reversal.<br>Orgtr<br>|
|||+++Originator|**Type**|PartyIdentification135|
|2.6|1..1|Customer Payment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information<br>+++Reason|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory if 'Reversal Reason Information' is_<br>_used at this level._<br>Reason<br>Specifies the reason for the reversal.<br>Rsn<br>ReversalReason4Choice|
||1..1||**XML Tag**|xs:choice|
|2.7|1..1|Customer Payment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R041 The Reversal reason code._<br>**_(s)_** _See Message Element Specifications below._<br>Code<br>Reason for the reversal, as published in an<br>external reason code list.<br>Cd<br>ExternalReversalReason1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.8|1..1|Customer Payment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the reversal, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.9|0..n|Customer Payment Reversal V09<br>+Original Group Information<br>++Reversal Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Information<br>Further details on the reversal reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|3.0|0..n|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Payment Information And Reversal<br>Information concerning the original payment<br>information, to which the reversal message refers.<br>OrgnlPmtInfAndRvsl<br>OriginalPaymentInstruction33|
|3.1|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Reversal Payment Information<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Reversal Payment Information Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the reversed payment<br>information group.<br>Usage: The instructing party is the party sending<br>the reversal message and not the party that sent<br>the original instruction that is being reversed.<br>RvslPmtInfId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 54 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.2|1..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Original Payment Information<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Original Payment Information Identification<br>Unique identification, as assigned by the original<br>sending party, to unambiguously identify the<br>original payment information group.<br>OrgnlPmtInfId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.3|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original payment information group.<br>OrgnlNbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|3.4|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Original Control Sum<br>Total of all individual amounts included in the<br>original payment information group, irrespective<br>of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br> <br>_17_<br>18|
|3.5|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg|
||||**Type**|BatchBookingIndicator|
|3.6|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Payment Information Reversal|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Payment Information Reversal<br>Indicates whether or not the reversal applies to<br>the complete original payment information group<br>or to individual transactions within that group.<br>PmtInfRvsl<br>|
||||**Type**|TrueFalseIndicator|
|3.7|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Reversal Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only one occurence is allowed._<br>_‘Reversal Reason Information’ must be present_<br>_either in ‘Original Group Information’, ‘Original_<br>_Payment Information and Reversal’ or_<br>_‘Transaction Information’._<br>Reversal Reason Information<br>Provides detailed information on the reversal<br>reason.<br>RvslRsnInf<br>PaymentReversalReason9|
|3.8|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Reversal Reason Information<br>+++Originator|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Originator<br>Party that issues the reversal.<br>Orgtr<br>PartyIdentification135|
|3.9|1..1<br>1..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Reversal Reason Information<br>+++Reason|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**XML Tag**|**_(s)_** _Mandatory if 'Reversal Reason Information' is_<br>_used at this level._<br>Reason<br>Specifies the reason for the reversal.<br>Rsn<br>ReversalReason4Choice<br>xs:choice|

<!-- page 55 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.10|1..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Reversal Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R041 The Reversal reason code._<br>**_e(s)_** _See Message Element Specifications below._<br>Code<br>Reason for the reversal, as published in an<br>external reason code list.<br>Cd<br>ExternalReversalReason1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|3.11|1..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Reversal Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the reversal, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.12|0..n|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Reversal Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Information<br>Further details on the reversal reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|3.13|0..n|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Transaction Information<br>Provides information on the original transactions<br>to which the reversal message refers.<br>TxInf<br>|
||||**Type**|PaymentTransaction108|
|3.14|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Reversal Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Reversal Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the reversed transaction.<br>Usage: The instructing party is the party sending<br>the reversal message and not the party that sent<br>the original instruction that is being reversed.<br>RvslId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.15|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|3.16|1..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-T015 The Creditor's Reference of the Direct_<br>_Debit Transaction._<br>**_e(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 56 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.17|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.18|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Instructed Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigit_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 The Amount of the Collection in euro._<br>**_e(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Instructed Amount<br>Amount of money, as provided in the original<br>transaction, to be moved between the debtor and<br>the creditor, before deduction of charges,<br>expressed in the currency, as ordered by the<br>original initiating party.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>OrgnlInstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>**_s_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.19|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Reversed Instructed Amount|**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigit_**|**_e(s)_** _Amount of the Reversal must be the same as the_<br>_amount of the Collection in euro (AT-T002)._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Reversed Instructed Amount<br>Amount of money to be moved between the<br>debtor and the creditor, before deduction of<br>charges, in the reversed transaction.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>RvsdInstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>**_s_**<br>_2_|
||||<br>**TotalDigits**|<br><br>18|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|3.20|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Charge Bearer|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restr_**|**_e(s)_** _Only "SLEV" is allowed._<br>Charge Bearer<br>Specifies if the creditor and/or debtor will bear<br>the charges associated with the processing of the<br>payment transaction.<br>Usage: The ChargeBearer applies to the reversal<br>message, not to the original instruction.<br>ChrgBr<br>ChargeBearerType1Code<br>**_ictions_**|
||||**_SLEV_**|_FollowingServiceLevel_<br>_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|

<!-- page 57 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.21|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Reversal Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Only one occurrence is allowed._<br>_‘Reversal Reason Information’ must be present_<br>_either in ‘Original Group Information’, ‘Original_<br>_Payment Information and Reversal’ or_<br>_‘Transaction Information’._<br>Reversal Reason Information<br>Provides detailed information on the reversal<br>reason.<br>RvslRsnInf<br>|
||||**Type**|PaymentReversalReason9|
|3.22|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Reversal Reason Information<br>++++Originator|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Originator<br>Party that issues the reversal.<br>Orgtr<br>PartyIdentification135|
|3.23|1..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Reversal Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory if 'Reversal Reason Information' is_<br>_used at this level._<br>Reason<br>Specifies the reason for the reversal.<br>Rsn<br>|
|||++++Reason|**Type**|ReversalReason4Choice|
||1..1||**XML Tag**|xs:choice|
|3.24|1..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Reversal Reason Information<br>++++Reason<br>+++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-R041 The Reversal reason code._<br>**_(s)_** _See Message Element Specifications below._<br>Code<br>Reason for the reversal, as published in an<br>external reason code list.<br>Cd<br>ExternalReversalReason1Code<br>1<br>**..** 4<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _4_|
|3.25|1..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Reversal Reason Information<br>++++Reason<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the reversal, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.26|0..n|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Reversal Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Additional Information<br>Further details on the reversal reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105|
|||++++Additional Information|<br>**_SEPA Length_**|_1_<br>_.._ _105_|
|3.27|1..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of the received_<br>_DS-03 which is being reversed._<br>**_(s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|

<!-- page 58 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.28|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.29|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Amount|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.30|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.31|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Requested Collection Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T013 The Due Date of the Collection._<br>Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|3.32|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.33|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E005 The Identifier of the Creditor._<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.34|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++SettlementInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.35|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 The Identification code of the Scheme._<br>_AT-M006 The Transaction / Sequence Type._<br>_AT-T008 The Category purpose of the Collection._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|

<!-- page 59 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-t**|**o-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.36|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++PaymentMethod|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.37|1..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Mandate Related Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-M001 The Unique Mandate reference._<br>_AT-M010 The Placeholder for the electronic_<br>_signature data, if applicable._<br>_AT-M002 The Type of Mandate (paper, e-_<br>_Mandate)._<br>_AT-M004 The Identifier of the original Creditor_<br>_who issued the Mandate._<br>_AT-M005 The Unique Mandate reference as_<br>_given by the original Creditor who issued the_<br>_Mandate._<br>_AT-M007 The Reason for Amendment of the_<br>_Mandate._<br>_AT-M008 The Date of Signing of the Mandate._<br>_AT-M013 The Reference of the validation made_<br>_by the Debtor PSP (if present in DS-03)._<br>Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.38|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T012 The Remittance Information sent by the_<br>_Creditor to the Debtor in the Collection._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>|
||||**Type**|RemittanceInformation16|
|3.39|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 Name of the Debtor Reference Party._<br>_AT-P007 Identification code of the Debtor_<br>_Reference Party._<br>**_le(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|3.40|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 The Name of the Debtor._<br>_AT-P005 The Address of the Debtor._<br>_AT-P004 Debtor identification code._<br>**_le(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.41|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The Account number (IBAN) of the_<br>_Debtor._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|

<!-- page 60 -->

|**#**|**SEPA**|**Message Element**|**Customer-t**|**o-PSP Reversal Instruction for a Collection**<br>|
|---|---|---|---|---|
||**Mult**|||**SEPA Core Requirements**|
|3.42|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 BIC code of the Debtor PSP (if present_<br>_in DS-03)._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.43|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor AgentAccount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|3.44|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C002 BIC code of the Creditor PSP (if_<br>_present in DS-03)._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.45|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.46|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E001 The Name of the Creditor._<br>_AT-E004 The Address of the Creditor._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>|
||||**Type**|Party40Choice|
|3.47|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C001 The account number (IBAN) of the_<br>_Creditor._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>|
||||**Type**|CashAccount38|
|3.48|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 Name of the Creditor Reference Party._<br>_AT-E010 Identification code of the Creditor_<br>_Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|

<!-- page 61 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Reversal Instruction for a Collection**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.49|0..1|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The Purpose of the Collection._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.50|0..n|Customer Payment Reversal V09<br>+Original Payment Information And<br>Reversal<br>++Transaction Information<br>+++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|Customer Payment Reversal V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 62 -->

## **2.2.2 Message Element Specifications**

The reasons for the Reversal presented in the Rulebook are mapped to the ISO codes in the table below. Other ISO codes may be used when the Creditor has requested the Reversal.

|**ISO Code**|**ISO Name**|**SEPA Reason as specified in**<br>**the Rulebook**|
|---|---|---|
|AM05|Duplication|Duplicate entry|
|MS02|NotSpecifiedReasonCustomerGenerated|Reason not specified|

<!-- page 63 -->

## **2.3 PSP-to-Customer Direct Debit Reject Dataset (Based on DS-05)**

## **2.3.1 Use of the Payment Status Report (pain.002.001.10)**

The code “RJCT” (Rejected) must be used in ‘Group Status’, ‘Payment Information Status’ or ‘Transaction Status’, to transport the Direct Debit Reject instruction between the PSP and its remitting customer.

The message caters for bulk and single reject instructions.

**Note** : Attribute AT-R001 ‘Type of “R” message’ in DS-05 is implied by the ‘Message Name’, ‘pain.002.001.10’, the ‘Original Message Name Identification’ must begin with ‘pain.008’ (the addition of a variant number and version number is optional), ‘Local Instrument’ under ‘Payment Type Information’ in ‘Original Transaction Reference’ set to “Core” (SEPA Direct Debit – Core) and ‘Group Status’, ‘Payment Information Status’ or ‘Transaction Status’ set to “RJCT”.

**Note** : Message elements under ‘Original Transaction Reference’ sequences are based on DS-03 attributes.

<!-- page 64 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP**|**-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**|Document|
||||**Type**|Document|
||1..1|Customer Payment Status Report V10|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Customer Payment Status Report V10<br>Scope<br>The CustomerPaymentStatusReport message is<br>sent by an instructed agent to the previous party<br>in the payment chain. It is used to inform this<br>party about the positive or negative status of an<br>instruction (either single or file). It is also used to<br>report on a pending instruction.<br>CstmrPmtStsRpt<br>CustomerPaymentStatusReportV10|
|1.0|1..1|Customer Payment Status Report V10<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the status report<br>message.<br>|
||||**XML Tag**|GrpHdr|
||||**Type**|GroupHeader86|
|1.1|1..1|Customer Payment Status Report V10<br>+Group Header<br>++Message Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Lth**|_AT-R003 Specific reference of the PSP initiating_<br>_the R-message._<br>Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that 'MessageIdentification' is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>35|
||||**eng**<br>**_SEPA Length_**|**..** <br>_1_<br>_.._ _35_|
|1.2|1..1|Customer Payment Status Report V10<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm|
||||**Type**|ISODateTime|
|1.3|0..1|Customer Payment Status Report V10<br>+Group Header<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Initiating Party<br>Party that initiates the status message.<br>InitgPty|
||||**Type**|PartyIdentification135|
|1.4|0..1|Customer Payment Status Report V10<br>+Group Header<br>++Forwarding Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Forwarding Agent<br>Financial institution that receives the instruction<br>from the initiating party and forwards it to the<br>next agent in the payment chain.<br>FwdgAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|1.5|0..1|Customer Payment Status Report V10<br>+Group Header<br>++Debtor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.6|0..1|Customer Payment Status Report V10<br>+Group Header<br>++Creditor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C002 BIC code of the Creditor PSP._<br>**_(s)_** _Only 'BICFI' is allowed._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>|
|2.0|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|BranchAndFinancialInstitutionIdentification6<br>Original Group Information And Status<br>Original group information concerning the group<br>of transactions, to which the status report<br>message refers to.<br>OrgnlGrpInfAndSts<br>OriginalGroupHeader17|

<!-- page 65 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP**|**-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|**_e(s)_** _Must begin with ‘pain.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.3|0..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Original Creation Date Time|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|2.4|0..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original message.<br>OrgnlNbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|2.5|0..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigit_**|Original Control Sum<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>**_s_**<br>_17_|
||||<br>**TotalDigits**|<br>18|
|2.6|0..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Group Status|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R001 Type of R-message._<br>**_e(s)_** _Either ‘Group Status’, ‘Payment Information_<br>_Status’ or ‘Transaction Status’ must be present_<br>_with the code "RJCT"._<br>Group Status<br>Specifies the status of a group of transactions.<br>GrpSts<br>ExternalPaymentGroupStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_RJCT_**|_Rejected_<br>_Payment initiation or individual transaction_<br>_included in the payment initiation has been_<br>_rejected_|
|2.7|0..n|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_._<br>**_e(s)_** _‘Status Reason Information’ must be present in_<br>_‘Original Group Information And Status’,_<br>_‘Original Payment Information and Status’ or in_<br>_‘Transaction Information and Status’._<br>Status Reason Information<br>Provides detailed information on the status<br>reason.<br>StsRsnInf<br>StatusReasonInformation12|

<!-- page 66 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP**|**-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.8|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R002 Identification of the type of party that_<br>_initiated the reject._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_orginating the status or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Orgtr<br>PartyIdentification135|
|2.9|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R004 Reason code for non-acceptance of the_<br>_Collection._<br>**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.<br>Rsn<br>StatusReason6Choice|
||1..1||**XML Tag**|xs:choice|
|2.10|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_See Message Element Specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4<br><br>|
|2.11|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Proprietary|**_SEPA Length_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_1_<br>_.._ _4_<br>Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.12|0..n|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105|
||||<br>**_SEPA Lenth_**|_1_<br>_105_|
|2.13|0..n|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Number Of Transactions Per Status|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>Number Of Transactions Per Status<br>Detailed information on the number of<br>transactions for each identical transaction status.<br>NbOfTxsPerSts|
||||**Type**|NumberOfTransactionsPerStatus5|
|3.0|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Original Payment Information And Status<br>Information concerning the original payment<br>information, to which the status report message<br>refers.<br>OrgnlPmtInfAndSts<br>OiilPtItti32|
|3.1|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Original Payment Information<br>Identification|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|rgnaaymennsrucon<br>Original Payment Information Identification<br>Unique identification, as assigned by the original<br>sending party, to unambiguously identify the<br>original payment information group.<br>OrgnlPmtInfId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 67 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP**|**-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.2|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original payment information group.<br>OrgnlNbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|3.3|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigit_**|Original Control Sum<br>Total of all individual amounts included in the<br>original payment information group, irrespective<br>of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>**_s_**<br>_2_|
||||**TotalDigits**|18|
|3.4|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Payment Information Status|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R001 Type of R-message._<br>**_e(s)_** _Either ‘Group Status’, ‘Payment Information_<br>_Status’ or ‘Transaction Status’ must be present_<br>_with the code "RJCT"._<br>Payment Information Status<br>Specifies the status of the payment information<br>group.<br>PmtInfSts<br>ExternalPaymentGroupStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_RJCT_**|_Rejected_|
|||||_Payment initiation or individual transaction_<br>_included in the payment initiation has been_<br>_rejected._|
|3.5|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _‘Status Reason Information’ must be present in_<br>_‘Original Group Information and Status’,_<br>_‘Original Payment Information and Status’ or_<br>_‘Transaction Information and Status’._<br>Status Reason Information<br>Provides detailed information on the status<br>reason|
||||**XML Tag**|.<br>StsRsnInf|
||||<br>**Type**|StatusReasonInformation12|
|3.6|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R002 Identification of the type of party that_<br>_initiated the reject._<br>**_e(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_orginating the status or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Orgtr|
||||<br>**Type**|PartyIdentification135|
|3.7|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R004 Reason code for non-acceptance of the_<br>_Collection._<br>**_e(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.<br>Rsn<br>StatusReason6Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 68 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP**|**-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.8|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_See Message Element Specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|3.9|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.10|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|3.11|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Number Of Transactions Per Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Number Of Transactions Per Status<br>Detailed information on the number of<br>transactions for each identical transaction status.<br>NbOfTxsPerSts<br>NumberOfTransactionsPerStatus5|
|3.12|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Transaction Information And Status<br>Provides information on the original transactions<br>to which the status report message refers.<br>TxInfAndSts|
||||**Type**|PaymentTransaction105|
|3.13|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R003 Specific reference of the PSP that_<br>_initiated the reject._<br>Status Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the reported status.<br>Usage: The instructing party is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>StsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.14|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Instruction Identification|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 69 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP**|**-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.15|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original End To End Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T015 Creditor’s reference of the Direct Debit_<br>_Transaction._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.16|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.17|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Transaction Status|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R001 Type of R-message._<br>**_(s)_** _‘Group Status’, Payment Information Status’ or_<br>_‘Transaction Status’ must be present with the_<br>_code "RJCT"._<br>Transaction Status<br>Specifies the status of a transaction, in a coded<br>form.<br>TxSts<br>ExternalPaymentTransactionStatus1Code|
||||**ISO Length**<br>**_SEPA Length_**|1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_RJCT_**|_Rejected_<br>_Payment instruction has been rejected._|
|3.18|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _‘Status Reason Information’ must be present in_<br>_‘Original Group Information and Status’,_<br>_‘Original Payment Information and Status’ or in_<br>_‘Transaction Information and Status’._<br>Status Reason Information<br>Provides detailed information on the status<br>|
||||**XML Tag**<br>|reason.<br>StsRsnInf<br>|
||||**Type**|StatusReasonInformation12|
|3.19|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information<br>++++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R002 Identification of the type of party that_<br>_initiated the reject._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_orginating the status or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Orgtr|
||||<br>**Te**|PartIdentification135|
|3.20|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information<br>++++Reason|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|y<br>_AT-R004 Reason code for non-acceptance._<br>**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.<br>Rsn<br>StatusReason6Choice|
||1..1||**yp**<br>**XML Tag**|xs:choice|

<!-- page 70 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP**|**-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.21|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information<br>++++Reason<br>+++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_See Message Element Specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4<br>_1_<br>_..4_|
|3.22|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information<br>++++Reason<br>+++++Proprietary|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.23|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information<br>++++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105|
||||**_SEPA Length_**|_1_<br>_.._ _105_|
|3.24|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Charges Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Charges Information<br>Provides information on the charges related to the<br>processing of the rejection of the instruction.<br>Usage: This is passed on for information<br>purposes only. Settlement of the charges will be<br>done separately.<br>ChrgsInf<br>Chares7|
|3.25|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Tracker Data|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|g<br>Tracker Data<br>Provides information on the tracking of the<br>interbank transaction related to the payment.<br>TrckrData<br>TrackerData1|
|3.26|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Acceptance Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm|
||||**Type**|ISODateTime|
|3.27|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Account Servicer Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lth_**|Account Servicer Reference<br>Unique reference, as assigned by the account<br>servicing institution, to unambiguously identify<br>the instruction.<br>AcctSvcrRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.28|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Clearing System Reference|**_eng_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 71 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP**|**-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.29|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of the received_<br>_DS-03 which is being rejected._<br>**_(s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.30|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDiits**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_5_<br>18|
|3.31|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Amount|**g**<br>**_SEPA Inclusive_**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_0_<br>**..**<br>_AT-T002 Amount of the Collection in euro._<br>Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.32|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt|
|3.33|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Collection Date|**Type**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>_AT-T013 Due date of the Collection._<br>Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|3.34|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Execution Date|**ISO Name**<br>**ISO Definition**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.|
|3.35|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**XML Tag**<br>**Type**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ReqdExctnDt<br>DateAndDateTime2Choice<br>_AT-E005 Identifier of the Creditor._<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.36|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|

<!-- page 72 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP**|**-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.37|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 Identification code of the Scheme._<br>_AT-M006 Transaction / Sequence Type._<br>_AT-T008 Category purpose of the Collection._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.38|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++PaymentMethod|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.39|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Mandate Related Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-M001 The Unique Mandate reference._<br>_AT-M010 The Placeholder for the electronic_<br>_signature data, if applicable._<br>_AT-M002 The Type of Mandate (paper, e-_<br>_Mandate)._<br>_AT-M004 The Identifier of the original Creditor_<br>_who issued the Mandate._<br>_AT-M005 The Unique Mandate reference as_<br>_given by the original Creditor who issued the_<br>_Mandate._<br>_AT-M007 The Reason for Amendment of the_<br>_Mandate._<br>_AT-M008 The Date of Signing of the Mandate._<br>_AT-M013 The Reference of the validation made_<br>_by the Debtor PSP (if present in DS-03)._<br>Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.40|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T012 Remittance information._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.41|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 Name of the Debtor Reference Party._<br>_AT-P007 Identification code of the Debtor_<br>_Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|3.42|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 Name of the Debtor._<br>_AT-P005 Address of the Debtor._<br>_AT-P004 Debtor identification code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|

<!-- page 73 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PS**|**P-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.43|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 Account number (IBAN) of the Debtor._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|3.44|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Debtor PSP (if_<br>_present in DS-03)._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.45|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|3.46|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Creditor PSP (if_<br>_present in DS-03)._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.47|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|3.48|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 Name of the Creditor._<br>_AT-E004 Address of the Creditor._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|3.49|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 Account number (IBAN) of the_<br>_Creditor._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|3.50|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 Name of the Creditor Reference Party._<br>_AT-E010 Identification code of the Creditor_<br>_Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|

<!-- page 74 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP**|**-to-Customer Direct Debit Reject**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.51|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The Purpose of the Collection._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.52|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|Customer Payment Status Report V10<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 75 -->

## **2.3.2 Message Element Specifications**

The reasons for a **Reject by the Creditor PSP, the Debtor PSP or the CSM** as present in the Rulebook are mapped to the ISO codes in the table below. Other ISO codes may be used when the Creditor PSP has rejected the message.

|**ISO Code**|**ISO Name**|**SEPA Reason as specified in the**<br>**Rulebook**|
|---|---|---|
|AC01|IncorrectAccountNumber|Account identifier incorrect (i.e.<br>invalid IBAN)|
|AC04|ClosedAccountNumber|Account closed|
|AC06|BlockedAccount|Account blocked<br>Account blocked for Direct Debit by<br>the Debtor|
|AG01|TransactionForbidden|Direct debit forbidden on this<br>account for regulatory reasons|
|AG02|InvalidBankOperationCode|Operation code/transaction<br>code/sequence type incorrect, invalid<br>file format<br>_Usage Rule_: To be used to indicate<br>an incorrect operation code<br>/transation code /sequence type.|
|AM04|InsufficientFunds|Insufficient funds|
|AM05|Duplication|Duplicate collection|
|BE01|InconsistentWithEndCustomer|Debtor’s name does not match with<br>the account holder's name.|
|BE05|UnrecognisedInitiatingParty|Identifier of the Creditor incorrect.|
|FF01|InvalidFileFormat|Operation/transaction code incorrect,<br>invalid file format<br>_Usage Rule_: To be used to indicate<br>an invalid file format|
|MD01|NoMandate|No Mandate|
|MD02|MissingMandatoryInfomationInMandate|Mandate data missing or incorrect|
|MD07|EndCustomerDeceased|Debtor deceased|
|MS02|NotSpecifiedReasonCustomerGenerated|Refusal by the Debtor|
|MS03|NotSpecifiedReasonAgentGenerated|Reason not specified|
|RC01|BankIdentifierIncorrect|PSP identifier incorrect (i.e. invalid<br>BIC)|
|RR01|MissingDebtorAccountOrIdentification|Regulatory Reason|
|RR02|MissingDebtorNameOrAddress|Regulatory Reason|

SEPA Direct Debit Core Customer-to-PSP IGs 2025 Version 1.0 Approved

<!-- page 76 -->

|**ISO Code**|**ISO Name**|**SEPA Reason as specified in the**<br>**Rulebook**|
|---|---|---|
|RR03|MissingCreditorNameOrAddress|Regulatory Reason|
|RR04|RegulatoryReason|Regulatory Reason|
|SL01|SpecificServiceOfferedByDebtorAgent|Due to specific Service offered by the<br>Debtor PSP.|
|DNOR|DebtorBankIsNotRegistered|Debtor PSP is not registered under<br>this BIC in the CSM|
|CNOR|CreditorBankIsNotRegistered|Creditor PSP is not registered under<br>this BIC in the CSM|

<!-- page 77 -->

## **3** **<u>LIST OF CHANGES IN THE SDD CORE C2PSP IMPLEMENTATION GUIDELINES</u> -** **<u>RELATIVE TO 2023 V1.1</u>**

## **_Note: This list is for informational purposes only. The changes included in the body of the document are the ones in effect_**

## **SYMBOLS USED**

1. Column one contains the identification number of the Change

2. Column two contains the reference(s) to the relevant Index Number

3. Column three contains the reference(s) to the relevant section or message element (including full path)

4. Column four contains a description of the change

5. Column five contains the type of change:

   - TYPO:  Typing and layout errors

   - CLAR:  Clarification of the text

   - CHAN:  Change or further alignment with Rulebook content

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
|1.||0.1 References|Inclusion of following references:<br>-<br>EPC153-22 EPC Guidance Document: Provision of<br>Addresses under the EPC Payment Schemes<br>-<br>EPC088-22 EPC Guidance Document – Improve<br>Transparency for Retail Payment End-Users|CHAN|
|2.||1.7 Change over date|Inclusion of note: As of 22 November 2026, only the use<br>of structured and hybrid addresses will be allowed (i.e.<br>the provision of unstructured addresses is no longer<br>allowed as from this date). For further details, please<br>see EPC Guidance Document “Provision of Addresses<br>under the EPC Payment Schemes”.|CHAN|
|**2.1**|**Custo**|**mer-to-PSP Direct Debit**|**Collection Dataset (DS-03)**||
|3.|<sup>2.21</sup>|Customer Direct Debit<br>Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory. At<br>least one occurrence of ‘Address line’ is mandatory.<br>UNSTRUCTURED: (As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed -<br>based on available information at the moment of<br>publication): At least one occurrence of ‘Address line’ is<br>mandatory. ‘Postal Address’ sub-elements other than<br>‘Address Line’ and ‘Country’ are forbidden.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed; it~~|CHAN|

<!-- page 78 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
||||~~is recommended when either the Debtor Agent or~~<br>~~Creditor Agent is a non-EEA SEPA PSP. If 'Address Line'~~<br>~~is not used, then at least 'Town Name' and 'Country'~~<br>~~must be used.~~||
|4.|<sup>2.37</sup>|Customer Direct Debit<br>Initiation V08<br>+Payment Information<br>++Creditor<br>+++Postal Address<br>++++Address Line|SEPA Usage Rule updated as follows:<br>“Up to two occurrences are allowed.”<br>~~Only two occurrences are allowed. If ‘Address Line’ is~~<br>~~used, then ‘Postal Address’ sub-elements other than~~<br>~~‘Country’ are forbidden. A combination of ‘Address Line’~~<br>~~and 'Country’ is allowed.~~|CHAN|
|5.|<sup>2.49</sup>|Customer Direct Debit<br>Initiation V08<br>+Payment Information<br>++Creditor Agent<br>+++Financial Institution<br>Identification<br>++++BICFI|Attribute alignment with rulebook (see bold text):<br>“AT-C002 The BIC code of the Creditor PSP**(only to be**<br>**provided if the Creditor PSP explicitly requests**<br>**this BIC and this Creditor PSP is located in a non-**<br>**EEA SEPA country or territory)**”|CLAR|
|6.|<sup>2.155</sup>|Customer Direct Debit<br>Initiation V08<br>+Payment Information<br>++Direct Debit Transaction<br>Information<br>+++Debtor Agent<br>++++Financial Institution<br>Identification<br>+++++BICFI|Attribute aligment with rulebook (see bold text):<br>“AT-D002 The BIC code of the Debtor PSP**(only to be**<br>**provided when the Creditor PSP explicitly requests**<br>**the BIC of the Debtor PSP whereby at least one of**<br>**the two PSPs is located in a non-EEA SEPA country**<br>**or territory)**.”|CLAR|
|7.|<sup>2.168</sup>|Customer Direct Debit<br>Initiation V08<br>+Payment Information<br>++Direct Debit Transaction<br>Information<br>+++Debtor<br>++++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory. At<br>least one occurrence of ‘Address line’ is mandatory.<br>UNSTRUCTURED: (As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed -<br>based on available information at the moment of<br>publication): At least one occurrence of ‘Address line’ is<br>mandatory. ‘Postal Address’ sub-elements other than<br>‘Address Line’ and ‘Country’ are forbidden. The use of<br>‘Country’ is mandatory when either the Debtor Agent or<br>Creditor Agent is located in a non-EEA SEPA country or<br>territory.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed it~~<br>~~is recommended when either the Debtor Agent or~~<br>~~Creditor Agent is a non-EEA SEPA PSP. If 'Address Line'~~<br>~~is not used, then at least 'Town Name' and 'Country'~~<br>~~must be used.~~|CHAN|
|EPA<br>8.|Direct D<br> <sup>2.184</sup>|ebit Core Customer-to<br>Customer Direct Debit<br>Initiation V08<br>+Payment Information<br>++Direct Debit Transaction<br>Information<br>+++Debtor<br>++++Postal Address|-PSP IGs 2025 Version 1.0 Approved<br>Pa<br>SEPA Usage Rule updated as follows:<br>“Up to two occurrences are allowed.”<br>~~Only two occurrences are allowed. If ‘Address Line’ is~~<br>~~used, then ‘Postal Address’ sub-elements other than~~<br>~~‘Country’ are forbidden. A combination of ‘Address Line’~~<br>~~and 'Country’ is allowed; it is recommended when either~~|ge 77<br>CHAN|

SEPA Direct Debit Core Customer-to-PSP IGs 2025 Version 1.0 Approved

<!-- page 79 -->

|**N°**|**#**|**Section / Message**<br>**Element**|<br>**Description**|**Type**|
|---|---|---|---|---|
|||+++++Address Line|~~Debtor Agent or Creditor Agent is a non-EEA SEPA PSP.~~||
|9.|<sup>2.186</sup>|Customer Direct Debit<br>Initiation V08<br>+Payment Information<br>++Direct Debit Transaction<br>Information<br>+++Debtor<br>++++Identification<br>+++++Organisation<br>Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of ‘Other’<br>is allowed.”|CHAN|
|10.|<sup>2.195</sup>|Customer Direct Debit<br>Initiation V08<br>+Payment Information<br>++Direct Debit Transaction<br>Information<br>+++Ultimate Debtor<br>++++Identification<br>+++++Organisation<br>Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of ‘Other’<br>is allowed.”|CHAN|
|**2.2 C**|**ustomer**|**-to-PSP Reversal Instr**|**uction for a Collection (Based on DS-07 and DS-03)**||
|11.||2.2.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘Type of “R” message’ in DS-07 is<br>implied by the ‘Message Name’, ‘pain.007.001.09’, the<br>‘Original Message Name Identification**must begin with**<br>**‘pain.008’ (the addition of a variant number and**<br>**version number is optional)****~~set to~~**<br>**~~‘pain.008.001.08’~~** and ‘Local Instrument’ under<br>‘Payment Type Information’ in ‘Original Transaction<br>Reference’ set to “Core” (SEPA Direct Debit – Core).”|CHAN|
|12.|<sup>2.2</sup>|Customer Payment Reversal<br>V09<br>+Original Group<br>Information<br>++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pain.008.001.08 is allowed~~. Must begin with<br>‘pain.008’. The addition of a variant number and version<br>number is optional.”|CHAN|
|13.  <br>**2.3 P**|<sup>3.48</sup><br>**SP-to-Cu**|Customer Payment Reversal<br>V09<br>+Original Payment<br>InformationAndReversal<br>++TransactionInformation<br>+++Original Transaction<br>Reference<br>++++Ultimate Creditor<br>**stomer Direct Debit Re**|Correction of typo (see bold text):<br>“AT-E007 Name of the Credit**or**Reference Party”<br>“AT-E010 Identification code of the Credit**or**Reference<br>Party”<br>**ject Dataset (Based on DS-05)**|TYPO|
|14.||2.3.1.|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘Type of “R” message’ in DS-05 is<br>implied by the ‘Message Name’, ‘pain.002.001.10’, the<br>‘Original Message Name Identification’**must begin**<br>**with ‘pain.008’ (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pain.008.001.08’~~**~~,~~‘Local Instrument’ under ‘Payment<br>Type Information’ in ‘Original Transaction Reference’ set<br>to “Core” (SEPA Direct Debit – Core) and ‘Group Status’,<br>‘Payment Information Status’ or ‘Transaction Status’ set<br>to “RJCT”.”|CHAN|

SEPA Direct Debit Core Customer-to-PSP IGs 2025 Version 1.0 Approved

<!-- page 80 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
|15.|<sup>2.2</sup>|Customer Payment Status<br>Report V10|SEPA Usage Rule updated as follows:|CHAN|
|||+Original Group<br>Information And Status<br>++Original Message Name<br>Identification|~~“Only pain.008.001.08 is allowed~~. Must begin with<br>‘pain.008’. The addition of a variant number and version<br>number is optional.”||
