---
document_id: g01-009
title: EPC — SEPA Credit Transfer Customer-to-PSP Implementation Guidelines (2025 v1.0)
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
source_url: https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC132-08%20SCT%20C2PSP%20IG%202025%20V1.0.pdf
format: pdf
page_count: 121
retrieved: '2026-12-10'
retrieval_status: OK
sha256: a2fbb49b9ab0cfd62f48dcf17ab9c5567313c4f435ca27e3bd5bd97c46a99982
converter: pymupdf4llm/2.0
tags:
- epc
- eu
- g01
- iso20022
- sepa
- specification
---

# EPC — SEPA Credit Transfer Customer-to-PSP Implementation Guidelines (2025 v1.0)

> **Publisher:** European Payments Council · **Jurisdiction:** EU · **Type:** specification · **Tier:** 1A · **Status:** in-force · **Date:** 2025-10-05  
> **Source:** <https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC132-08%20SCT%20C2PSP%20IG%202025%20V1.0.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 121 · **Original:** [g01-009-epc-sepa-credit-transfer-customer-to-psp-implementation-guid.pdf](../originals/g01-009-epc-sepa-credit-transfer-customer-to-psp-implementation-guid.pdf)  
> ISO 20022 pain.001 bulk credit transfer initiation and pain.002 status usage rules for SCT

---

<!-- page 1 -->

**Published on 30 September 2026**

**<u>Important update</u>**

**The EPC has decided to delay the end date for the unstructured address format, from 15 November 2026 (initially 22 November 2026) to a future still to be defined date. The new end date will be determined in due course based on market and payment industry developments.**

**Accordingly, the EPC will continue to support unstructured addresses beyond the previously announced deadline, and any reference to the 22 November 2026 deadline in this document should be disregarded.**

**SEPA Credit Transfer Scheme Customer-to-PSP Implementation Guidelines**

**EPC132-08 / 2025 Version 1.0 / Date issued:  28 November 2024 / Date effective:  5 October 2025 Public**

## **Abstract**

This document sets out the rules for implementing Version 1.1 of the 2025 SEPA Credit Transfer Rulebook based on the 2019 message version of the ISO 20022 standard.

_© 2025 Copyright European Payments Council (EPC) AISBL: Reproduction for non-commercial purposes is authorised, with acknowledgement of the source_

<!-- page 2 -->

# **TABLE OF CONTENTS**

|**0**<br>**DOCUMENT INFORMATION  … 2**|
|---|
|0.1 REFERENCES … 2|
|0.2 CHANGEHISTORY … 2|
|0.3 PURPOSE OFDOCUMENT … 3|
|**1**<br>**INTRODUCTION  … 4**|
|1.1 COVERAGE OF THESEPACUSTOMER-TO-PSP IMPLEMENTATIONGUIDELINES … 4|
|1.2 USE OF THESEGUIDELINES BY THE INSTRUCTING AND INSTRUCTED PARTIES … 6|
|1.3 NOTATIONCONVENTIONS … 7|
|1.4 CHARACTERSET … 8|
|1.5 GENERALMESSAGEELEMENTSPECIFICATIONS … 9|
|_1.5.1_<br>_BIC  … 9_|
|1.6 IMPLEMENTATION OFISO 20022 XMLRULES … 9|
|1.7 CHANGEOVERDATE … 9|
|**2**<br>**MANDATORY CUSTOMER-TO-PSP AND PSP-TO-CUSTOMER MESSAGES  … 10**|
|2.1 CUSTOMER-TO-PSP CREDITTRANSFERINFORMATION(DS-01)  … 10|
|_2.1.1_<br>_Use of the Customer Credit Transfer Initiation (pain.001.001.09)  … 10_|
|2.2 PSP-TO-CUSTOMERREJECTCREDITTRANSFERDATASET(BASED ONDS-03)  … 41|
|_2.2.1_<br>_Use of the Customer Payment Status Report (pain.002.001.10)  … 41_|
|_2.2.2_<br>_Message Element Specifications  … 53_|
|2.3 TRANSFERBACK OFRECEIVEDCREDITTRANSFER WITHOUTORIGINATORIBAN -BASED ON A|
|CUSTOMER-TO-PSP CREDITTRANSFERINFORMATION(DS-01)  … 54|
|_2.3.1_<br>_Use of the Customer Credit Transfer Initiation (pain.001.001.09)  … 54_|
|2.4 CUSTOMER-TO-PSP CREDITTRANSFERINFORMATION WITH USE OF THEEXTENDEDREMITTANCE<br>INFORMATION OPTION AS PERANNEXV ‘EXTENDEDREMITTANCEINFORMATION’OF THESCTRULEBOOK<br>(DS-01)  … 86|
|_2.4.1_<br>_Use of the Customer Credit Transfer Initiation (pain.001.001.09)  … 86_|
|**3**<br>**LIST**<br>**OF**<br>**CHANGES**<br>**IN**<br>**THE**<br>**CREDIT**<br>**TRANSFER**<br>**CUSTOMER-TO-PSP**<br>**IMPLEMENTATION GUIDELINES RELATIVE TO 2023 V1.1 … 118**|

<!-- page 3 -->

## **0** **<u>DOCUMENT INFORMATION</u>**

## **0.1 References**

This section lists relevant documents of interest.

||**Document**<br>**Number**|**Title**|**Issued by:**|
|---|---|---|---|
|[1]|EPC125-05|SEPA Credit Transfer Scheme Rulebook 2025<br>Version 1.1, including Annex V – Extended<br>Remittance Information to the SCT Rulebook<br>(document EPC 152-18)|EPC|
|[2]|-|ISO 20022 XML Credit Transfers and Related<br>Messages:<br>•<br>Initiation<br>Note: The 2025 IGs are based on the 2019 message<br>version of ISO 20022.|ISO 20022|
|[3]|ISO 3166|Country Codes|ISO|
|[4]|ISO 4217|Currency Code List|ISO|
|[5]|ISO 9362|Business Identifier Codes (BIC)|ISO|
|[6]|ISO 13616|IBAN: International PSP Account Number|ISO<sup>1</sup>|
|[7]|ISO 11649|Structured creditor reference to remittance<br>information|ISO|
|[8]|EPC217-08|SEPA Requirements for an Extended Character Set|EPC|
|[9]|EPC230-15|Clarification Paper on the Use of Slashes in<br>References, Identifications and Identifiers|EPC|
|[10]|EPC153-22|EPC Guidance Document: Provision of Addresses<br>under the EPC Payment Schemes|EPC|
|[11]|EPC088-22|EPC Guidance Document – Improve Transparency<br>for Retail Payment End-Users|EPC|

## **0.2 Change History**

|**Issue**<br>**number**|**Dated**|**Reason for revision**|
|---|---|---|
|V1.0|20060824|Approved under the authority of the EPC Plenary March 2006|
|V2.1|20060929|EPC Plenary approval 27 September 2006|
|V2.2|20061213|EPC Plenary approval 13 December 2006|
|V2.3|20070619|Approved by the EPC June Plenary 2007|
|V3.2|20080108|Approved by the September 2008 Plenary|

> 1 See also <u>https://www.swift.com/standards/data-standards/iban-international-bank-accountnumber</u>

<!-- page 4 -->

|V3.3|20091001|Approval by the September 2009 Plenary|
|---|---|---|
|V4.0|20091001|Approval by the September 2009 Plenary|
|V5.0|20101101|Approval by the September 2010 Plenary|
|V6.0|20111117|Approval by the September 2011 Plenary|
|V7.0|20121130|Approval by the September 2012 Plenary|
|V8.0|20141125|Approval by the October 2014 Plenary|
|2017 V1.0|20161103|Approval by the November 2016 Scheme Management Board|
|2019 V1.0|20181031|Approval by the October Scheme Management Board|
|2021 V1.0|20201029|Approval by the October Scheme Management Board|
|2023 V1.0|20220428|Approval by the April 2022 Scheme Management Board|
|2025 V1.0|20241031|Approval by the October 2024 Payment Scheme<br>Management Board (PSMB)|

## **0.3 Purpose of Document**

The objective of these Guidelines is to define the rules to be applied to the ISO 20022 XML message standards for the implementation of the SEPA Credit Transfers in the customer-to-Payment Service Provider (PSP) space.

**Note:** The term “bank” has been replaced by “PSP” in all the EPC SEPA payment scheme rulebooks and associated implementation guidelines to formally reflect the changes introduced by the Payment Services Directive (PSD) to the categories of institutions that can offer payment services, and the variety in PSP categories that are eligible to adhere to the EPC SEPA payment schemes. However, please note that in the context of ISO, the term “bank” is still used.

**Note:** The term ‘Customer’ is to be understood as ‘Payment Service User’ (PSU), meaning a natural or legal person making use of a payment service in the capacity of payer, payee, or both. Such person can take up the role of Originator and/or Beneficiary under the Scheme.

<!-- page 5 -->

## **1** **<u>INTRODUCTION</u>**

This document sets out the SEPA rules for implementing the credit transfer ISO 20022 XML initiation message standards. The SEPA Credit Transfer Scheme Rulebook defines data sets which are implemented in the relevant ISO 20022 XML message standard of which the following are covered:

|**SEPA Credit Transfer Scheme**<br>**Rulebook**|**ISO 20022 XML Message Standards**|
|---|---|
|DS-01_Customer-to-PSP Credit Transfer_<br>_Information_|Customer Credit Transfer Initiation<br>(pain.001.001.09)|
|DS-04_PSP-to-Customer Credit Transfer_<br>_Information_|Statements/advice ISO 20022 XML<br>standards are covered separately.|
|_Reject based on DS-03 for the PSP-to-_<br>_Customer reject_|Reject – Customer Payment Status<br>Report (pain.002.001.10)|

The Guidelines for the customer-to-PSP and PSP-to-customer XML message standards are mandatory. Only when the Originator PSP offers to its Originators the service of accepting and processing electronically bundled Customer-to-PSP Credit Transfer Instructions, the Originator PSP is obliged to accept at least but not exclusively the messages as described in these guidelines.

## **1.1 Coverage of the SEPA customer-to-PSP Implementation Guidelines**

The purpose of the SEPA customer-to-PSP Implementation Guidelines, hereafter referred to as the Guidelines, is to provide guidance on the use of the payment initiation ISO 20022 XML standards (the ‘pain’ messages) in initiating SEPA core payments as defined in the SEPA scheme rulebooks and supplemented by processing requirements.

The Guidelines are fully aligned to the SEPA core requirements when defined in the Rulebook and identify message elements needed for initiating SEPA payments while recognising message elements that may be available for use in Additional Optional Services (AOS), as shown below.

<!-- page 6 -->

<!-- Start of picture text -->
Global ISO 20022 XML Message Standards<br>Message  Message elements that  Message  Message<br>elements from  are mandatory in the  elements from  elements<br>the ISO  ISO messages or  the ISO  from ISO<br>messages  needed for Processing messages  messages<br>corresponding to  available for  not<br>Rulebook   use by AOS  applicable to<br>requirements within an EPC  SEPA<br>Governance<br>framework<br>EPC Implementation Guidelines for SEPA  To be  Not available<br>Core subset, identifying elements  developed and  for use in<br>- to be used as defined in ISO documented by  SEPA<br>AOS  payments<br>-<br>to be used with SEPA usage rules  Communities<br>(from or completing the Rulebook)<br>Note: yellow fields can be used in a<br>specific way for an AOS.<br>SEPA Payments<br><!-- End of picture text -->

Figure 1

These Guidelines define the SEPA Core Mandatory Subset<sup>2</sup> of the Global ISO 20022 XML standard that consists of message elements:

- required in the Rulebook as business requirements

- needed for processing by PSPs, clearing and settlement mechanisms and PSP customers

Elements needed for specific national regulatory requirements are not considered in these guidelines. They have to be dealt with at national level without being regarded as an AOS.

These message elements define the **SEPA core service** and are denoted by yellow shading in the message structures given in the following chapters. Only these elements are further detailed with relevant SEPA core requirements, such as the use of the message element, its components or the values that must be used. Usage rules, for example, may indicate limits on the number of repetitions, or code value restrictions, while format rules may be used to indicate the allowable combinations of components of a message element.

These Guidelines also recognise message elements and the usage rules in the ISO 20022 XML standard that may be available for use in an AOS, subject to a governance framework to be defined by the EPC. The definition and documentation of these message elements are a matter for the AOS communities involved. These message elements are denoted by white shading.

> 2 The SEPA Core Mandatory Subset is hereafter known as the SEPA core service.

<!-- page 7 -->

Where there are message elements that do not apply to SEPA payments, these are denoted with red shading in the right-most column of the message structures. To date, few such message elements have been identified.

- **1.2 Use of these Guidelines by the instructing and instructed parties**<sup>**3**</sup>

   - SEPA core payments are executed using messages only containing message elements defined as part of the SEPA Core Subset (shaded yellow in Figure 2).

   - Payments that include message elements that are defined and documented by AOS communities (shaded white/yellow in Figure 2) are considered as SEPA payments, but not as SEPA core payments.

   - It is the responsibility of the instructing customer and instructed PSP of the message to ensure that message elements defined for use in an AOS are only included in messages sent to AOS community members.

   - The instructed PSP receiving a message containing AOS message elements, but which is not a member of this AOS community, may ignore the information, that is, not use it for processing, nor forward it to the next party in the chain. The instructed PSP, however, may reject the message for this reason.

> 3 Instructing and instructed parties include CSMs.

<!-- page 8 -->

## **1.3 Notation Conventions**

The Guidelines are presented in a similar format than the one used in the ISO 20022 XML standard.

|**#**|**SEPA Mul**|**Message Element**|**SEPA C**|**ore Requirements**|
|---|---|---|---|---|
|1.00|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2|**_SEPA Usage Rule(s)_**<br>**_SEPA Format Rule(s)_**<br>**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>(Yellow: Message Ele<br>Core Service)|_(e.g. Mandatory)_<br>ment that is part of the SEPA|
||1..1||**XML Tag**<br>xs:ch|oice|
|1.01|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2<br>++++Sublevel 3|**_SEPA Rulebook_** <br>**_SEPA Usage Rule(s)_**<br>**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>(Yellow: Message El<br>Core Service)|_(Attribute used in Rulebook)_<br>(_e.g. Only ‘SEPA’ is allowed.)_<br>ement that is part of the SEPA|
||||**_SEPA Code restrict_**|**_ions_**|
||||**_SEPA_**<br>_SingleE_<br>_Paymen_<br>_Euro Pa_|_uroPaymentsArea_<br>_t must be executed following the Single_<br>_yments Area scheme._|
|1.02|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2<br>++++Sublevel 3|**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>(White: Message Ele<br>Service but is availa|ment that is not part of the Core<br>ble for use in a SEPA AOS)|
|1.0n|0..1|Message root<br>+Group Header<br>++Sublevel 1|**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>(Red: Message Elem<br>SEPA Payments)|ent that is not to be used in|

Figure 2

## Where:

- Column 1 indicates the message element Index number specific to these Implementation Guidelines. Components of message elements that are not allowed in SEPA payments or where no SEPA requirements are defined are not displayed in full as the ISO 20022 XML standard applies.

- Column 2 indicates the mandatory or optional status and the number of repetitions defined by the SEPA Core Requirements, e.g.:

   - 0..1 element is optional and may only be present once

   - `o` 0..n element is optional with unlimited repetition

<!-- page 9 -->

- 1..1 element is mandatory and must be present exactly once

- `o` 1..n element is mandatory with unlimited repetition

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

## **1.4 Character Set**

The character set issue centres on the use of the full set characters in the message elements. Two considerations are:

- While PSPs and their customers must be allowed to use the character set currently in use at national level,

- PSPs and their customers throughout SEPA cannot be required to support the full character set used in SEPA countries.

Therefore:

<!-- page 10 -->

- The ISO 20022 XML messages allow for the full range of global language requirements (UTF-8).

- PSPs and their customers must be able to support the Latin character set commonly used in international communication, as follows: a b c d e f g h i j k l m n o p q r s t u v w x y z A B C D E F G H I J K L M N O P Q R S T U V W X Y Z 0 1 2 3 4 5 6 7 8 9 / - ? : ( ) . , '  + Space

- References, identifications and identifiers must respect the following [9]:

   - Content is restricted to the Latin character set as defined above

   - Content must not start or end with a ‘/’

   - Content must not contain ‘//’s

Note: When a slash is used as delimiter between the attribute number (AT-XXXX) or code (ABCD) and the data content, no space is allowed directly after this slash.

However, there may be bilateral or multilateral agreements to support one or more sets of characters beyond the Latin character set referred to above.

- **1.5 General Message Element Specifications**

## **1.5.1 BIC**

The BIC used to identify financial institutions (Agents in the ISO 20022 XML standards) may be either BIC 11 or BIC 8.

## **1.6 Implementation of ISO 20022 XML rules**

This document should be read in conjunction with the ISO 20022 XML message standards.

## **1.7 Change Over Date**

As from the change-over date, receiving PSPs may only receive messages, including the r-messages, in the new version.

**Note: As of 22 November 2026, only the use of structured and hybrid addresses will be allowed (i.e. the provision of unstructured addresses is no longer allowed as from this date). For further details, please see EPC Guidance Document “Provision of Addresses under the EPC Payment Schemes” [10].**

<!-- page 11 -->

## **2** **<u>MANDATORY CUSTOMER-TO-PSP AND PSP-TO-CUSTOMER MESSAGES</u>**

## **2.1 Customer-to-PSP Credit Transfer Information (DS-01)**

## **2.1.1 Use of the Customer Credit Transfer Initiation (pain.001.001.09)**

The message is used to transport the customer-to-PSP Credit Transfer Information sent by the Originator to the Originator PSP.

The message caters for bulk and single payment instructions.

## **Specific usage notes:**

- In case the transaction is a transfer back related to an earlier executed SEPA Credit Transfer (SCT) Transaction (as per ‘Remarks’ under DS-01 in the SCT rulebook), the ‘Purpose’ element must be populated with “RRCT”

   - (Reimbursement Received Credit Transfer) or another code meaningful for identifying the SCT as a transfer back.

- In case the transaction is the result of a received Request-to-Pay (RTP) message, the 'Purpose' element must be populated with “RRTP” (Related to a Request-to-Pay (RTP)). Further details on RTP are to be found in the SRTP documentation.

<!-- page 12 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Customer Credit Transfer Initiation V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Customer Credit Transfer Initiation V09<br>Scope<br>The CustomerCreditTransferInitiation message is<br>sent by the initiating party to the forwarding<br>agent or debtor agent. It is used to request<br>movement of funds from the debtor account to a<br>creditor.<br>CstmrCdtTrfInitn<br>CustomerCreditTransferInitiationV09|
|1.0|1..1|Customer Credit Transfer Initiation V09<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader85|
|1.1|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|1.2|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Creation Date Time|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn<br>|
||||**Type**|Authorisation1Choice|
|1.4|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Number Of Transactions|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|**_le(s)_** _The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 13 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.5|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Control Sum|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**|**_le(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>_The fractional part has a maximum of two digits._<br>Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>**_ts_**<br>_2_|
||||<br>**TotalDigits**|<br><br>18|
|1.6|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Initiating Party<br>Party that initiates the payment.<br>Usage: This can either be the debtor or the party<br>that initiates the credit transfer on behalf of the<br>debtor.<br>InitgPty<br>PartyIdentification135|
|1.7|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Name|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _'Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|1.8|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|1.9|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|1.10|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|1.11|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Identification<br>++++Private Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||**Type**|PersonIdentification13|
|1.12|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 14 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.13|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|1.14|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Forwarding Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Forwarding Agent<br>Financial institution that receives the instruction<br>from the initiating party and forwards it to the<br>next agent in the payment chain for execution.<br>FwdgAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..n|Customer Credit Transfer Initiation V09<br>+Payment Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Information<br>Set of characteristics that applies to the debit side<br>of the payment transactions included in the credit<br>transfer initiation.<br>PmtInf|
||||**Type**|PaymentInstruction30|
|2.1|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Information Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Payment Information Identification<br>Unique identification, as assigned by a sending<br>party, to unambiguously identify the payment<br>information group within the message.<br>PmtInfId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.2|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Method|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Only "TRF" is allowed._<br>Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>|
||||**Type**|PaymentMethod3Code|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_TRF_**|_CreditTransfer_<br>_Transfer of an amount of money in the books of_|
|||||_the account servicer._|
|2.3|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Batch Booking|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _If present and contains ‘true’, batch booking is_<br>_requested. If present and contains ‘false’,_<br>_booking per transaction is requested._<br>_If element is not present, pre-agreed customer-_<br>_to-PSP conditions apply._<br>Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg|
||||**Type**|BatchBookingIndicator|
|2.4|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Number Of Transactions|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|**_(s)_** _Mandatory_<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>Number Of Transactions<br>Number of individual transactions contained in<br>the payment information group.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 15 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.5|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Control Sum|**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**|**_e(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>_The fractional part has a maximum of two digits._<br>Control Sum<br>Total of all individual amounts included in the<br>group, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>**_ts_**<br>_2_<br>18|
|2.6|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _‘Payment Type Information’ must be present_<br>_either here or under ‘Credit Transfer_<br>_Transaction Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||**Type**|PaymentTypeInformation26|
|2.7|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Instruction Priority|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _If present, pre-agreed customer-to-PSP_<br>_conditions apply._<br>Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>Priority2Code|
|2.8|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Usage is recommended._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||||**Type**|ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|2.9|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 Identification code of the Scheme._<br>**_e(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_|
|||||_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|2.10|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text|
||||**ISO Length**<br>**_SEPA Length_**|1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 16 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.11|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm<br>|
||||**Type**|LocalInstrument2Choice|
||1..1||**XML Tag**|xs:choice|
|2.12|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.13|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.14|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 Category purpose of the Credit_<br>_Transfer_<br>**_(s)_** _Depending on the agreement between the_<br>_Originator and the Originator PSP, ‘Category_<br>_Purpose’ may be forwarded to the Beneficiary_<br>_PSP._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp<br>CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|
|2.15|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.16|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 17 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.17|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Requested Execution Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T013 The Requested Execution Date of the_<br>_SEPA Credit Transfer instruction._<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
||1..1||**XML Tag**|xs:choice|
|2.18|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Requested Execution Date<br>+++Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date<br>Specified date.<br>Dt<br>ISODate|
|2.19|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Requested Execution Date<br>+++DateTime|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date Time<br>Specified date and time.<br>DtTm<br>ISODateTime|
|2.20|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Pooling Adjustment Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Pooling Adjustment Date<br>Date used for the correction of the value date of a<br>cash pool movement that has been posted with a<br>different value date.<br>PoolgAdjstmntDt<br>ISODate|
|2.21|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>PartyIdentification135|
|2.22|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P001 Name of the Originator_<br>**_e(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|

<!-- page 18 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.23|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P005 Address of the Originator_<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden. The use of ‘Country’ is_<br>_mandatory when either the Debtor Agent or_<br>_Creditor Agent is located in a non-EEA SEPA_<br>_country or territory._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.24|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.25|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_..70_|
|2.26|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Sub Department|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.27|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.28|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lth_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.29|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Building Name|**_eng_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 19 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.30|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.31|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.32|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Room|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.33|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.34|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.35|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Town Location Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.36|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.37|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.38|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 20 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.39|0..2|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70|
||||**_SEPA Length_**|_1_<br>_..70_|
|2.40|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Identification|<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|<br>_AT-P004 Originator Identification Code_<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.41|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||<br>**Type**|OrganisationIdentification29|
|2.42|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either 'Date and Place of Birth' or one occurence_<br>_of 'Other' is allowed_<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||<br>**Type**|PersonIdentification13|
|2.43|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>|
||||**Pattern**|[A-Z]{2,2}|
|2.44|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
||||**Type**|Contact4|
|2.45|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Te**|CashAccount38|
|2.46|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Identification|**yp**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id<br>AccountIdentification4Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 21 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.47|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Identification<br>++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|_AT-D001 The IBAN of the account of the_<br>_Originator_<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier<br>|
||||**Pattern**|[A-Z]{2,2}[0-9]{2,2}[a-zA-Z0-9]{1,30}|
|2.48|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr|
||||**Type**|GenericAccountIdentification1|
|2.49|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Type<br>Specifies the nature, or use of the account.<br>Tp<br>CashAccountType2Choice|
|2.50|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|
|2.51|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 22 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.52|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Proxy|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P003 The Proxy/alias of the account of the_<br>_Originator._<br>**_(s)_** _AT-P003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned._<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.<br>Prxy|
||||**Type**|ProxyAccountIdentification1|
|2.53|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.54|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _Either 'BICFI' or ‘Other/Identification’ must be_<br>_used._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.|
||||**XML Tag**|FinInstnId|
||||<br>**Type**|FinancialInstitutionIdentification18|
|2.55|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++BICFI|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-D002 The BIC code of the Originator PSP._<br>BICFI<br>Code allocated to a financial institution by the<br>ISO 9362 Registration Authority as described in<br>ISO 9362 "Banking - Banking<br>telecommunication messages - Business identifier<br>code (BIC)".<br>BICFI<br>BICFIDec2014Identifier<br>[A-Z0-9]{4,4}[A-Z]{2,2}[A-Z0-9]{2,2}([A-<br>Z0-9]{3,3}){0,1}|
|2.56|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Clearing System Member Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System Member Identification<br>Information used to identify a member within a<br>clearing system.<br>ClrSysMmbId<br>ClearingSystemMemberIdentification2|
|2.57|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++LEI|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|LEI<br>Legal entity identifier of the financial institution.<br>LEI<br>LEIIdentifier<br>[A-Z0-9]{18,18}[0-9]{2,2}|

<!-- page 23 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.58|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Name<br>Name by which an agent is known and which is<br>usually used to identify that agent.<br>Nm<br>Max140Text<br>1<br>**..** 140<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _140_|
|2.59|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.60|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an agent, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>|
|||++++Other|**Type**|GenericFinancialIdentification1|
|2.61|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Other<br>+++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Only "NOTPROVIDED" is allowed._<br>Identification<br>Unique and unambiguous identification of a<br>person.<br>Id<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.62|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Scheme Name<br>Name of the identification scheme.<br>SchmeNm<br>FinancialIdentificationSchemeName1Choice|
|||+++++Scheme Name|||
|2.63|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Other<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Issuer<br>Entity that assigns the identification.<br>Issr<br>Max35Text<br>1<br>**..** 35<br><br>|
|||+++++Issuer|**_SEPA Length_**|_1_<br>_.._ _35_|
|2.64|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId<br>BranchData3|
|2.65|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|

<!-- page 24 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.66|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Instruction For Debtor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Instruction For Debtor Agent<br>Further information related to the processing of<br>the payment instruction, that may need to be<br>acted upon by the debtor agent, depending on<br>agreement between debtor and the debtor agent.<br>Usage: when present, then the instructions for the<br>debtor agent apply for all credit transfer<br>transaction information occurrences, present in<br>the payment information.<br>InstrForDbtrAgt<br>Max140Text<br>1<br>**..** 140<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _140_|
|2.67|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>PartyIdentification135|
|2.68|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P006 Name of the Originator Reference_<br>_Party_<br>**_(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.69|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr|
||||**Type**|PostalAddress24|
|2.70|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P007 Identification code of the Originator_<br>_Reference Party_<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.71|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||<br>**Type**|OrganisationIdentification29|
|2.72|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 25 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.73|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.74|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
||||**Type**|Contact4|
|2.75|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Charge Bearer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restr_**<br>|**_(s)_** _Only "SLEV" is allowed._<br>_It is recommended that this element be specified_<br>_at ‘Payment Information’ level._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>ChrgBr<br>ChargeBearerType1Code<br>**_ictions_**<br>|
||||**_SLEV_**|_FollowingServiceLevel_|
|||||_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|2.76|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Charges Account|**ISO Name**<br>**ISO Definition**|Charges Account<br>Account used to process charges associated with<br>a transaction.|
||||**XML Tag**|Usage: Charges account should be used when<br>charges have to be booked to an account different<br>from the account identified in debtor's account.<br>ChrgsAcct|
||||<br>**Type**|CashAccount38|
|2.77|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Charges Account Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Charges Account Agent<br>Agent that services a charges account.<br>Usage: Charges account agent should only be<br>used when the charges account agent is different<br>from the debtor agent.<br>ChrgsAcctAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.78|1..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Credit Transfer Transaction Information<br>Provides information on the individual<br>transaction(s) included in the message.<br>CdtTrfTxInf<br>CreditTransferTransaction34|
|2.79|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Identification<br>Set of elements used to reference a payment<br>instruction.<br>PmtId<br>PaymentIdentification6|

<!-- page 26 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.80|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification<br>++++Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Instruction Identification<br>Unique identification as assigned by an<br>instructing party for an instructed party to<br>unambiguously identify the instruction.<br>Usage: The instruction identification is a point to<br>point reference that can be used between the<br>instructing party and the instructed party to refer<br>to the individual instruction. It can be included in<br>several messages related to the instruction.<br>InstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.81|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification<br>++++End To End Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s Reference of the_<br>_Credit Transfer Instruction._<br>End To End Identification<br>Unique identification assigned by the initiating<br>party to unambiguously identify the transaction.<br>This identification is passed on, unchanged,<br>throughout the entire end-to-end chain.<br>Usage: The end-to-end identification can be used<br>for reconciliation or to link tasks relating to the<br>transaction. It can be included in several<br>messages related to the transaction.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.82|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification<br>++++UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>|
|||||f0-9]{3}-[a-f0-9]{12}|
|2.83|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _'Payment Type Information' must be present_<br>_either here or directly under ‘Payment_<br>_Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation26|
|2.84|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>Priority2Code|
|2.85|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Service Level|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Usage is recommended._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||1..1||**Type**<br>**XML Tag**|ServiceLevel8Choice<br>xs:choice|

<!-- page 27 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.86|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Service Level<br>+++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 Identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_<br>|
|||||_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|2.87|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Service Level<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.88|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Local Instrument|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm|
||||<br>**Type**|LocalInstrument2Choice|
||1..1||**XML Tag**|xs:choice|
|2.89|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Local Instrument<br>+++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.90|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Local Instrument<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.91|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Category Purpose|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>**_(s)_** _Depending on the agreement between the_<br>_Originator and the Originator PSP, ‘Category_<br>_Purpose’ may be forwarded to the Beneficiary_<br>_PSP._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp<br>CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 28 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.92|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Category Purpose<br>+++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.93|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Category Purpose<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.94|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||<br>**Type**|AmountType4Choice|
||1..1||**XML Tag**|xs:choice|
|2.95|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Amount<br>++++Instructed Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rl_**|_AT-T002 Amount of the Credit Transfer in Euro._<br>**_e(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._|
||||**_ue(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Instructed Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>InstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>|
||||**_SEPA FractDigit_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_s_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|2.96|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Amount<br>++++Equivalent Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Equivalent Amount<br>Amount of money to be moved between the<br>debtor and creditor, expressed in the currency of<br>the debtor's account, and the currency in which<br>the amount is to be moved.<br>EqvtAmt<br>EquivalentAmount2|
|2.97|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Exchange Rate Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Exchange Rate Information<br>Provides details on the currency exchange rate<br>and contract.<br>XchgRateInf<br>ExchangeRate1|
|2.98|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Charge Bearer|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only "SLEV" is allowed._<br>_It is recommended that this element be specified_<br>_at ‘Payment Information’ level._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>ChrgBr<br>ChargeBearerType1Code|

<!-- page 29 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_SLEV_**|_FollowingServiceLevel_<br>_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|2.99|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Cheque Instruction<br>Set of elements needed to issue a cheque.<br>ChqInstr<br>|
|||+++ChequeInstruction|**Type**|Cheque11|
|2.100|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>PartyIdentification135|
|2.101|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-P006 Name of the Originator Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140|
||||<br>**_SEPA Lenth_**|_1_<br>_70_|
|2.102|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr|
|||++++Postal Address|<br>**Type**|PostalAddress24|
|2.103|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P007 Identification Code of the Originator_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.104|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.|
|||+++++Organisation Identification|**XML Tag**|OrgId|
||||**Type**|OrganisationIdentification29|
|2.105|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.|
|||+++++Private Identification|**XML Tag**|PrvtId|
||||<br>**Type**|PersonIdentification13|
|2.106|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 30 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.107|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>|
|||++++ContactDetails|**Type**|Contact4|
|2.108|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 1|**ISO Name**<br>**ISO Definition**|Intermediary Agent 1<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If more than one intermediary agent is<br>present, then IntermediaryAgent1 identifies the<br>agent between the DebtorAgent and the<br>IntermediaryAgent2.|
||||**XML Tag**|IntrmyAgt1|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|2.109|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 1Account<br>Unambiguous identification of the account of the<br>intermediary agent 1 at its servicing agent in the<br>payment chain.<br>IntrmyAgt1Acct|
||||**Type**|CashAccount38|
|2.110|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 2|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 2<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If more than two intermediary agents are<br>present, then IntermediaryAgent2 identifies the<br>agent between the IntermediaryAgent1 and the<br>IntermediaryAgent3.<br>IntrmyAgt2|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|2.111|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 2Account<br>Unambiguous identification of the account of the<br>intermediary agent 2 at its servicing agent in the<br>payment chain.<br>IntrmyAgt2Acct|
||||**Type**|CashAccount38|
|2.112|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 3<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If IntermediaryAgent3 is present, then it<br>identifies the agent between the<br>IntermediaryAgent 2 and the CreditorAgent.<br>IntrmyAgt3|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.113|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 3Account<br>Unambiguous identification of the account of the<br>intermediary agent 3 at its servicing agent in the<br>payment chain.<br>IntrmyAgt3Acct|
||||<br>**Type**|CashAccount38|
|2.114|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Ta**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_e(s)_** _Only 'BICFI' is allowed._<br>_If the BIC is not indicated 'Creditor Agent'_<br>_structure is not to be used._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtAt|
||||**g**<br>**Type**|rg<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 31 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.115|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|2.116|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>PartyIdentification135|
|2.117|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-E001 Name of the Beneficiary._<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140|
||||**_SEPA Length_**|_1_<br>_.._ _70_|
|2.118|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E004 The address of the Beneficiary._<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>|
||||**Type**|PostalAddress24|
|2.119|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.120|0..1|<br>Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 32 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.121|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.122|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.123|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.124|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br><br>|
|||+++++Building Name|**_SEPA Length_**|_1_<br>_.._ _35_|
|2.125|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_..70_|
|2.126|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Post Box|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.127|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70|
|||+++++Room|**_SEPA Length_**|_1_<br>_.._ _70_|
|2.128|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.129|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 33 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.130|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Town LocationName|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.131|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|2.132|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Country Sub Division|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.133|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|
|2.134|0..2|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Address Line|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|**_le(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _70_|
|2.135|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E005 Beneficiary Identification Code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.136|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**|**_le(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.|
|||+++++Organisation Identification|**XML Tag**|OrgId|
||||<br>**Type**|OrganisationIdentification29|
|2.137|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Identification<br>+++++Private Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 34 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.138|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.139|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>|
|||++++ContactDetails|**Type**|Contact4|
|2.140|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|2.141|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id<br>|
||||**Type**|AccountIdentification4Choice|
||1..1||**XML Tag**|xs:choice|
|2.142|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification<br>+++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier<br>|
||||**Pattern**|[A-Z]{2,2}[0-9]{2,2}[a-zA-Z0-9]{1,30}|
|2.143|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr|
|||+++++Other|<br>**Type**|GenericAccountIdentification1|
|2.144|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Type<br>Specifies the nature, or use of the account.<br>Tp<br>CashAccountType2Choice|

<!-- page 35 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.145|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|
|2.146|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_..70_|
|2.147|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Proxy|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>_AT-E003 The Proxy/alias of the account of the_<br>_Beneficiary._<br>**_(s)_** _AT-E003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned._<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.<br>Prxy<br>ProxAccountIdentification1|
|2.148|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>PartyIdentification135|

<!-- page 36 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.149|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-E007 Name of the Beneficiary Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.150|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.151|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Ta**|_AT-E010 Identification Code of the Beneficiary_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**g**<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.152|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Identification<br>|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>|
|||+++++Organisation Identification|**XML Tag**|OrgId|
||||**Type**|OrganisationIdentification29|
|2.153|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.|
|||+++++Private Identification|**XML Tag**|PrvtId|
||||**Type**|PersonIdentification13|
|2.154|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode|
||||**Pattern**|[A-Z]{2,2}|
|2.155|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
|||++++ContactDetails|**Type**|Contact4|
|2.156|0..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Instruction For Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instruction For Creditor Agent<br>Further information related to the processing of<br>the payment instruction, provided by the<br>initiating party, and intended for the creditor<br>agent.<br>InstrForCdtrAgt|
||||<br>**Type**|InstructionForCreditorAgent1|

<!-- page 37 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.157|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Instruction For Debtor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Instruction For Debtor Agent<br>Further information related to the processing of<br>the payment instruction, that may need to be<br>acted upon by the debtor agent, depending on<br>agreement between debtor and the debtor agent.<br>InstrForDbtrAgt<br>Max140Text<br>1<br>**..** 140|
||||**_SEPA Length_**|_1_<br>_..140_|
|2.158|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Purpose|<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|<br>_AT-T007 Purpose of the Credit Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers,<br>that is initiating party, (ultimate) debtor,<br>(ultimate) creditor to provide information<br>concerning the nature of the payment. Purpose is<br>a content element, which is not used for<br>processing by any of the agents involved in the<br>payment chain.<br>Purp|
||||**Type**|Purpose2Choice|
||1..1||**XML Tag**|xs:choice|
|2.159|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Purpose<br>++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_(s)_** _In case the transaction is a transfer back related_<br>_to an earlier executed SEPA Credit Transfer_<br>_(SCT) Transaction, the code must be "RRCT" or_<br>_another code meaningful for identifying the SCT_<br>_as a transfer back._<br>_"RRTP" must be used if the SCT is the result of a_<br>_received Request-to-Pay message._<br>Code<br>Underlying reason for the payment transaction, as<br>published in an external purpose code list.<br>Cd<br>ExternalPurpose1Code<br>1<br>**..** 4|
||||**_SEPA Lenth_**|_1_<br>_4_|
|2.160|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Purpose<br>++++Proprietary|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Proprietary<br>Purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.161|0..<br>10|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Regulatory Reporting|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Regulatory Reporting<br>Information needed due to regulatory and<br>statutory requirements.<br>RgltryRptg<br>RegulatoryReporting3|
|2.162|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Tax|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax<br>Provides details on the tax.<br>Tax<br>TaxInformation8|
|2.163|0..<br>10|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Related Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Related Remittance Information<br>Provides information related to the handling of<br>the remittance information by any of the agents in<br>the transaction processing chain.<br>RltdRmtInf<br>RemittanceLocation7|

<!-- page 38 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.164|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance Information sent by the_<br>_Originator to the Beneficiary in the Credit_<br>_Transfer Instruction._<br>**_le(s)_** _Either ‘Structured’ or ‘Unstructured’ may be_<br>_present_<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|2.165|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Unstructured|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Only one occurrence of ‘Unstructured’ is_<br>_allowed._<br>_‘Unstructured’ may carry structured remittance_<br>_information, as agreed between the Originator_<br>_and the Beneficiary._<br>_If the commercial trade name of the payee is_<br>_different from its legal name (AT-E001 The name_<br>_of the Beneficiary), then the commercial trade_<br>_name must be provided here. The location of_<br>_where the transaction took place (if different_<br>_from AT-E004 The address of the Beneficiary) as_<br>_well as the transaction date and time can also be_<br>_provided here. Each piece of information must be_<br>_followed by a slash to clearly differentiate from_<br>_the other information included under this data_<br>_element (a special character other than a slash_<br>_can be used instead (e.g., “+”) in case the slash_<br>_is used for other purposes). [Example: The_<br>_Shopping Paradise/Boulevard des Marchands_<br>_123/2020-12-24T11:37/Purchase Nr_<br>_1234567890AZ - Merry Christmas.] For further_<br>_information, please refer to “EPC088-22 EPC_<br>_Guidance Document – Improve Transparency for_<br>_Retail Payment End-Users”._<br>Unstructured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in an<br>unstructured form.<br>Ustrd<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|
|2.166|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only one occurrence of ‘Structured’ is allowed._<br>_‘Structured’ can be used, provided the tags and_<br>_the data within the ‘Structured’ element (i.e._<br>_excluding <Strd> and </Strd>) do not exceed_<br>_140 characters in length._<br>Structured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in a<br>structured form.<br>Strd<br>StructuredRemittanceInformation16|

<!-- page 39 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.167|0..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++ReferredDocumentInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Information<br>Provides the identification and the content of the<br>referred document.<br>RfrdDocInf<br>ReferredDocumentInformation7|
|2.168|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++ReferredDocumentAmount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Amount<br>Provides details on the amounts of the referred<br>document.<br>RfrdDocAmt<br>RemittanceAmount2|
|2.169|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _When present, the Debtor PSP is not obliged to_<br>_validate the reference information._<br>_When used both ‘Type’ and ‘Reference’ must be_<br>_present._<br>Creditor Reference Information<br>Reference information provided by the creditor to<br>allow the identification of the underlying<br>documents.<br>CdtrRefInf|
||||**Type**|CreditorReferenceInformation2|
|2.170|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>Type<br>Specifies the type of creditor reference.<br>Tp<br>CreditorReferenceType2|
|2.171|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Code Or Proprietary<br>Coded or proprietary format creditor reference<br>type.<br>CdOrPrtry<br>CreditorReferenceType1Choice|
||1..1||**XML Tag**|xs:choice|
|2.172|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary<br>++++++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only "SCOR" is allowed._<br>Code<br>Type of creditor reference, in a coded form.<br>Cd<br>DocumentType3Code|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SCOR_**|_StructuredCommunicationReference_<br>_Document is a structured communication_<br>_reference provided by the creditor to identify the_<br>_referred transaction._|
|2.173|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary<br>++++++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Creditor reference type, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 40 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custome**|**r-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.174|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Issuer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if ‘Reference’ is populated with an_<br>_identifier issued or governed by a known_<br>_institution. E.g. “ISO” should be mentioned here_<br>_if ‘Reference’ is populated with a RF Creditor_<br>_Reference (ISO 11649)._<br>Issuer<br>Entity that assigns the credit reference type.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.175|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>_If a Creditor Reference contains a check digit,_<br>_the receiving PSP is not required to validate this._<br>_If the receiving PSP validates the check digit and_<br>_if this validation fails, the PSP may continue its_<br>_processing and send the transaction to the next_<br>_party in the chain._<br>_RF Creditor Reference must be used (ISO 11649)_<br>_in case “ISO” is mentionded under ‘Issuer'._<br>Reference<br>Unique reference, as assigned by the creditor, to<br>unambiguously refer to the payment transaction.<br>Usage: If available, the initiating party should<br>provide this reference in the structured remittance<br>information, to enable reconciliation by the<br>creditor upon receipt of the amount of money.<br>If the business context requires the use of a<br>creditor reference or a payment remit<br>identification, and only one identifier can be<br>passed through the end-to-end chain, the<br>creditor's reference or payment remittance<br>identification should be quoted in the end-to-end<br>transaction identification.<br>Ref<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.176|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Invoicer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Invoicer<br>Identification of the organisation issuing the<br>invoice, when it is different from the creditor or<br>ultimate creditor.<br>Invcr<br>PartyIdentification135|
|2.177|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Invoicee<br>Identification of the party to whom an invoice is<br>issued, when it is different from the debtor or<br>ultimate debtor.<br>Invcee|
|||+++++Invoicee|**Type**|PartyIdentification135|
|2.178|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Tax Remittance|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax Remittance<br>Provides remittance information about a payment<br>made for tax-related purposes.<br>TaxRmt<br>TaxInformation7|

<!-- page 41 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Custom**|**er-to-PSP Credit Transfer Information**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.179|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++GarnishmentRemittance|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Garnishment Remittance<br>Provides remittance information about a payment<br>for garnishment-related purposes.<br>GrnshmtRmt<br>Garnishment3|
|2.180|0..3|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Additional Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Remittance Information<br>Additional information, in free text form, to<br>complement the structured remittance<br>information.<br>AddtlRmtInf<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|
|2.181|0..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|3.0|0..n|Customer Credit Transfer Initiation V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 42 -->

## **2.2 PSP-to-Customer Reject Credit Transfer Dataset (based on DS-03)**

**Caution** : These Guidelines are not sufficient to fully implement this message and require additional information under bilateral agreement between the customer and its PSP. The Rulebook in addition does not specify the dataset requirements.

## **2.2.1 Use of the Customer Payment Status Report (pain.002.001.10)**

The code “RJCT” (Rejected) must be used in ‘Group Status’, or ‘Payment Information Status’ or ‘Transaction Status’, to transport the Credit Transfer Reject instruction between the PSPs and their remitting customers.

The message caters for bulk and single reject instructions.

**Note:** The message caters also for reject instructions of SEPA Credit Transfers with Extended Remittance Information (ERI) whereby only AT-T010 ‘The unstructured Remittance Information sent by the Originator to the Beneficiary in the SEPA Credit Transfer Instruction’ will be forwarded.

**Note** : Attribute AT-R001 ‘The Type of R-message’ in DS-03 is implied by the ‘Message Name’, ‘pain.002.001.10’, the ‘Original Message Name Identification’ must begin with ‘pain.001’ (the addition of a variant number and version number is optional), ‘Group Status’ or ‘Payment Information Status’ or ‘Transaction Status’ set to “RJCT” and in case of an ERI transaction ‘Local Instrument/Code’ set to “PERI” (Payment with ERI).

**Note** : Attribute AT-R005 ‘The Settlement Date for the Return’ is not applicable to reject instructions.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-01 or DS-02 attributes.

<!-- page 43 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-t**|**o-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Customer Payment Status Report V10|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Customer Payment Status Report V10<br>Scope<br>The CustomerPaymentStatusReport message is<br>sent by an instructed agent to the previous party<br>in the payment chain. It is used to inform this<br>party about the positive or negative status of an<br>instruction (either single or file). It is also used to<br>report on a pending instruction.<br>CstmrPmtStsRpt<br>CustomerPaymentStatusReportV10|
|1.0|1..1|Customer Payment Status Report V10<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the status report<br>message.<br>GrpHdr<br>GroupHeader86|
|1.1|1..1|Customer Payment Status Report V10<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that 'MessageIdentification' is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Lenth_**|_1_<br>_35_|
|1.2|1..1|Customer Payment Status Report V10<br>+Group Header<br>++Creation Date Time|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..1|Customer Payment Status Report V10<br>+Group Header<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Initiating Party<br>Party that initiates the status message.<br>InitgPty<br>PartyIdentification135|
|1.4|0..1|Customer Payment Status Report V10<br>+Group Header<br>++Forwarding Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Forwarding Agent<br>Financial institution that receives the instruction<br>from the initiating party and forwards it to the<br>next agent in the payment chain.<br>FwdgAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|1.5|0..1|Customer Payment Status Report V10<br>+Group Header<br>++Debtor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D002 BIC code of the Originator PSP._<br>**_e(s)_** _Only 'BICFI' is allowed._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt|
||||<br>**Te**|BranchAndFinancialInstitutionIdentification6|
|1.6|0..1|Customer Payment Status Report V10<br>+Group Header<br>++Creditor Agent|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information And Status<br>Original group information concerning the group<br>of transactions, to which the status report<br>message refers to.<br>OrgnlGrpInfAndSts<br>OriginalGroupHeader17|

<!-- page 44 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-t**|**o-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.2|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Must begin with ‘pain.001’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_35_|
|2.3|0..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Original Creation Date Time|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|_.._ <br>Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|2.4|0..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Original Number Of Transactions|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original message.<br>OrgnlNbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|2.5|0..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigit_**|Original Control Sum<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>**_s_**<br>_17_|
||||<br>**TotalDigits**|<br>18|
|2.6|0..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Group Status|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R001 Type of R-message._<br>**_e(s)_** _‘Group Status’, ‘Payment Information Status’ or_<br>_‘Transaction Status’ must be present with the_<br>_code "RJCT"._<br>Group Status<br>Specifies the status of a group of transactions.<br>GrpSts<br>ExternalPaymentGroupStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_RJCT_**|_Rejected_<br>_Payment initiation or individual transaction_<br>_included in the payment initiation has been_<br>_rejected_|
|2.7|0..n|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_._<br>**_e(s)_** _‘Status Reason Information’ must be present in_<br>_‘Original Group Information And Status’,_<br>_‘Original Payment Information and Status’ or_<br>_‘Transaction Information and Status’._<br>Status Reason Information<br>Provides detailed information on the status<br>reason.<br>StsRsnInf<br>StatusReasonInformation12|

<!-- page 45 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-t**|**o-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.8|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R002 Identification of the Type of Party that_<br>_initiated the reject._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_originating the status or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Orgtr<br>PartyIdentification135|
|2.9|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R004 The reason code for non-acceptance of_<br>_the credit transfer._<br>**_(s)_** _Mandatory_<br>Reason<br>Specifies the reason for the status report.<br>Rsn<br>StatusReason6Choice|
||1..1||**XML Tag**|xs:choice|
|2.10|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_See Message Element Specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4<br><br>|
|2.11|1..1|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Proprietary|**_SEPA Length_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_1_<br>_.._ _4_<br>Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.12|0..n|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105|
||||<br>**_SEPA Lenth_**|_1_<br>_105_|
|2.13|0..n|Customer Payment Status Report V10<br>+Original Group Information And Status<br>++Number Of Transactions Per Status|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>Number Of Transactions Per Status<br>Detailed information on the number of<br>transactions for each identical transaction status.<br>NbOfTxsPerSts|
||||**Type**|NumberOfTransactionsPerStatus5|
|3.0|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Original Payment Information And Status<br>Information concerning the original payment<br>information, to which the status report message<br>refers.<br>OrgnlPmtInfAndSts<br>OiilPtItti32|
|3.1|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Original Payment Information<br>Identification|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|rgnaaymennsrucon<br>Original Payment Information Identification<br>Unique identification, as assigned by the original<br>sending party, to unambiguously identify the<br>original payment information group.<br>OrgnlPmtInfId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 46 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-to-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|
|3.2|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Original Number Of Transactions|**ISO Name**<br>Original Number Of Transactions<br>**ISO Definition**<br>Number of individual transactions contained in<br>the original payment information group.<br>**XML Tag**<br>OrgnlNbOfTxs<br>**Type**<br>Max15NumericText<br>**Pattern**<br>[0-9]{1,15}|
|3.3|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Original Control Sum|**ISO Name**<br>Original Control Sum<br>**ISO Definition**<br>Total of all individual amounts included in the<br>original payment information group, irrespective<br>of currencies.<br>**XML Tag**<br>OrgnlCtrlSum<br>**Type**<br>DecimalNumber<br>**_SEPA FractDigits_**<br>_17_|
||||**TotalDigits**<br>18|
|3.4|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Payment Information Status|**_SEPA Rulebook_**<br>_AT-R001 Type of R-message._<br>**_SEPA Usage Rule(s)_** _‘Group Status’, ‘Payment Information Status’ or_<br>_‘Transaction Status’ must be present with the_<br>_code "RJCT"._<br>**ISO Name**<br>Payment Information Status<br>**ISO Definition**<br>Specifies the status of the payment information<br>group.<br>**XML Tag**<br>PmtInfSts<br>**Type**<br>ExternalPaymentGroupStatus1Code<br>**ISO Length**<br>1<br>**..** 4<br>**_SEPA Length_**<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restrictions_**|
||||**_RJCT_**<br>_Rejected_|
||||_Payment initiation or individual transaction_<br>_included in the payment initiation has been_<br>|
||||_rejected._|
|3.5|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information|**_SEPA Usage Rule(s)_** _‘Status Reason Information’ must be present in_<br>_‘Original Group Information and Status’,_<br>_‘Original Payment Information and Status’ or_<br>_‘Transaction Information and Status’._<br>**ISO Name**<br>Status Reason Information<br>**ISO Definition**<br>Provides detailed information on the status<br>reason|
||||.<br>**XML Tag**<br>StsRsnInf|
||||<br>**Type**<br>StatusReasonInformation12|
|3.6|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>_AT-R002 Identification of the Type of Party that_<br>_initiated the "R" message._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_originating the status or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Originator<br>**ISO Definition**<br>Party that issues the status.<br>**XML Tag**<br>Orgtr|
||||<br><br>**Type**<br>PartyIdentification135|
|3.7|1..1<br>1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>_AT-R004 The reason code for non-acceptance of_<br>_the credit transfer._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Reason<br>**ISO Definition**<br>Specifies the reason for the status report.<br>**XML Tag**<br>Rsn<br>**Type**<br>StatusReason6Choice<br>**XML Tag**<br>xs:choice|

<!-- page 47 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-t**|**o-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.8|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_See Message Element Specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|3.9|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.10|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Status Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105|
||||**_SEPA Length_**|_1_<br>_.._ _105_|
|3.11|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Number Of Transactions Per Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Number Of Transactions Per Status<br>Detailed information on the number of<br>transactions for each identical transaction status.<br>NbOfTxsPerSts<br>NumberOfTransactionsPerStatus5|
|3.12|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Transaction Information And Status<br>Provides information on the original transactions<br>to which the status report message refers.<br>TxInfAndSts|
||||**Type**|PaymentTransaction105|
|3.13|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-R003 Specific reference of the PSP that_<br>_initiated the reject._<br>Status Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the reported status.<br>Usage: The instructing party is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>StsId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Lenth_**|_1_<br>_35_|
|3.14|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Instruction Identification|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 48 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-t**|**o-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.15|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original End To End Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 Originator’s reference of the SEPA_<br>_Credit Transfer Instruction._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.16|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.17|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Transaction Status|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R001 Type of R-message._<br>**_e(s)_** _‘Group Status’, 'Payment Information Status’ or_<br>_‘Transaction Status’ must be present with the_<br>_code "RJCT"._<br>Transaction Status<br>Specifies the status of a transaction, in a coded<br>form.<br>TxSts<br>ExternalPaymentTransactionStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Rest_**<br>|**_rictions_**<br>|
||||**_RJCT_**|_Rejected_<br>_Payment instruction has been rejected._|
|3.18|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _‘Status Reason Information’ must be present in_<br>_‘Original Group Information and Status’,_<br>_‘Original Payment Information and Status’ or_<br>_‘Transaction Information and Status’._<br>Status Reason Information<br>Provides detailed information on the status<br>reason.<br>StsRsnInf<br>StatusReasonInformation12|
|3.19|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information<br>++++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML T**|_AT-R002 Identification of the Type of Party that_<br>_initiated the reject._<br>**_e(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_originating the status or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Ot|
||||**ag**<br>**Type**|rgr<br>PartyIdentification135|
|3.20|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information<br>++++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R004 The reason code for non-acceptance of_<br>_the credit transfer._<br>**_e(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.<br>Rsn<br>StatusReason6Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 49 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-t**|**o-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.21|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information<br>++++Reason<br>+++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_See Message Element specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|3.22|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information<br>++++Reason<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.23|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Status Reason Information<br>++++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105|
||||**_SEPA Length_**|_1_<br>_.._ _105_|
|3.24|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Charges Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Charges Information<br>Provides information on the charges related to the<br>processing of the rejection of the instruction.<br>Usage: This is passed on for information<br>purposes only. Settlement of the charges will be<br>done separately.<br>ChrgsInf|
||||**Type**|Charges7|
|3.25|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Tracker Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tracker Data<br>Provides information on the tracking of the<br>interbank transaction related to the payment.<br>TrckrData<br>TrackerData1|
|3.26|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Acceptance Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm|
||||**Type**|ISODateTime|
|3.27|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Account Servicer Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|Account Servicer Reference<br>Unique reference, as assigned by the account<br>servicing institution, to unambiguously identify<br>the instruction.<br>AcctSvcrRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.28|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Clearing System Reference|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 50 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-t**|**o-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.29|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of the received_<br>_DS-02 or DS-01 which is being rejected._<br>**_(s)_** _The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.30|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TtlDiit**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_5_<br>18|
|3.31|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Amount|**oags**<br>**_SEPA Inclusive_**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_0_<br>**..**<br>_AT-T002 Amount of the credit transfer in Euro._<br>Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.32|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>|
|3.33|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Collection Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|ISODate<br>Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODt|
|3.34|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Execution Date|**ype**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ae<br>_AT-T013 Requested execution date of the SEPA_<br>_Credit Transfer instruction._<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.35|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.36|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|

<!-- page 51 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-t**|**o-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.37|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Extended Remittance Information) of_<br>_the SCT Rulebook, then ‘Local Instrument/Code’_<br>_must be populated with "PERI" (Payment with_<br>_Extended Remittance Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.38|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>|
|||++++PaymentMethod|**Type**|PaymentMethod4Code|
|3.39|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.40|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T009 Remittance information or_<br>_AT-T010 The unstructured Remittance_<br>_Information sent by the Originator to the_<br>_Beneficiary in the Credit Transfer Instruction (in_<br>_case of use of the Extended Remittance_<br>_Information option in the original SEPA Credit_<br>_Transfer, refer to section ‘Customer-to-PSP_<br>_Credit Transfer Information with use of the_<br>_Extended Remittance Information option’ below)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf|
||||**Type**|RemittanceInformation16|
|3.41|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 Name of the Originator Reference_<br>_Party._<br>_AT-P007 Identification Code of the Originator_<br>_Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|3.42|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator identification code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|

<!-- page 52 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-**|**to-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.43|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|_AT-D001 IBAN of the Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator_<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>ChAt38|
|3.44|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent|**ype**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|asccoun<br>_AT-D002 BIC code of the Originator PSP (if_<br>_present in DS-01)_<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.45|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|3.46|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 BIC code of the Beneficiary PSP (if_<br>_present in DS-01)._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.47|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>CashAccount38|
|3.48|1..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|3.49|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C001 IBAN of the Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>|
|3.50|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**Type**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|CashAccount38<br>_AT-E007 Name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 Identification Code of the Beneficiary_<br>_Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|

<!-- page 53 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**PSP-t**|**o-Customer Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.51|0..1|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 Purpose of the Credit Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.52|0..n|Customer Payment Status Report V10<br>+Original Payment Information And Status<br>++Transaction Information And Status<br>+++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|Customer Payment Status Report V10<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 54 -->

## **2.2.2 Message Element Specifications**

The reasons for a **reject received from a PSP or CSM which are passed on to the Debtor** present in the Rulebook are mapped to ISO codes in the table below. Other ISO codes may be used when the Debtor PSP has rejected the message.

|**ISO Code**|**ISO Name**|**SEPA Core Reason as specified in**<br>**the Rulebooks**|
|---|---|---|
|AC01|IncorrectAccountNumber|Account<br>identifier<br>incorrect<br>(i.e.<br>invalid IBAN)|
|AG02|InvalidBankOperationCode|Operation/transaction code incorrect,<br>invalid file format<br>_Usage Rule_: To be used for incorrect<br>operation/transaction code.|
|AM05|Duplication|Duplicate payment|
|CERI|CheckERI|The credit transfer is not tagged as an<br>Extended<br>Remittance<br>Information<br>(ERI) transaction but contains ERI.|
|CNOR|CreditorBankIsNotRegistered|Creditor PSP is not registered under<br>this BIC in the CSM|
|DNOR|DebtorBankIsNotRegistered|Debtor PSP is not registered under<br>this BIC in the CSM|
|ERIN|ERIOptionNotSupported|The Extended Remittance Information<br>(ERI) option is not supported|
|FF01|InvalidFileFormat|Operation/transaction code incorrect,<br>invalid file format<br>_Usage Rule_: To be used for invalid file<br>format.|
|MS03|NotSpecifiedReasonAgentGenerated|Reason not specified|
|NERI|NoERI|The credit transfer is tagged as an<br>Extended<br>Remittance<br>Information<br>(ERI) transaction but does not contain<br>ERI|
|RC01|BankIdentifierIncorrect|PSP identifier incorrect (i.e. invalid<br>BIC)|
|RR01|MissingDebtorAccountOrIdentification|Regulatory Reason|
|RR02|MissingDebtorNameOrAddress|Regulatory Reason|
|RR03|MissingCreditorNameOrAddress|Regulatory Reason|
|RR04|RegulatoryReason|Regulatory Reason|
|TM01|CutOffTime|File received after Cut-off Time|

<!-- page 55 -->

**2.3 Transfer Back of Received Credit Transfer without Originator IBAN - based on a Customer-to-PSP Credit Transfer Information (DS-01)**

## **2.3.1 Use of the Customer Credit Transfer Initiation (pain.001.001.09)**

The message is used when the Beneficiary of an earlier executed SEPA Credit Transfer Transaction wishes to transfer back (in full or partly) funds to the Originator of this transaction, but the Beneficiary does not have the IBAN of the account of the Originator. As a consequence, the Beneficiary can provide in the SEPA Credit Transfer Transaction an alternative identifier to this attribute to the Beneficiary PSP.

In the message description below, message elements relating to Debtor/Debtor Agent as well as Creditor/Creditor Agent and their respective DS-01 attributes refer to the Actors (as per section 3.1 of the SCT Rulebook) of the transfer back (and not to those of the earlier executed transaction).

The message caters for bulk and single payment instructions.

**Note:** The use case of the message is implied by the ‘Message Name’, ‘pain.001.001.09’, the ‘Category Purpose’ set to “RRCT” (Reimbursement Received Credit Transfer) and the element 'Creditor Account/Identification/Other/Identification’ populated with a reference agreed between the ‘Debtor Agent’ and the ‘Debtor’.

**Note:** This is an optional service which the PSP may decide to offer to its customers on the basis of a bilateral agreement.

<!-- page 56 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Bac**|**k of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Customer Credit Transfer Initiation V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Customer Credit Transfer Initiation V09<br>Scope<br>The CustomerCreditTransferInitiation message is<br>sent by the initiating party to the forwarding<br>agent or debtor agent. It is used to request<br>movement of funds from the debtor account to a<br>creditor.<br>CstmrCdtTrfInitn|
||||**Type**|CustomerCreditTransferInitiationV09|
|1.0|1..1|Customer Credit Transfer Initiation V09<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader85|
|1.1|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn<br>|
||||**Type**|Authorisation1Choice|
|1.4|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Number Of Transactions|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|**_le(s)_** _The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 57 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Bac**|**k of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.5|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Control Sum|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**|**_le(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>_The fractional part has a maximum of two digits._<br>Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>**_ts_**<br>_2_|
||||<br>**TotalDigits**|<br><br>18|
|1.6|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Initiating Party<br>Party that initiates the payment.<br>Usage: This can either be the debtor or the party<br>that initiates the credit transfer on behalf of the<br>debtor.<br>InitgPty<br>PartyIdentification135|
|1.7|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Name|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _'Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|1.8|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|1.9|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|1.10|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|1.11|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Identification<br>++++Private Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||**Type**|PersonIdentification13|
|1.12|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 58 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.13|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|1.14|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Forwarding Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Forwarding Agent<br>Financial institution that receives the instruction<br>from the initiating party and forwards it to the<br>next agent in the payment chain for execution.<br>FwdgAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..n|Customer Credit Transfer Initiation V09<br>+Payment Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Information<br>Set of characteristics that applies to the debit side<br>of the payment transactions included in the credit<br>transfer initiation.<br>PmtInf|
||||**Type**|PaymentInstruction30|
|2.1|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Information Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Payment Information Identification<br>Unique identification, as assigned by a sending<br>party, to unambiguously identify the payment<br>information group within the message.<br>PmtInfId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.2|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Method|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Only "TRF" is allowed._<br>Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>|
||||**Type**|PaymentMethod3Code|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_TRF_**|_CreditTransfer_|
|||||_Transfer of an amount of money in the books of_|
|||||_the account servicer._|
|2.3|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Batch Booking|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _If present and contains "true", batch booking is_<br>_requested. If present and contains "false",_<br>_booking per transaction is requested._<br>_If element is not present, pre-agreed customer-_<br>_to-PSP conditions apply._<br>Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg|
||||**Type**|BatchBookingIndicator|
|2.4|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Number Of Transactions|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|**_(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>Number Of Transactions<br>Number of individual transactions contained in<br>the payment information group.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 59 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.5|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Control Sum|**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|**_(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>_The fractional part has a maximum of two digits._<br>Control Sum<br>Total of all individual amounts included in the<br>group, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br> <br>_2_<br>18|
|2.6|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _‘Payment Type Information’ must be present_<br>_either here or under ‘Credit Transfer_<br>_Transaction Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||**Type**|PaymentTypeInformation26|
|2.7|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Instruction Priority|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _If present, pre-agreed customer-to-PSP_<br>_conditions apply._<br>Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty|
||||<br>**Type**|Priority2Code|
|2.8|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Usage is recommended._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||||**Type**|ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|2.9|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 Identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_|
|||||_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|2.10|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Service Level|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry|
|||++++Proprietary|**Type**|Max35Text|
||||**ISO Length**<br>**_SEPA Length_**|1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 60 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Bac**|**k of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.11|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm<br>LocalInstrument2Choice|
||1..1||**XML Tag**|xs:choice|
|2.12|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.13|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.14|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T008 Category purpose of the Credit_<br>_Transfer_<br>**_le(s)_** _Mandatory._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp|
||||**Type**|CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|
|2.15|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>**_SEPA Code Res_**|**_le(s)_** _Only "RRCT" is allowed._<br>Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_<br>**_trictions_**|
||||**_RRCT_**|_ReimbursementReceivedCreditTransfer_<br>_Transaction is related to a reimbursement for_<br>_commercial reasons of a correctly received credit_<br>_transfer._|
|2.16|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 61 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.17|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Requested Execution Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T013 The Requested Execution Date of the_<br>_SEPA Credit Transfer instruction._<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
||1..1||**XML Tag**|xs:choice|
|2.18|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Requested Execution Date<br>+++Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date<br>Specified date.<br>Dt<br>ISODate|
|2.19|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Requested Execution Date<br>+++DateTime|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date Time<br>Specified date and time.<br>DtTm<br>ISODateTime|
|2.20|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Pooling Adjustment Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Pooling Adjustment Date<br>Date used for the correction of the value date of a<br>cash pool movement that has been posted with a<br>different value date.<br>PoolgAdjstmntDt<br>ISODate|
|2.21|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>PartyIdentification135|
|2.22|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P001 Name of the Originator_<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|

<!-- page 62 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.23|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P005 Address of the Originator_<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden. The use of ‘Country’ is_<br>_mandatory when either the Debtor Agent or_<br>_Creditor Agent is located in a non-EEA SEPA_<br>_country or territory._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.24|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.25|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_..70_|
|2.26|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Sub Department|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.27|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.28|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lth_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.29|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Building Name|**_eng_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 63 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Bac**|**k of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.30|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.31|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_..16_|
|2.32|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Room|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.33|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.34|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.35|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Town Location Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.36|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.37|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.38|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 64 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Bac**|**k of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.39|0..2|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70|
||||**_SEPA Length_**|_1_<br>_..70_|
|2.40|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Identification|<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|<br>_AT-P004 Originator Identification Code_<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.41|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||<br>**Type**|OrganisationIdentification29|
|2.42|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either 'Date and Place of Birth' or one occurence_<br>_of 'Other' is allowed_<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||<br>**Type**|PersonIdentification13|
|2.43|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>|
||||**Pattern**|[A-Z]{2,2}|
|2.44|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
||||**Type**|Contact4|
|2.45|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Te**|CashAccount38|
|2.46|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Identification|**yp**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id<br>AccountIdentification4Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 65 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.47|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Identification<br>++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|_AT-D001 The IBAN of the account of the_<br>_Originator_<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier<br>|
||||**Pattern**|[A-Z]{2,2}[0-9]{2,2}[a-zA-Z0-9]{1,30}|
|2.48|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr|
||||**Type**|GenericAccountIdentification1|
|2.49|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Type<br>Specifies the nature, or use of the account.<br>Tp<br>CashAccountType2Choice|
|2.50|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|
|2.51|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 66 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.52|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Proxy|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>**_(s)_** _AT-P003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned._<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.|
||||**XML Tag**<br>**Type**|Prxy<br>ProxyAccountIdentification1|
|2.53|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent|**ISO Name**<br>**ISO Definition**|Debtor Agent<br>Financial institution servicing an account for the<br>debtor.|
||||**XML Tag**<br>|DbtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.54|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>|**_(s)_** _Either 'BICFI' or ‘Other/Identification’ must be_<br>_used._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>|
||||**XML Tag**|FinInstnId|
||||**Type**|FinancialInstitutionIdentification18|
|2.55|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++BICFI|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-D002 The BIC code of the Originator PSP._<br>BICFI<br>Code allocated to a financial institution by the<br>ISO 9362 Registration Authority as described in<br>ISO 9362 "Banking - Banking<br>telecommunication messages - Business identifier<br>code (BIC)".<br>BICFI<br>BICFIDec2014Identifier<br>[A-Z0-9]{4,4}[A-Z]{2,2}[A-Z0-9]{2,2}([A-<br>Z0-9]{3,3}){0,1}|
|2.56|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Clearing System Member Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System Member Identification<br>Information used to identify a member within a<br>clearing system.<br>ClrSysMmbId<br>ClearingSystemMemberIdentification2|
|2.57|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++LEI|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|LEI<br>Legal entity identifier of the financial institution.<br>LEI<br>LEIIdentifier<br>[A-Z0-9]{18,18}[0-9]{2,2}|

<!-- page 67 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.58|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Name<br>Name by which an agent is known and which is<br>usually used to identify that agent.<br>Nm<br>Max140Text<br>1<br>**..** 140<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _140_|
|2.59|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.60|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an agent, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>|
|||++++Other|**Type**|GenericFinancialIdentification1|
|2.61|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Other<br>+++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Only "NOTPROVIDED" is allowed._<br>Identification<br>Unique and unambiguous identification of a<br>person.<br>Id<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.62|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Scheme Name<br>Name of the identification scheme.<br>SchmeNm<br>FinancialIdentificationSchemeName1Choice|
|||+++++Scheme Name|||
|2.63|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Issuer<br>Entity that assigns the identification.<br>Issr<br>Max35Text<br>1<br>**..** 35<br><br>|
|||+++++Issuer|**_SEPA Length_**|_1_<br>_.._ _35_|
|2.64|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId<br>BranchData3|
|2.65|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|

<!-- page 68 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.66|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Instruction For Debtor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Instruction For Debtor Agent<br>Further information related to the processing of<br>the payment instruction, that may need to be<br>acted upon by the debtor agent, depending on<br>agreement between debtor and the debtor agent.<br>Usage: when present, then the instructions for the<br>debtor agent apply for all credit transfer<br>transaction information occurrences, present in<br>the payment information.<br>InstrForDbtrAgt<br>Max140Text<br>1<br>**..** 140<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _140_|
|2.67|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>PartyIdentification135|
|2.68|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P006 Name of the Originator Reference_<br>_Party_<br>**_(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.69|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr|
||||**Type**|PostalAddress24|
|2.70|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P007 Identification code of the Originator_<br>_Reference Party_<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.71|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||<br>**Type**|OrganisationIdentification29|
|2.72|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 69 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.73|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.74|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
||||**Type**|Contact4|
|2.75|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Charge Bearer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restr_**<br>|**_(s)_** _Only "SLEV" is allowed._<br>_It is recommended that this element be specified_<br>_at ‘Payment Information’ level._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>ChrgBr<br>ChargeBearerType1Code<br>**_ictions_**<br>|
||||**_SLEV_**|_FollowingServiceLevel_|
|||||_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|2.76|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Charges Account|**ISO Name**<br>**ISO Definition**|Charges Account<br>Account used to process charges associated with<br>a transaction.|
||||**XML Tag**|Usage: Charges account should be used when<br>charges have to be booked to an account different<br>from the account identified in debtor's account.<br>ChrgsAcct|
||||<br>**Type**|CashAccount38|
|2.77|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Charges Account Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Charges Account Agent<br>Agent that services a charges account.<br>Usage: Charges account agent should only be<br>used when the charges account agent is different<br>from the debtor agent.<br>ChrgsAcctAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.78|1..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Credit Transfer Transaction Information<br>Provides information on the individual<br>transaction(s) included in the message.<br>CdtTrfTxInf|
||||<br>**Type**|CreditTransferTransaction34|
|2.79|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Identification<br>Set of elements used to reference a payment<br>instruction.<br>PmtId<br>PaymentIdentification6|

<!-- page 70 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Bac**|**k of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.80|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification<br>++++Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Instruction Identification<br>Unique identification as assigned by an<br>instructing party for an instructed party to<br>unambiguously identify the instruction.<br>Usage: The instruction identification is a point to<br>point reference that can be used between the<br>instructing party and the instructed party to refer<br>to the individual instruction. It can be included in<br>several messages related to the instruction.<br>InstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.81|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification<br>++++End To End Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s Reference of the SEPA_<br>_Credit Transfer Instruction._<br>End To End Identification<br>Unique identification assigned by the initiating<br>party to unambiguously identify the transaction.<br>This identification is passed on, unchanged,<br>throughout the entire end-to-end chain.<br>Usage: The end-to-end identification can be used<br>for reconciliation or to link tasks relating to the<br>transaction. It can be included in several<br>messages related to the transaction.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.82|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification<br>++++UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>|
|||||f0-9]{3}-[a-f0-9]{12}|
|2.83|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _'Payment Type Information' must be present_<br>_either here or directly under ‘Payment_<br>_Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation26|
|2.84|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>Priority2Code|
|2.85|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Service Level|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Usage is recommended._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||1..1||**Type**<br>**XML Tag**|ServiceLevel8Choice<br>xs:choice|

<!-- page 71 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.86|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Service Level<br>+++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 Identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_|
|||||_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|2.87|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Service Level<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.88|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Local Instrument|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm|
||||**Type**|LocalInstrument2Choice|
||1..1||**XML Tag**|xs:choice|
|2.89|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Local Instrument<br>+++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|2.90|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Local Instrument<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>35|
||||<br>**_SEPA Length_**|**..** <br>_1_<br>_.._ _35_|
|2.91|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Category Purpose|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>**_(s)_** _Mandatory._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp<br>CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 72 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.92|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Category Purpose<br>+++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only "RRCT" is allowed._<br>Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_RRCT_**|_ReimbursementReceivedCreditTransfer_<br>_Transaction is related to a reimbursement for_<br>_commercial reasons of a correctly received credit_|
|||||_transfer._|
|2.93|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Category Purpose<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.94|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
||1..1||**XML Tag**|xs:choice|
|2.95|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Amount<br>++++Instructed Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|_AT-T002 Amount of the Credit Transfer in Euro._<br>**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Instructed Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>InstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|2.96|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Amount<br>++++Equivalent Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Equivalent Amount<br>Amount of money to be moved between the<br>debtor and creditor, expressed in the currency of<br>the debtor's account, and the currency in which<br>the amount is to be moved.<br>EqvtAmt<br>EquivalentAmount2|
|2.97|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Exchange Rate Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Exchange Rate Information<br>Provides details on the currency exchange rate<br>and contract.<br>XchgRateInf<br>ExchangeRate1|

<!-- page 73 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Bac**|**k of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.98|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Charge Bearer|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Rest_**|**_e(s)_** _Only "SLEV" is allowed._<br>_It is recommended that this element be specified_<br>_at ‘Payment Information’ level._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>ChrgBr<br>ChargeBearerType1Code<br>**_rictions_**|
||||**_SLEV_**|_FollowingServiceLevel_|
|||||_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|2.99|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++ChequeInstruction|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Cheque Instruction<br>Set of elements needed to issue a cheque.<br>ChqInstr<br>Cheque11|
|2.100|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||**Type**|PartyIdentification135|
|2.101|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-P006 Name of the Originator Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140|
||||**_SEPA Length_**|_1_<br>_.._ _70_|
|2.102|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr|
|||++++Postal Address|**Type**|PostalAddress24|
|2.103|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P007 Identification Code of the Originator_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.104|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Identification<br>|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>|
|||+++++Organisation Identification|**XML Tag**<br>**T**|OrgId<br>OitiIdtifiti29|
|2.105|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Identification<br>+++++Private Identification|**ype**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|rgansaonencaon<br>**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 74 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.106|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.107|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++ContactDetails|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.108|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 1|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 1<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If more than one intermediary agent is<br>present, then IntermediaryAgent1 identifies the<br>agent between the DebtorAgent and the<br>IntermediaryAgent2.<br>IntrmyAgt1|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|2.109|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 1Account<br>Unambiguous identification of the account of the<br>intermediary agent 1 at its servicing agent in the<br>payment chain.<br>IntrmyAgt1Acct<br>CashAccount38|
|2.110|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 2|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 2<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If more than two intermediary agents are<br>present, then IntermediaryAgent2 identifies the<br>agent between the IntermediaryAgent1 and the<br>IntermediaryAgent3.<br>IntrmyAgt2|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.111|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 2Account<br>Unambiguous identification of the account of the<br>intermediary agent 2 at its servicing agent in the<br>payment chain.<br>IntrmyAgt2Acct|
||||<br>**Type**|CashAccount38|
|2.112|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML T**|Intermediary Agent 3<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If IntermediaryAgent3 is present, then it<br>identifies the agent between the<br>IntermediaryAgent 2 and the CreditorAgent.<br>IA3|
||||**ag**<br>**Type**|ntrmygt<br>BranchAndFinancialInstitutionIdentification6|
|2.113|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 3Account<br>Unambiguous identification of the account of the<br>intermediary agent 3 at its servicing agent in the<br>payment chain.<br>IntrmyAgt3Acct<br>CashAccount38|

<!-- page 75 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.114|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_(s)_** _Only 'BICFI' is allowed._<br>_If the BIC is not indicated 'Creditor Agent'_<br>_structure is not to be used._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.115|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|2.116|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Type**|PartyIdentification135|
|2.117|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|_AT-E001 Name of the Beneficiary._<br>**_(s)_** _Mandatory_<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_70_|
|2.118|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address|**_g_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>_AT-E004 The address of the Beneficiary._<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.119|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|

<!-- page 76 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Bac**|**k of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.120|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.121|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.122|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.123|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.124|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br><br>|
|||+++++Building Name|**_SEPA Length_**|_1_<br>_.._ _35_|
|2.125|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.126|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.127|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Room|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.128|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|

<!-- page 77 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Bac**|**k of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.129|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.130|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Town LocationName|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.131|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|2.132|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Country Sub Division|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.133|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|
|2.134|0..2|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Address Line|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|**_le(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70<br><br>|
|2.135|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Identification|**_SEPA Length_**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Ta**|_1_<br>_.._ _70_<br>_AT-E005 Beneficiary Identification Code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**g**<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.136|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Identification<br>+++++Organisation Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|2.137|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Identification<br>+++++Private Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 78 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.138|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.139|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++ContactDetails|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.140|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**|_An alternative identifier to attribute AT-C001_<br>_The IBAN of the account of the Beneficiary._<br>**_(s)_** _Mandatory._|
|||+++Creditor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||**Type**|CashAccount38|
|2.141|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id|
||||**Type**|AccountIdentification4Choice|
||1..1||**XML Tag**|xs:choice|
|2.142|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification<br>+++++IBAN|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN|
||||**Type**<br>**Pattern**|IBAN2007Identifier<br>[A-Z]{2,2}[0-9]{2,2}[a-zA-Z0-9]{1,30}|
|2.143|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account|**ISO Name**<br>**ISO Definition**|Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.|
|||++++Identification|**XML Tag**|Othr|
|||+++++Other|<br>**Type**|GenericAccountIdentification1|
|2.144|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification<br>+++++Other|**_SEPA Usage Rule_**<br>**ISO Name**|**_(s)_** _Subject to a bilateral agreement._<br>_To be populated with a reference as agreed with_<br>_and given by the Originator PSP (e.g. the_<br>_'Account Servicer Reference' of the camt.052/_<br>_053/54)._<br>Identification|
|||++++++Identification|**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Identification assigned by an institution.<br>Id<br>Max34Text<br>1<br>**..** 34<br>_1_<br>_.._ _34_|

<!-- page 79 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.145|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification<br>+++++Other<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Scheme Name<br>Name of the identification scheme.<br>SchmeNm<br>AccountSchemeName1Choice|
|||++++++Scheme Name|||
|2.146|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification<br>+++++Other<br>++++++Issuer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Issuer<br>Entity that assigns the identification.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.147|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Type<br>Specifies the nature, or use of the account.<br>Tp<br>CashAccountType2Choice|
|2.148|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|
|2.149|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 80 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Bac**|**k of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.150|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Proxy|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>**_e(s)_** _AT-E003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned_<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.<br>Prxy<br>ProxyAccountIdentification1|
|2.151|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>PartyIdentification135|
|2.152|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-E007 Name of the Beneficiary Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..**140|
||||<br>**_SEPA Length_**|<br>_1_<br>_.._ _70_|
|2.153|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.154|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E010 Identification Code of the Beneficiary_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.155|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Identification<br>+++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|

<!-- page 81 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|
|2.156|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Identification<br>+++++Private Identification|**_SEPA Usage Rule(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>**ISO Name**<br>Private Identification<br>**ISO Definition**<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>**XML Tag**<br>PrvtId<br>**Type**<br>PersonIdentification13|
|2.157|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Country Of Residence|**ISO Name**<br>Country Of Residence<br>**ISO Definition**<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>**XML Tag**<br>CtryOfRes<br>**Type**<br>CountryCode|
||||**Pattern**<br>[A-Z]{2,2}|
|2.158|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>|**ISO Name**<br>Contact Details<br>**ISO Definition**<br>Set of elements used to indicate how to contact<br>the party.<br>**XML Tag**<br>CtctDtls<br><br>|
|||++++ContactDetails|**Type**<br>Contact4|
|2.159|0..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Instruction For Creditor Agent|**ISO Name**<br>Instruction For Creditor Agent<br>**ISO Definition**<br>Further information related to the processing of<br>the payment instruction, provided by the<br>initiating party, and intended for the creditor<br>agent.<br>**XML Tag**<br>InstrForCdtrAgt<br>|
||||**Type**<br>InstructionForCreditorAgent1|
|2.160|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Instruction For Debtor Agent|**ISO Name**<br>Instruction For Debtor Agent<br>**ISO Definition**<br>Further information related to the processing of<br>the payment instruction, that may need to be<br>acted upon by the debtor agent, depending on<br>agreement between debtor and the debtor agent.<br>**XML Tag**<br>InstrForDbtrAgt<br>**Type**<br>Max140Text<br>**ISO Length**<br>1<br>**..** 140|
||||<br>**_SEPA Length_**<br>_1_<br>_.._ _140_|
|2.161|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Purpose|**_SEPA Rulebook_**<br>_AT-T007 Purpose of the Credit Transfer._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Purpose<br>**ISO Definition**<br>Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers,<br>that is initiating party, (ultimate) debtor,<br>(ultimate) creditor to provide information<br>concerning the nature of the payment. Purpose is<br>a content element, which is not used for<br>processing by any of the agents involved in the<br>payment chain.<br>**XML Tag**<br>Purp|
||||<br><br>**Type**<br>Purpose2Choice|
||1..1||**XML Tag**<br>xs:choice|
|2.162|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Purpose<br>++++Code|<br><br>**_SEPA Usage Rule(s)_** _"RRCT" or another code meaningful for_<br>_identifying the SCT as a transfer back._<br>**ISO Name**<br>Code<br>**ISO Definition**<br>Underlying reason for the payment transaction, as<br>published in an external purpose code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalPurpose1Code<br>**ISO Length**<br>1<br>**..** 4<br>**_SEPA Length_**<br>_1_<br>_.._ _4_|

<!-- page 82 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.163|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.164|0..<br>10|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Regulatory Reporting|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Regulatory Reporting<br>Information needed due to regulatory and<br>statutory requirements.<br>RgltryRptg<br>RegulatoryReporting3|
|2.165|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Tax|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax<br>Provides details on the tax.<br>Tax<br>TaxInformation8|
|2.166|0..<br>10|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Related Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Related Remittance Information<br>Provides information related to the handling of<br>the remittance information by any of the agents in<br>the transaction processing chain.<br>RltdRmtInf<br>RemittanceLocation7|
|2.167|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance Information sent by the_<br>_Originator to the Beneficiary in the Credit_<br>_Transfer Instruction._<br>**_(s)_** _Either ‘Structured’ or ‘Unstructured’ may be_<br>_present_<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|

<!-- page 83 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.168|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Unstructured|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_(s)_** _Only one occurrence of ‘Unstructured’ is_<br>_allowed._<br>_‘Unstructured’ may carry structured remittance_<br>_information, as agreed between the Originator_<br>_and the Beneficiary._<br>_If the commercial trade name of the payee is_<br>_different from its legal name (AT-E001 The name_<br>_of the Beneficiary), then the commercial trade_<br>_name must be provided here. The location of_<br>_where the transaction took place (if different_<br>_from AT-E004 The address of the Beneficiary) as_<br>_well as the transaction date and time can also be_<br>_provided here. Each piece of information must be_<br>_followed by a slash to clearly differentiate from_<br>_the other information included under this data_<br>_element (a special character other than a slash_<br>_can be used instead (e.g., “+”) in case the slash_<br>_is used for other purposes). [Example: The_<br>_Shopping Paradise/Boulevard des Marchands_<br>_123/2020-12-24T11:37/Purchase Nr_<br>_1234567890AZ - Merry Christmas.] For further_<br>_information, please refer to “EPC088-22 EPC_<br>_Guidance Document – Improve Transparency for_<br>_Retail Payment End-Users”_<br>Unstructured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in an<br>unstructured form.<br>Ustrd<br>Max140Text<br>1<br>**..** 140|
||||**_SEPA Length_**|_1_<br>_140_|
|2.169|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured|<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>**_(s)_** _Only one occurrence of ‘Structured’ is allowed._<br>_‘Structured’ can be used, provided the tags and_<br>_the data within the ‘Structured’ element (i.e._<br>_excluding <Strd> and </Strd>) do not exceed_<br>_140 characters in length._<br>Structured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in a<br>structured form.<br>Strd|
||||**Type**|StructuredRemittanceInformation16|
|2.170|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++ReferredDocumentInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Information<br>Provides the identification and the content of the<br>referred document.<br>RfrdDocInf<br>ReferredDocumentInformation7|
|2.171|0..1|<br>Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Referred Document Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Amount<br>Provides details on the amounts of the referred<br>document.<br>RfrdDocAmt<br>RemittanceAmount2|

<!-- page 84 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.172|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _When present, the Debtor PSP is not obliged to_<br>_validate the reference information._<br>_When used both ‘Type’ and ‘Reference’ must be_<br>_present._<br>Creditor Reference Information<br>Reference information provided by the creditor to<br>allow the identification of the underlying<br>documents.<br>CdtrRefInf<br>CreditorReferenceInformation2|
|2.173|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>Type<br>Specifies the type of creditor reference.<br>Tp<br>CreditorReferenceType2|
|2.174|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Code Or Proprietary<br>Coded or proprietary format creditor reference<br>type.<br>CdOrPrtry<br>CreditorReferenceType1Choice|
||1..1||**XML Tag**|xs:choice|
|2.175|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary<br>++++++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restr_**|**_(s)_** _Only "SCOR" is allowed._<br>Code<br>Type of creditor reference, in a coded form.<br>Cd<br>DocumentType3Code<br>**_ictions_**|
||||**_SCOR_**|_StructuredCommunicationReference_<br>_Document is a structured communication_<br>_reference provided by the creditor to identify the_<br>_referredtransaction._|
|2.176|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary<br>++++++++Prorietar|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Proprietary<br>Creditor reference type, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.177|0..1|py<br>Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Issuer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if ‘Reference’ is populated with an_<br>_identifier issued or governed by a known_<br>_institution. E.g. “ISO” should be mentioned here_<br>_if ‘Reference’ is populated with a RF Creditor_<br>_Reference (ISO 11649)._<br>Issuer<br>Entity that assigns the credit reference type.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 85 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.178|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>_If a Creditor Reference contains a check digit,_<br>_the receiving PSP is not required to validate this._<br>_If the receiving PSP validates the check digit and_<br>_if this validation fails, the PSP may continue its_<br>_processing and send the transaction to the next_<br>_party in the chain._<br>_RF Creditor Reference must be used (ISO 11649)_<br>_in case “ISO” is mentioned under ‘Issuer'._<br>Reference<br>Unique reference, as assigned by the creditor, to<br>unambiguously refer to the payment transaction.<br>Usage: If available, the initiating party should<br>provide this reference in the structured remittance<br>information, to enable reconciliation by the<br>creditor upon receipt of the amount of money.<br>If the business context requires the use of a<br>creditor reference or a payment remit<br>identification, and only one identifier can be<br>passed through the end-to-end chain, the<br>creditor's reference or payment remittance<br>identification should be quoted in the end-to-end<br>transaction identification.<br>Ref<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.179|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Invoicer<br>Identification of the organisation issuing the<br>invoice, when it is different from the creditor or<br>ultimate creditor.<br>Invcr|
|||+++++Invoicer|<br>**Type**|PartyIdentification135|
|2.180|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Invoicee<br>Identification of the party to whom an invoice is<br>issued, when it is different from the debtor or<br>ultimate debtor.<br>Invcee<br>|
|||+++++Invoicee|**Type**|PartyIdentification135|
|2.181|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Tax Remittance|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax Remittance<br>Provides remittance information about a payment<br>made for tax-related purposes.<br>TaxRmt<br>TaxInformation7|
|2.182|0..1|<br>Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++GihtRitt|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Garnishment Remittance<br>Provides remittance information about a payment<br>for garnishment-related purposes.<br>GrnshmtRmt<br>Garnishment3|
|2.183|0..3|arnsmen emance<br>Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Additional Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Remittance Information<br>Additional information, in free text form, to<br>complement the structured remittance<br>information.<br>AddtlRmtInf<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|

<!-- page 86 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Transfer Back**|**of Received SCT without Originator IBAN**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.184|0..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|3.0|0..n|Customer Credit Transfer Initiation V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 87 -->

**2.4 Customer-to-PSP Credit Transfer Information with use of the Extended Remittance Information option as per Annex V ‘Extended Remittance Information’ of the SCT rulebook (DS-01)**

Annex V “Extended Remittance Information” (ERI) to the SCT Rulebook (document EPC 152-18) describes this optional feature of the SCT scheme that can only be used between PSPs which have adhered to the option.

The ERI Option supports the transmission of one occurrence of 140 characters of Unstructured Remittance Information (AT-T010) and up to 999 occurrences of Structured Remittance Information (AT-T011) within a single SEPA Credit Transfer Instruction to allow the swift settlement of several payment obligations for the Originator.

## **2.4.1 Use of the Customer Credit Transfer Initiation (pain.001.001.09)**

The message is used to transport the customer-to-PSP Credit Transfer Information including Extended Remittance Information (ERI) sent by the Originator to the Originator PSP.

For making use of the ERI option, AT-T010 ‘The unstructured Remittance Information sent by the Originator to the Beneficiary in the SEPA Credit Transfer Instruction’ and ATT011 ‘The structured Remittance Information sent by the Originator to the Beneficiary in the SEPA Credit Transfer Instruction’, have to be used under index 2.164 ‘Remittance Information’ of the Customer Credit Transfer Initiation message (pain.001.001.09) and the transactions have to be tagged “PERI” (Payment with Extended Remittance Information) in the ‘Local Instrument’ data element.

The message caters for bulk and single payment instructions.

**Important note:** Each of the structured occurrences must be limited to 280 characters between (and excluding) the <Strd> and </Strd> tags but including the opening and closing tags of the sub-elements. It is the duty of the system producing the ERI to manage and check the compliance of each occurrence with the 280 characters rule. If the description of one given document (e.g. an invoice) requires more than 280 characters, a second occurrence (or more) can be used, bearing the same invoice number as the first one.

**Note:** In case there is no arrangement for the concrete delivery and presentation of ERI between the Beneficiary PSP and the Beneficiary, the Beneficiary PSP must deliver only the received occurrence of 140 characters of unstructured RI in full and without alteration to the Beneficiary.

**Note:** ERI and non-ERI instructions can only be combined in the same message, subject to a bilateral agreement between the Originator and Originator PSP. This combination of ERI and non-ERI instructions is not reflected in the message description below.

<!-- page 88 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Customer Credit Transfer Initiation V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Customer Credit Transfer Initiation V09<br>Scope<br>The CustomerCreditTransferInitiation message is<br>sent by the initiating party to the forwarding<br>agent or debtor agent. It is used to request<br>movement of funds from the debtor account to a<br>creditor.<br>CstmrCdtTrfInitn<br>CustomerCreditTransferInitiationV09|
|1.0|1..1|Customer Credit Transfer Initiation V09<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader85|
|1.1|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|1.2|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Creation Date Time|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn<br>|
||||**Type**|Authorisation1Choice|
|1.4|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Number Of Transactions|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|**_le(s)_** _The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 89 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.5|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Control Sum|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**|**_le(s)_** _Mandatory_<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>_The fractional part has a maximum of two digits._<br>Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>**_ts_**<br>_2_|
||||<br>**TotalDigits**|<br><br>18|
|1.6|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Initiating Party<br>Party that initiates the payment.<br>Usage: This can either be the debtor or the party<br>that initiates the credit transfer on behalf of the<br>debtor.<br>InitgPty<br>PartyIdentification135|
|1.7|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Name|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _'Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|1.8|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|1.9|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|1.10|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Either ‘AnyBIC’, 'LEI' or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|1.11|1..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Identification<br>++++Private Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||**Type**|PersonIdentification13|
|1.12|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 90 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.13|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Initiating Party<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|1.14|0..1|Customer Credit Transfer Initiation V09<br>+Group Header<br>++Forwarding Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Forwarding Agent<br>Financial institution that receives the instruction<br>from the initiating party and forwards it to the<br>next agent in the payment chain for execution.<br>FwdgAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..n|Customer Credit Transfer Initiation V09<br>+Payment Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Information<br>Set of characteristics that applies to the debit side<br>of the payment transactions included in the credit<br>transfer initiation.<br>PmtInf|
||||**Type**|PaymentInstruction30|
|2.1|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Information Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Payment Information Identification<br>Unique identification, as assigned by a sending<br>party, to unambiguously identify the payment<br>information group within the message.<br>PmtInfId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.2|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Method|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Only "TRF" is allowed._<br>Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>|
||||**Type**|PaymentMethod3Code|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_TRF_**|_CreditTransfer_|
|||||_Transfer of an amount of money in the books of_|
|||||_the account servicer._|
|2.3|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Batch Booking|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _If present and contains "true", batch booking is_<br>_requested. If present and contains "false",_<br>_booking per transaction is requested._<br>_If element is not present, pre-agreed customer-_<br>_to-PSP conditions apply._<br>Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg|
||||**Type**|BatchBookingIndicator|
|2.4|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Number Of Transactions|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|**_(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>Number Of Transactions<br>Number of individual transactions contained in<br>the payment information group.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 91 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.5|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Control Sum|**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|**_(s)_** _Mandatory._<br>_The validation of this data element depends on_<br>_pre-agreed customer-to-PSP conditions._<br>_The fractional part has a maximum of two digits._<br>Control Sum<br>Total of all individual amounts included in the<br>group, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br> <br>_2_<br>18|
|2.6|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _‘Payment Type Information’ must be present_<br>_either here or under ‘Credit Transfer_<br>_Transaction Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||**Type**|PaymentTypeInformation26|
|2.7|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Instruction Priority|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _If present, pre-agreed customer-to-PSP_<br>_conditions apply._<br>Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty|
||||<br>**Type**|Priority2Code|
|2.8|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Usage is recommended._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||||**Type**|ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|2.9|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 Identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_|
|||||_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|2.10|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text|
||||**ISO Length**<br>**_SEPA Length_**|1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 92 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|
|2.11|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Local Instrument<br>**ISO Definition**<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>**XML Tag**<br>LclInstrm<br>**Type**<br>LocalInstrument2Choice|
||1..1||**XML Tag**<br>xs:choice<br>|
|2.12|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**_SEPA Usage Rule(s)_** _Only "PERI" is allowed._<br>_The mixing of "PERI" with other Local_<br>_Instrument values or with no Local Instrument_<br>_value at all in the same message is not allowed,_<br>_unless bilaterally agreed between Originator and_<br>_Originator PSP._<br>**ISO Name**<br>Code<br>**ISO Definition**<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalLocalInstrument1Code<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_<br>**_SEPA Code Restrictions_**|
||||**_PERI_**<br>_PaymentWithERI_<br>_Credit transfer contains Extended Remittance_<br>_Information (ERI) as defined within the_<br>_applicable scheme._|
|2.13|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>Proprietary<br>**ISO Definition**<br>Specifies the local instrument, as a proprietary<br>code.<br>**XML Tag**<br>Prtry<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35|
|2.14|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Length_**<br>_1_<br>_.._ _35_<br>**_SEPA Rulebook_**<br>_AT-T008 Category purpose of the Credit_<br>_Transfer_<br>**_SEPA Usage Rule(s)_** _Depending on the agreement between the_<br>_Originator and the Originator PSP, ‘Category_<br>_Purpose’ may be forwarded to the Beneficiary_<br>_PSP_<br>**ISO Name**<br>Category Purpose<br>**ISO Definition**<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>**XML Tag**<br>CtgyPurp<br>**Type**<br>CategoryPurpose1Choice|
||11||**XML T**<br>hi|
|2.15|..<br>1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**ag**<br>xs:coce<br>**ISO Name**<br>Code<br>**ISO Definition**<br>Category purpose, as published in an external<br>category purpose code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalCategoryPurpose1Code<br>**ISO Length**<br>1<br>**..** 4<br>**_SEPA Length_**<br>_1_<br>_.._ _4_|

<!-- page 93 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.16|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.17|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Requested Execution Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T013 The Requested Execution Date of the_<br>_SEPA Credit Transfer instruction._<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
||1..1||**XML Tag**|xs:choice|
|2.18|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Requested Execution Date<br>+++Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date<br>Specified date.<br>Dt<br>ISODate|
|2.19|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Requested Execution Date<br>+++DateTime|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date Time<br>Specified date and time.<br>DtTm<br>ISODateTime|
|2.20|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Pooling Adjustment Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Pooling Adjustment Date<br>Date used for the correction of the value date of a<br>cash pool movement that has been posted with a<br>different value date.<br>PoolgAdjstmntDt<br>ISODate|
|2.21|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||**Type**|PartyIdentification135|
|2.22|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P001 Name of the Originator_<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|

<!-- page 94 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.23|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P005 Address of the Originator_<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden. The use of ‘Country’ is_<br>_mandatory when either the Debtor Agent or_<br>_Creditor Agent is located in a non-EEA SEPA_<br>_country or territory._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.24|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.25|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_..70_|
|2.26|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Sub Department|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.27|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.28|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lth_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.29|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Building Name|**_eng_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 95 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.30|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.31|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.32|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Room|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.33|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.34|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.35|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Town Location Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.36|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.37|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.38|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 96 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.39|0..2|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70|
||||**_SEPA Length_**|_1_<br>_..70_|
|2.40|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Identification|<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|<br>_AT-P004 Originator Identification Code_<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.41|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||<br>**Type**|OrganisationIdentification29|
|2.42|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either 'Date and Place of Birth' or one occurence_<br>_of 'Other' is allowed_<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||<br>**Type**|PersonIdentification13|
|2.43|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>|
||||**Pattern**|[A-Z]{2,2}|
|2.44|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
||||**Type**|Contact4|
|2.45|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Te**|CashAccount38|
|2.46|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Identification|**yp**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id<br>AccountIdentification4Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 97 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.47|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Identification<br>++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|_AT-D001 The IBAN of the account of the_<br>_Originator_<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier<br>|
||||**Pattern**|[A-Z]{2,2}[0-9]{2,2}[a-zA-Z0-9]{1,30}|
|2.48|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr|
||||**Type**|GenericAccountIdentification1|
|2.49|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Type<br>Specifies the nature, or use of the account.<br>Tp<br>CashAccountType2Choice|
|2.50|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|
|2.51|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 98 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.52|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Account<br>+++Proxy|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>**_(s)_** _AT-P003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned._<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.|
||||**XML Tag**<br>**Type**|Prxy<br>ProxyAccountIdentification1|
|2.53|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent|**ISO Name**<br>**ISO Definition**|Debtor Agent<br>Financial institution servicing an account for the<br>debtor.|
||||**XML Tag**<br>|DbtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.54|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>|**_(s)_** _Either 'BICFI' or ‘Other/Identification’ must be_<br>_used._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>|
||||**XML Tag**|FinInstnId|
||||**Type**|FinancialInstitutionIdentification18|
|2.55|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++BICFI|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-D002 The BIC code of the Originator PSP._<br>BICFI<br>Code allocated to a financial institution by the<br>ISO 9362 Registration Authority as described in<br>ISO 9362 "Banking - Banking<br>telecommunication messages - Business identifier<br>code (BIC)".<br>BICFI<br>BICFIDec2014Identifier<br>[A-Z0-9]{4,4}[A-Z]{2,2}[A-Z0-9]{2,2}([A-<br>Z0-9]{3,3}){0,1}|
|2.56|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Clearing System Member Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System Member Identification<br>Information used to identify a member within a<br>clearing system.<br>ClrSysMmbId<br>ClearingSystemMemberIdentification2|
|2.57|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++LEI|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|LEI<br>Legal entity identifier of the financial institution.<br>LEI<br>LEIIdentifier<br>[A-Z0-9]{18,18}[0-9]{2,2}|

<!-- page 99 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.58|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Name<br>Name by which an agent is known and which is<br>usually used to identify that agent.<br>Nm<br>Max140Text<br>1<br>**..** 140<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _140_|
|2.59|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.60|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an agent, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>|
|||++++Other|**Type**|GenericFinancialIdentification1|
|2.61|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Other<br>+++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Only "NOTPROVIDED" is allowed._<br>Identification<br>Unique and unambiguous identification of a<br>person.<br>Id<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.62|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Scheme Name<br>Name of the identification scheme.<br>SchmeNm<br>FinancialIdentificationSchemeName1Choice|
|||+++++Scheme Name|||
|2.63|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Financial Institution Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Issuer<br>Entity that assigns the identification.<br>Issr<br>Max35Text<br>1<br>**..** 35<br><br>|
|||+++++Issuer|**_SEPA Length_**|_1_<br>_.._ _35_|
|2.64|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent<br>+++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId<br>BranchData3|
|2.65|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|

<!-- page 100 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.66|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Instruction For Debtor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Instruction For Debtor Agent<br>Further information related to the processing of<br>the payment instruction, that may need to be<br>acted upon by the debtor agent, depending on<br>agreement between debtor and the debtor agent.<br>Usage: when present, then the instructions for the<br>debtor agent apply for all credit transfer<br>transaction information occurrences, present in<br>the payment information.<br>InstrForDbtrAgt<br>Max140Text<br>1<br>**..** 140<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _140_|
|2.67|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>PartyIdentification135|
|2.68|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P006 Name of the Originator Reference_<br>_Party_<br>**_(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.69|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr|
||||**Type**|PostalAddress24|
|2.70|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P007 Identification code of the Originator_<br>_Reference Party_<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.71|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Either ‘AnyBIC', 'LEI' and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||<br>**Type**|OrganisationIdentification29|
|2.72|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 101 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.73|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.74|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
||||**Type**|Contact4|
|2.75|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Charge Bearer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restr_**<br>|**_(s)_** _Only "SLEV" is allowed._<br>_It is recommended that this element be specified_<br>_at ‘Payment Information’ level._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>ChrgBr<br>ChargeBearerType1Code<br>**_ictions_**<br>|
||||**_SLEV_**|_FollowingServiceLevel_|
|||||_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|2.76|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Charges Account|**ISO Name**<br>**ISO Definition**|Charges Account<br>Account used to process charges associated with<br>a transaction.|
||||**XML Tag**|Usage: Charges account should be used when<br>charges have to be booked to an account different<br>from the account identified in debtor's account.<br>ChrgsAcct|
||||<br>**Type**|CashAccount38|
|2.77|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Charges Account Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Charges Account Agent<br>Agent that services a charges account.<br>Usage: Charges account agent should only be<br>used when the charges account agent is different<br>from the debtor agent.<br>ChrgsAcctAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.78|1..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Credit Transfer Transaction Information<br>Provides information on the individual<br>transaction(s) included in the message.<br>CdtTrfTxInf|
||||<br>**Type**|CreditTransferTransaction34|
|2.79|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Identification<br>Set of elements used to reference a payment<br>instruction.<br>PmtId<br>PaymentIdentification6|

<!-- page 102 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.80|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification<br>++++Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Instruction Identification<br>Unique identification as assigned by an<br>instructing party for an instructed party to<br>unambiguously identify the instruction.<br>Usage: The instruction identification is a point to<br>point reference that can be used between the<br>instructing party and the instructed party to refer<br>to the individual instruction. It can be included in<br>several messages related to the instruction.<br>InstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.81|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification<br>++++End To End Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 Originator’s Reference of the SEPA_<br>_Credit Transfer Instruction._<br>End To End Identification<br>Unique identification assigned by the initiating<br>party to unambiguously identify the transaction.<br>This identification is passed on, unchanged,<br>throughout the entire end-to-end chain.<br>Usage: The end-to-end identification can be used<br>for reconciliation or to link tasks relating to the<br>transaction. It can be included in several<br>messages related to the transaction.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.82|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Identification<br>++++UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>|
|||||f0-9]{3}-[a-f0-9]{12}|
|2.83|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _'Payment Type Information' must be present_<br>_either here or directly under ‘Payment_<br>_Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation26|
|2.84|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>Priority2Code|
|2.85|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Service Level|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Usage is recommended._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||1..1||**Type**<br>**XML Tag**|ServiceLevel8Choice<br>xs:choice|

<!-- page 103 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.86|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Service Level<br>+++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>**_SEPA Code Restr_**|_AT-T001 Identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_<br>**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_<br>_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|2.87|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Service Level<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.88|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Local Instrument|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm|
||||**Type**|LocalInstrument2Choice|
||1..1||**XML Tag**|xs:choice|
|2.89|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Local Instrument<br>+++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only "PERI" is allowed._<br>_The mixing of "PERI" with other Local_<br>_Instrument values or with no Local Instrument_<br>_value at all in the same message is not allowed,_<br>_unless bilaterally agreed between Originator and_<br>_Originator PSP._<br>Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
||||**_SEPA Code Restr_**<br>|**_ictions_**<br>|
||||**_PERI_**|_PaymentWithERI_<br>_Credit transfer contains Extended Remittance_<br>_Information (ERI) as defined within the_<br>_applicable scheme._|
|2.90|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Local Instrument<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 104 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.91|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Category Purpose|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>**_(s)_** _Depending on the agreement between the_<br>_Originator and the Originator PSP, ‘Category_<br>_Purpose’ may be forwarded to the Beneficiary_<br>_PSP._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp<br>|
||||**Type**|CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|
|2.92|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Category Purpose<br>+++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.93|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Payment Type Information<br>++++Category Purpose<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br><br>|
|||+++++Proprietary|**_SEPA Length_**|_1_<br>_.._ _35_|
|2.94|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||<br>**Type**|AmountType4Choice|
||1..1||**XML Tag**|xs:choice|
|2.95|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Amount<br>++++Instructed Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the Credit Transfer in Euro._<br>**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Instructed Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>InstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 105 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.96|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Amount<br>++++Equivalent Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Equivalent Amount<br>Amount of money to be moved between the<br>debtor and creditor, expressed in the currency of<br>the debtor's account, and the currency in which<br>the amount is to be moved.<br>EqvtAmt<br>|
||||**Type**|EquivalentAmount2|
|2.97|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Exchange Rate Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Exchange Rate Information<br>Provides details on the currency exchange rate<br>and contract.<br>XchgRateInf|
||||**Type**|ExchangeRate1|
|2.98|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Charge Bearer|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Only "SLEV" is allowed._<br>_It is recommended that this element be specified_<br>_at ‘Payment Information’ level._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>ChrgBr|
||||**Type**<br>**_SEPA Code Rest_**|ChargeBearerType1Code<br>**_rictions_**|
||||**_SLEV_**|_FollowingServiceLevel_|
|||||_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|2.99|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Cheque Instruction<br>Set of elements needed to issue a cheque.<br>ChqInstr|
|||+++ChequeInstruction|**Type**|Cheque11|
|2.100|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||<br>**Type**|PartyIdentification135|
|2.101|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-P006 Name of the Originator Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _70_|
|2.102|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr|
|||++++Postal Address|**Type**|PostalAddress24|
|2.103|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P007 Identification Code of the Originator_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 106 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.104|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Identification<br>|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>|**_(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>|
|||+++++Organisation Identification|**XML Tag**<br>**Type**|OrgId<br>OrganisationIdentification29|
|2.105|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Identification<br>+++++Private Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>|
||||**Type**|PersonIdentification13|
|2.106|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>|
||||**Pattern**|[A-Z]{2,2}|
|2.107|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Debtor<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>|
|||++++ContactDetails|**Type**|Contact4|
|2.108|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 1|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 1<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If more than one intermediary agent is<br>present, then IntermediaryAgent1 identifies the<br>agent between the DebtorAgent and the<br>IntermediaryAgent2.<br>IntrmyAgt1|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.109|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Intermediary Agent 1Account<br>Unambiguous identification of the account of the<br>intermediary agent 1 at its servicing agent in the<br>payment chain.<br>IntrmyAgt1Acct<br>|
||||**Type**|CashAccount38|
|2.110|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 2|**ISO Name**<br>**ISO Definition**<br>**XML Ta**|Intermediary Agent 2<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If more than two intermediary agents are<br>present, then IntermediaryAgent2 identifies the<br>agent between the IntermediaryAgent1 and the<br>IntermediaryAgent3.<br>IntrmAt2|
||||**g**<br>**Type**|yg<br>BranchAndFinancialInstitutionIdentification6|
|2.111|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 2Account<br>Unambiguous identification of the account of the<br>intermediary agent 2 at its servicing agent in the<br>payment chain.<br>IntrmyAgt2Acct<br>CashAccount38|

<!-- page 107 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.112|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 3<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If IntermediaryAgent3 is present, then it<br>identifies the agent between the<br>IntermediaryAgent 2 and the CreditorAgent.<br>IntrmyAgt3<br>BranchAndFinancialInstitutionIdentification6|
|2.113|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Intermediary Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Intermediary Agent 3Account<br>Unambiguous identification of the account of the<br>intermediary agent 3 at its servicing agent in the<br>payment chain.<br>IntrmyAgt3Acct<br>|
||||**Type**|CashAccount38|
|2.114|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_e(s)_** _Only 'BICFI' is allowed_<br>_If the BIC is not indicated 'Creditor Agent'_<br>_structure is not to be used._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.115|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>CashAccount38|
|2.116|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Mandatory._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Type**|PartyIdentification135|
|2.117|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-E001 Name of the Beneficiary._<br>**_e(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|

<!-- page 108 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.118|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E004 The address of the Beneficiary._<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.119|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.120|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.121|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.122|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.123|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.124|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Building Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 109 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.125|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.126|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.127|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Room|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.128|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.129|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.130|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Town LocationName|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.131|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.132|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Country Sub Division|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|2.133|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Country|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|<br>Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 110 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.134|0..2|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Address Line|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.135|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E005 Beneficiary Identification Code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.136|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Identification<br>+++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|2.137|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.|
|||+++++Private Identification|**XML Tag**<br>**Type**|PrvtId<br>PersonIdentification13|
|2.138|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.139|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
|||++++ContactDetails|**Type**|Contact4|
|2.140|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Mandatory._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||<br>**Type**|CashAccount38|
|2.141|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id<br>AccountIdentification4Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 111 -->

|**#**|**SEPA**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>|
|---|---|---|---|---|
||**Mult**|||**SEPA Core Requirements**|
|2.142|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification<br>+++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier|
||||**Pattern**|[A-Z]{2,2}[0-9]{2,2}[a-zA-Z0-9]{1,30}|
|2.143|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr|
|||+++++Other|**Type**|GenericAccountIdentification1|
|2.144|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Type<br>Specifies the nature, or use of the account.<br>Tp<br>CashAccountType2Choice|
|2.145|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|
|2.146|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 112 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.147|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Creditor Account<br>++++Proxy|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>**_e(s)_** _AT-E003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned_<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.<br>Prxy<br>ProxyAccountIdentification1|
|2.148|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>PartyIdentification135|
|2.149|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-E007 Name of the Beneficiary Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..**140|
||||<br>**_SEPA Length_**|<br>_1_<br>_.._ _70_|
|2.150|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.151|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E010 Identification Code of the Beneficiary_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.152|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Identification<br>+++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Either ‘AnyBIC’, 'LEI' or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|

<!-- page 113 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.153|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Identification<br>+++++Private Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>|
||||**Type**|PersonIdentification13|
|2.154|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>++++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode|
||||**Pattern**|[A-Z]{2,2}|
|2.155|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Ultimate Creditor<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>|
|||++++ContactDetails|**Type**|Contact4|
|2.156|0..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Instruction For Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instruction For Creditor Agent<br>Further information related to the processing of<br>the payment instruction, provided by the<br>initiating party, and intended for the creditor<br>agent.<br>InstrForCdtrAgt|
||||<br>**Type**|InstructionForCreditorAgent1|
|2.157|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Instruction For Debtor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Instruction For Debtor Agent<br>Further information related to the processing of<br>the payment instruction, that may need to be<br>acted upon by the debtor agent, depending on<br>agreement between debtor and the debtor agent.<br>InstrForDbtrAgt<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|
|2.158|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>|_AT-T007 Purpose of the Credit Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers,<br>that is initiating party, (ultimate) debtor,<br>(ultimate) creditor to provide information<br>concerning the nature of the payment. Purpose is<br>a content element, which is not used for<br>processing by any of the agents involved in the<br>payment chain.<br>|
||||**XML Tag**<br>**Type**|Purp<br>Purpose2Choice|
||1..1||**XML Tag**|xs:choice|
|2.159|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Purpose<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Code<br>Underlying reason for the payment transaction, as<br>published in an external purpose code list.<br>Cd<br>ExternalPurpose1Code<br>1<br>**..** 4|
||||<br>**_SEPA Lth_**|_1_<br>_4_|
|2.160|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Purpose<br>++++Proprietary|**_eng_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Proprietary<br>Purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 114 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.161|0..<br>10|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Regulatory Reporting|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Regulatory Reporting<br>Information needed due to regulatory and<br>statutory requirements.<br>RgltryRptg<br>RegulatoryReporting3|
|2.162|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Tax<br>Provides details on the tax.<br>Tax<br>|
|||+++Tax|**Type**|TaxInformation8|
|2.163|0..<br>10|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Related Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Related Remittance Information<br>Provides information related to the handling of<br>the remittance information by any of the agents in<br>the transaction processing chain.<br>RltdRmtInf|
||||**Type**|RemittanceLocation7|
|2.164|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf|
||||**Type**|RemittanceInformation16|
|2.165|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Unstructured|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T010 The unstructured Remittance_<br>_Information sent by the Originator to the_<br>_Beneficiary in the SEPA Credit Transfer_<br>_Instruction._<br>**_(s)_** _Only one occurrence of ‘Unstructured’ is_<br>_allowed._<br>_If the commercial trade name of the payee is_<br>_different from its legal name (AT-E001 The name_<br>_of the Beneficiary), then the commercial trade_<br>_name must be provided here. The location of_<br>_where the transaction took place (if different_<br>_from AT-E004 The address of the Beneficiary) as_<br>_well as the transaction date and time can also be_<br>_provided here. Each piece of information must be_<br>_followed by a slash to clearly differentiate from_<br>_the other information included under this data_<br>_element (a special character other than a slash_<br>_can be used instead (e.g., “+”) in case the slash_<br>_is used for other purposes). [Example: The_<br>_Shopping Paradise/Boulevard des Marchands_<br>_123/2020-12-24T11:37/Purchase Nr_<br>_1234567890AZ - Merry Christmas.] For further_<br>_information, please refer to “EPC088-22 EPC_<br>_Guidance Document – Improve Transparency for_<br>_Retail Payment End-Users”._<br>Unstructured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in an<br>unstructured form.<br>Ustrd<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|

<!-- page 115 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to**|**-PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.166|1..<br>999|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T011 The structured Remittance Information_<br>_sent by the Originator to the Beneficiary in the_<br>_SEPA Credit Transfer Instruction._<br>**_le(s)_** _Mandatory._<br>_Up to 999 occurences of 'Structured' are allowed._<br>_In each occurence of 'Structured' the tags and the_<br>_data within the ‘Structured’ element (i.e._<br>_excluding <Strd> and </Strd>) must not exceed_<br>_280 characters in length._<br>Structured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in a<br>structured form.<br>Strd<br>|
||||**Type**|StructuredRemittanceInformation16|
|2.167|0..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++ReferredDocumentInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Information<br>Provides the identification and the content of the<br>referred document.<br>RfrdDocInf<br>ReferredDocumentInformation7|
|2.168|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Amount<br>Provides details on the amounts of the referred<br>document.<br>RfrdDocAmt<br>RemittanceAmount2|
|||+++++ReferredDocumentAmount|||
|2.169|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_le(s)_** _When present, the Debtor PSP is not obliged to_<br>_validate the reference information._<br>_When used both ‘Type’ and ‘Reference’ must be_<br>_present._<br>Creditor Reference Information<br>Reference information provided by the creditor to<br>allow the identification of the underlying<br>documents.<br>CdtrRefInf<br>|
||||**Type**|CreditorReferenceInformation2|
|2.170|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>Type<br>Specifies the type of creditor reference.<br>Tp|
|||+++++Creditor Reference Information<br>++++++Type|**Type**|CreditorReferenceType2|
|2.171|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Code Or Proprietary<br>Coded or proprietary format creditor reference<br>type.<br>CdOrPrtry<br>CreditorReferenceType1Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 116 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.172|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary<br>++++++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only "SCOR" is allowed._<br>Code<br>Type of creditor reference, in a coded form.<br>Cd<br>DocumentType3Code|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SCOR_**|_StructuredCommunicationReference_<br>_Document is a structured communication_<br>_reference provided by the creditor to identify the_<br>_referred transaction._|
|2.173|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Code Or Proprietary<br>++++++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Creditor reference type, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.174|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Type<br>+++++++Issuer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if ‘Reference’ is populated with an_<br>_identifier issued or governed by a known_<br>_institution. E.g. “ISO” should be mentioned here_<br>_if ‘Reference’ is populated with a RF Creditor_<br>_Reference (ISO 11649)._<br>Issuer<br>Entity that assigns the credit reference type.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 117 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|
|2.175|1..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Creditor Reference Information<br>++++++Reference|**_SEPA Usage Rule(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>_If a Creditor Reference contains a check digit,_<br>_the receiving PSP is not required to validate this._<br>_If the receiving PSP validates the check digit and_<br>_if this validation fails, the PSP may continue its_<br>_processing and send the transaction to the next_<br>_party in the chain._<br>_RF Creditor Reference must be used (ISO 11649)_<br>_in case “ISO” is mentioned under ‘Issuer'._<br>**ISO Name**<br>Reference<br>**ISO Definition**<br>Unique reference, as assigned by the creditor, to<br>unambiguously refer to the payment transaction.<br>Usage: If available, the initiating party should<br>provide this reference in the structured remittance<br>information, to enable reconciliation by the<br>creditor upon receipt of the amount of money.<br>If the business context requires the use of a<br>creditor reference or a payment remit<br>identification, and only one identifier can be<br>passed through the end-to-end chain, the<br>creditor's reference or payment remittance<br>identification should be quoted in the end-to-end<br>transaction identification.<br>**XML Tag**<br>Ref<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_35_|
|2.176|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured|<br><br>_.._ <br>**ISO Name**<br>Invoicer<br>**ISO Definition**<br>Identification of the organisation issuing the<br>invoice, when it is different from the creditor or<br>ultimate creditor.<br>**XML Tag**<br>Invcr|
|||+++++Invoicer|<br>**Type**<br>PartyIdentification135|
|2.177|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured|**ISO Name**<br>Invoicee<br>**ISO Definition**<br>Identification of the party to whom an invoice is<br>issued, when it is different from the debtor or<br>ultimate debtor.<br>**XML Tag**<br>Invcee|
|||+++++Invoicee|<br><br>**Type**<br>PartyIdentification135|
|2.178|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Tax Remittance|**ISO Name**<br>Tax Remittance<br>**ISO Definition**<br>Provides remittance information about a payment<br>made for tax-related purposes.<br>**XML Tag**<br>TaxRmt<br>**Type**<br>TaxInformation7|
|2.179|0..1|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++GarnishmentRemittance|**ISO Name**<br>Garnishment Remittance<br>**ISO Definition**<br>Provides remittance information about a payment<br>for garnishment-related purposes.<br>**XML Tag**<br>GrnshmtRmt<br>**Type**<br>Garnishment3|
|2.180|0..1|<br>Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Remittance Information<br>++++Structured<br>+++++Additional Remittance Information|**_SEPA Usage Rule(s)_** _Only one occurrence is allowed._<br>**ISO Name**<br>Additional Remittance Information<br>**ISO Definition**<br>Additional information, in free text form, to<br>complement the structured remittance<br>information.<br>**XML Tag**<br>AddtlRmtInf<br>**Type**<br>Max140Text<br>**ISO Length**<br>1<br>**..** 140<br>**_SEPA Length_**<br>_1_<br>_.._ _140_|

<!-- page 118 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Customer-to-**|**PSP Credit Transfer Information with ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.181|0..n|Customer Credit Transfer Initiation V09<br>+Payment Information<br>++Credit Transfer Transaction Information<br>+++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|3.0|0..n|Customer Credit Transfer Initiation V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 119 -->

- **3** **<u>LIST OF CHANGES IN THE CREDIT TRANSFER CUSTOMER-TO-PSP IMPLEMENTATION GUIDELINES RELATIVE TO 2023 V1.1</u>**

## **_Note: This list is for informational purposes only. The changes included in the body of the document are the ones in effect and also encompass those resulting from errata document EPC050-23._**

## **SYMBOLS USED**

1. Column one contains the identification number of the Change

2. Column two contains the reference(s) to the relevant Index Number

3. Column three contains the reference(s) to the relevant section or message element (including full path)

4. Column four contains a description of the change

5. Column five contains the type of change:

   - TYPO:  Typing and layout errors

   - CLAR:  Clarification of the text

   - CHAN:  Change in or further alignment with the Rulebook content

   - ISOU: Update resulting from migration to 2019 message version of ISO standard.

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
|1.||0.1 References|Inclusion of following references:<br>-<br>EPC153-22 EPC Guidance Document: Provision of<br>Addresses under the EPC Payment Schemes<br>-<br>EPC088-22 EPC Guidance Document – Improve<br>Transparencyfor Retail PaymentEnd-Users|CHAN|
|2.  <br>**2.1 C**|<br>**ustome**|1.7 Change over date<br>**r-to-PSP Credit Transfer**|Inclusion of note: As of 22 November 2026, only the use<br>of structured and hybrid addresses will be allowed (i.e.<br>the provision of unstructured addresses is no longer<br>allowed as from this date). For further details, please<br>see EPC Guidance Document “Provision of Addresses<br>under the EPC Payment Schemes” [10].<br>**Information (DS-01)**|CHAN|
|3.|<sup>2.23</sup>|Customer Credit Transfer<br>Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory. At<br>least one occurrence of ‘Address line’ is mandatory.|CHAN|

<!-- page 120 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
||||UNSTRUCTURED: (As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed -<br>based on available information at the moment of<br>publication): At least one occurrence of ‘Address line’ is<br>mandatory. ‘Postal Address’ sub-elements other than<br>‘Address Line’ and ‘Country’ are forbidden. The use of<br>‘Country’ is mandatory  when either the Debtor Agent or<br>Creditor Agent is located in a non-EEA SEPA country or<br>territory.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’~~<br>~~sub-elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed; it~~<br>~~is recommended when either the Debtor Agent or~~<br>~~Creditor Agent is a non-EEA SEPA PSP. If 'Address Line'~~<br>~~is not used, then at least 'Town Name' and 'Country'~~<br>~~must be used.~~||
|4.|<sup>2.39</sup>|Customer Credit Transfer<br>Initiation V09<br>+Payment Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|SEPA Usage Rule updated as follows:<br>“Up to two occurrences are allowed.”<br>~~Only two occurrences are allowed. If ‘Address Line’ is~~<br>~~used, then ‘Postal Address’ sub-elements other than~~<br>~~‘Country’ are forbidden. A combination of ‘Address Line’~~<br>~~and 'Country’ is allowed; it is recommended when either~~<br>~~Debtor Agent or Creditor Agent is a non-EEA SEPA PSP.~~|CHAN|
|5.|<sup>2.41</sup>|Customer Credit Transfer<br>Initiation V09<br>+Payment Information<br>++Debtor<br>+++Identification<br>++++Organisation<br>Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of ‘Other’<br>is allowed.”|CHAN|
|6.|<sup>2.71</sup>|Customer Credit Transfer<br>Initiation V09<br>+Payment Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation<br>Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of ‘Other’<br>is allowed.”|CHAN|
|7.|<sup>2.104</sup>|Customer Credit Transfer<br>Initiation V09<br>+Payment Information<br>++Credit Transfer<br>Transaction Information<br>+++Ultimate Debtor<br>++++Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of ‘Other’<br>is allowed.”|CHAN|
|8.|<sup>2.118</sup>|Customer Credit Transfer<br>Initiation V09<br>+Payment Information<br>++Credit Transfer<br>Transaction Information<br>+++Creditor<br>++++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory. At<br>least one occurrence of ‘Address line’ is mandatory.<br>UNSTRUCTURED: (As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed -<br>based on available information at the moment of<br>publication): At least one occurrence of ‘Address line’ is<br>mandatory. ‘Postal Address’ sub-elements other than<br>‘Address Line’ and ‘Country’ are forbidden.”|CHAN|

<!-- page 121 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
||||~~If ‘Address Line’ is used, then ‘Postal Address’~~<br>~~sub-elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed. If~~<br>~~'Address Line' is not used, then at least 'Town Name'~~<br>~~and 'Country' must be used.~~||
|9.|<sup>2.134</sup>|Customer Credit Transfer<br>Initiation V09<br>+Payment Information<br>++Credit Transfer<br>Transaction Information<br>+++Creditor<br>++++Postal Address<br>+++++Address Line|SEPA Usage Rule updated as follows:<br>“Up to two occurrences are allowed.”<br>~~Only two occurrences are allowed. If ‘Address Line’ is~~<br>~~used, then ‘Postal Address’ sub-elements other than~~<br>~~‘Country’ are forbidden. A combination of ‘Address Line’~~<br>~~and 'Country’ is allowed.~~|CHAN|
|**2.2 P**|**SP-to-Cu**|**stomer Reject, Negativ**|**e or Positive Confirmation (based on DS-03)**||
|||221|||
|10.||..|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘The Type of R-message’ in DS-03 is<br>implied by the ‘Message Name’, ‘pain.002.001.10’, the<br>‘Original Message Name Identification’**must begin**<br>**with ‘pain.001’ (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pain.001.001.09’~~**~~,~~‘Group Status’ or ‘Payment<br>Information Status’ or ‘Transaction Status’ set to “RJCT”<br>and in case of an ERI transaction ‘Local<br>Instrument/Code’ set to “PERI” (Payment with ERI).”|CHAN|
|11.|<sup>2.2</sup>|Customer Payment Status<br>Report V10<br>+Original Group<br>Information And Status<br>++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pain.001.001.09 is allowed~~. Must begin with<br>‘pain.001’. The addition of a variant number and version<br>number is optional.”|CHAN|
|**2.3 T**<br>**Credi**|**ransfer**<br>**t Transf**|**Back of Received SCT In**<br>**er Information (DS-01)**|**st without Originator IBAN - based on a Customer-to**<br>**– same updates as in section 2.1**|**-PSP**|
|**2.4 C**<br>**Infor**<br>**01) –**|**ustomer**<br>**mation o**<br>**same u**|**-to-PSP Credit Transfer**<br>**ption as per Annex V ‘E**<br>**pdates as in section 2.1**|**Information with use of the Extended Remittance**<br>**xtended Remittance Information’ of the SCT ruleboo**<br>|**k (DS-**|
