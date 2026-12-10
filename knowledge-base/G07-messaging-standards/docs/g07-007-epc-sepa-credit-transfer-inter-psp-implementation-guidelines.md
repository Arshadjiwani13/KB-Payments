---
document_id: g07-007
title: EPC — SEPA Credit Transfer Inter-PSP Implementation Guidelines (EPC115-06, 2025 v1.0)
group: G07
group_title: Payment Messaging Standards
also_in:
- G01
source: European Payments Council
regulator: EPC
jurisdiction: EU
doc_type: specification
tier: 1A
status: in-force
effective_date: '2025-10-05'
licence: public
source_url: https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC115-06%20SCT%20Inter-PSP%20IG%202025%20V1.0.pdf
format: pdf
page_count: 307
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 9f8b5a93c7374240a55c508f7f22ce494a450a116587f9ccf3ba363111b90f14
converter: pymupdf4llm/2.0
tags:
- epc
- eu
- g07
- iso20022
- sepa
- specification
---

# EPC — SEPA Credit Transfer Inter-PSP Implementation Guidelines (EPC115-06, 2025 v1.0)

> **Publisher:** European Payments Council · **Jurisdiction:** EU · **Type:** specification · **Tier:** 1A · **Status:** in-force · **Date:** 2025-10-05  
> **Source:** <https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC115-06%20SCT%20Inter-PSP%20IG%202025%20V1.0.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 307 · **Original:** [g07-007-epc-sepa-credit-transfer-inter-psp-implementation-guidelines.pdf](../originals/g07-007-epc-sepa-credit-transfer-inter-psp-implementation-guidelines.pdf)  
> Interbank pacs.008/pacs.004/camt.056 rules for SCT under the 2025 rulebook v1.1 (ISO 20022 2019 version)

---

<!-- page 1 -->

**Published on 30 September 2026**

**<u>Important update</u>**

**The EPC has decided to delay the end date for the unstructured address format, from 15 November 2026 (initially 22 November 2026) to a future still to be defined date. The new end date will be determined in due course based on market and payment industry developments.**

**Accordingly, the EPC will continue to support unstructured addresses beyond the previously announced deadline, and any reference to the 22 November 2026 deadline in this document should be disregarded.**

# **SEPA Credit Transfer Scheme Inter-PSP Implementation Guidelines**

**EPC115-06 / 2025 Version 1.0  / Date issued: 28 November 2024 / Date effective: 5 October 2025 Public**

### **Abstract**

This document sets out the rules for implementing Version 1.1 of the 2025 SEPA Credit Transfer Scheme Rulebook, based on the 2019 message version of the ISO 20022 standard.

<!-- page 2 -->

## **TABLE OF CONTENTS**

|**0**<br>**DOCUMENT INFORMATION  … 3**|
|---|
|0.1 REFERENCES … 3|
|0.2 CHANGEHISTORY … 4|
|0.3 PURPOSE OFDOCUMENT … 4|
|**1**<br>**INTRODUCTION  … 6**|
|1.1 COVERAGE OF THESEPA IMPLEMENTATIONGUIDELINES … 7|
|1.2 USE OF THESEGUIDELINES BY THE INSTRUCTING AND INSTRUCTED PARTIES … 8|
|1.3 NOTATIONCONVENTIONS … 8|
|1.4 CHARACTERSET … 10|
|1.5 GENERALMESSAGEELEMENTSPECIFICATIONS … 11|
|_1.5.1_<br>_BIC  … 11_|
|1.6 IMPLEMENTATION OFISO 20022 XMLRULES … 11|
|1.7 CHANGEOVERDATE … 11|
|**2**<br>**MANDATORY PSP-TO-PSP MESSAGES  … 12**|
|2.1 INTER-PSP PAYMENTDATASET(DS-02)  … 12|
|_2.1.1_<br>_Use of FI to FI Customer Credit Transfer (pacs.008.001.08)  … 12_|
|2.2 INTER-PSP RETURNSEPA CREDITTRANSFERDATASET(DS-03)  … 41|
|_2.2.1_<br>_Use of the Payment Return (pacs.004.001.09)  … 41_|
|_2.2.2_<br>_Message Element Specifications  … 56_|
|2.3 INTER-PSP REJECTSEPA CREDITTRANSFERDATASET(DS-03)  … 57|
|_2.3.1_<br>_Use of the FI to FI Payment Status Report (pacs.002.001.10)  … 57_|
|_2.3.2_<br>_Message Element Specifications  … 68_|
|2.4 INTER-PSP RECALL OFSEPA CREDITTRANSFERDATASET(DS-05)  … 69|
|_2.4.1_<br>_Use of FI-to-FI Payment Cancellation Request (camt.056.001.08)  … 69_|
|2.5 INTER-PSP NEGATIVERESPONSE TO ARECALL OFSEPA CREDITTRANSFERDATASET(DS-06) 79|
|_2.5.1_<br>_Use of Resolution of Investigation (camt.029.001.09)  … 79_|
|2.6 INTER-PSP POSITIVERESPONSE TO ARECALL OFSEPA CREDITTRANSFERDATASET(DS-06) . 90|
|_2.6.1_<br>_Use of inter-PSP return credit transfer message (pacs.004.001.09)  … 90_|
|2.7 REQUEST FORSTATUSUPDATE ON ARECALL OFSEPA CREDITTRANSFER … 105|
|_2.7.1_<br>_Use of the FI to FI Payment Status Request (pacs.028.001.03)  … 105_|
|2.8 REQUEST FORRECALL BY THEORIGINATORDATASET(DS-07)  … 113|
|_2.8.1_<br>_Use of FI-to-FI Payment Cancellation Request (camt.056.001.08)  … 113_|
|2.9 INTER-PSP NEGATIVERESPONSE TO THEREQUEST FORRECALL BY THEORIGINATORDATASET<br>(DS-08)  … 123|
|_2.9.1_<br>_Use of Resolution of Investigation (camt.029.001.09)  … 123_|
|2.10<br>INTER-PSP POSITIVERESPONSE TO THEREQUEST FORRECALL BY THEORIGINATORDATASET<br>(DS-08) 134|
|_2.10.1_<br>_Use of inter-PSP return credit transfer message (pacs.004.001.09)  … 134_|

<!-- page 3 -->

|2.11|REQUEST FORSTATUSUPDATE ON AREQUEST FORRECALL BY THEORIGINATOR … 149|
|---|---|
|_2.11.1_|_Use of FI To FI Payment Status Request (pacs.028.001.03)  … 149_|
|2.12|INTER-PSP SCT INQUIRYDATASET(DS-09)FORCLAIMNON-RECEIPT … 157|
|_2.12.1_|_Use of Claim Non-Receipt (camt.027.001.07)  … 157_|
|2.13|INTER-PSP NEGATIVERESPONSE TOCLAIMNON-RECEIPT(DS-10)  … 166|
|_2.13.1_|_Use of Resolution of Investigation (camt.029.001.09)  … 166_|
|2.14|INTER-PSP POSITIVERESPONSE TOCLAIMNON-RECEIPT(DS-10)  … 175|
|_2.14.1_|_Use of Resolution of Investigation (camt.029.001.09)  … 175_|
|2.15|INTER-PSP SCT INQUIRYDATASET(DS-09)FORCLAIM FORVALUEDATECORRECTION. 188|
|_2.15.1_|_Use of Request to Modify Payment (camt.087.001.06)  … 188_|
|2.16|INTER-PSP NEGATIVERESPONSE TOCLAIM FORVALUEDATECORRECTION(DS-10) ..... 197|
|_2.16.1_|_Use of Resolution of Investigation (camt.029.001.09)  … 197_|
|2.17<br>REQUEST|INTER-PSP POSITIVERESPONSE TOCLAIM FORVALUEDATECORRECTION(DS-10)WITH<br>FOR INTER-PSPFEE AND/OR INTEREST COMPENSATION … 207|
|_2.17.1_|_Use of Resolution of Investigation (camt.029.001.09)  … 207_|
|2.18<br>10)|INTER-PSP CONFIRMEDPOSITIVERESPONSE TOCLAIM FORVALUEDATECORRECTION(DS-<br> … 223|
|_2.18.1_|_Use of Resolution of Investigation (camt.029.001.09)  … 223_|
|2.19|INTER-PSP FEE AND/ORCOMPENSATIONPAYMENTDATASET(DS-11) … 239|
|_2.19.1_|_Use of FI to FI Customer Credit Transfer (pacs.008.001.08)  … 239_|
|2.20|REQUEST FORSTATUSUPDATE ON ASCT INQUIRY … 259|
|_2.20.1_|_Use of FI To FI Payment Status Request (pacs.028.001.03)  … 259_|
|2.21|INTER-PSPPAYMENT WITH USE OF THEEXTENDEDREMITTANCEINFORMATION OPTION.... 267|
|_2.21.1_|_Use of FI to FI Customer Credit Transfer (pacs.008.001.08)  … 267_|

**3 LIST OF CHANGES IN THE CREDIT TRANSFER INTER-PSP IMPLEMENTATION GUIDELINES - RELATIVE TO 2023 V1.1  … 297**

<!-- page 4 -->

### **0** **<u>DOCUMENT INFORMATION</u>**

### **0.1 References**

This section lists relevant documents of interest.

||**Document**<br>**Number**|**Title**|**Issued by:**|
|---|---|---|---|
|[1]|EPC125-05|SEPA Credit Transfer Scheme Rulebook 2025 Version<br>1.1, including Annex V - Extended Remittance<br>Information to the SCT Rulebook (document EPC 152-<br>18)|EPC|
|[2]|-|ISO 20022 XML Credit Transfers and Related<br>Messages:<br>•<br>Initiation<br>•<br>Clearing and Settlement<br>•<br>Exceptions & Investigations<br>Note: The 2025 IGs are based on the 2019 message<br>version of ISO 20022.|ISO 20022|
|[3]|ISO 3166|Country Codes|ISO|
|[4]|ISO 4217|Currency Code List|ISO|
|[5]|ISO 9362|Business Identifier Codes (BIC)|ISO|
|[6]|ISO 13616|IBAN: International Bank Account Number|ISO<sup>1</sup>|
|[7]|ISO 11649|Structured creditor reference to remittance<br>information|ISO|
|[8]|EPC217-08|SEPA Requirements for an Extended Character Set|EPC|
|[9]|EPC230-15|Clarification Paper on the Use of Slashes in<br>References, Identifications and Identifiers|EPC|
|[10]|EPC153-22|EPC Guidance Document: Provision of Addresses<br>under the EPC Payment Schemes|EPC|
|[11]|EPC088-22|EPC Guidance Document – Improve Transparency for<br>Retail Payment End-Users|EPC|

> 1 See also <u>https://www.swift.com/standards/data-standards/iban-international-bank-accountnumber</u>

<!-- page 5 -->

### **0.2 Change History**

|**Issue number**|**Dated**|**Reason for revision**|
|---|---|---|
|V1.0|20060824|Approved under the authority of the EPC Plenary March 2006|
|V2.1|20060929|EPC Plenary approval 27 September 2006|
|V2.2|20061213|EPC Plenary approval 13 December 2006|
|V2.21|20070316|OITS WB4 TF1 review of the customer-to-PSP initiation<br>messages, 1 March 2007 and the specifications of the<br>Originator and Beneficiary Reference Parties|
|V2.3|20070619|Approved by the EPC June Plenary 2007|
|V3.2|20080624|EPC Plenary approval 24 June 2008|
|V3.3|20091101|EPC Plenary approval October 2009|
|V4.0|20091101|EPC Plenary approval October 2009|
|V5.0|20101001|EPC Plenary approval September 2010|
|V6.0|20111117|EPC Plenary approval September 2011|
|V7.0|20121130|EPC Plenary approval September 2012|
|V8.0|20141125|EPC Plenary approval October 2014|
|2017 V1.0|20161103|Approval by the November 2016 Scheme Management Board|
|2017 V1.1|20171114|Approval by the October 2017 Scheme Management Board|
|2017 V2.0|20171220|Approval by the October 2017 Scheme Management Board|
|2017 V2.1|20180628|Approval by the October 2017 Scheme Management Board|
|2019 V1.0|20181031|Approval by the October 2018 Scheme Management Board|
|2021 V1.0|20201029|Approval by the October 2020 Scheme Management Board|
|2023 v1.0|20220428|Approval by the April 2022 Scheme Management Board|
|2025 V1.0|20241031|Approval<br>by<br>the<br>October<br>2024<br>Payment<br>Scheme<br>Management Board (PSMB)|

### **0.3 Purpose of Document**

The objective of these Guidelines is to define the rules to be applied to the interPayment Service Provider (PSP) ISO 20022 XML message standards for the implementation of the SEPA Credit Transfers as defined in the SEPA Credit Transfer Scheme Rulebook.

**Note:** The term “bank” has been replaced by “PSP” in all the EPC SEPA payment scheme rulebooks and associated implementation guidelines to formally reflect the changes introduced by the Payment Services Directive (PSD) to the categories of institutions that can offer payment services, and the variety in PSP categories that are eligible to adhere to the EPC SEPA payment schemes. However, please note that in the context of ISO, the term “bank” is still used.

<!-- page 6 -->

**Note:** The term ‘Customer’ is to be understood as ‘Payment Service User’ (PSU), meaning a natural or legal person making use of a payment service in the capacity of payer, payee, or both. Such person can take up the role of Originator and/or Beneficiary under the Scheme.”

<!-- page 7 -->

### **1** **<u>INTRODUCTION</u>**

This document sets out the SEPA rules for implementing the inter-PSP credit transfer ISO 20022 XML message standards. The SEPA Credit Transfer Scheme Rulebook defines data sets which are implemented in the relevant ISO 20022 XML message standard as follows:

|**SEPA Credit Transfer Scheme**<br>**Rulebook**|**ISO 20022 XML Message Standards**|
|---|---|
|DS-02_Inter-PSP Payment Dataset_<br>DS-11<br>_Inter-PSP_<br>_Fee_<br>_and/or_<br>_Compensation Payment Dataset_|FI to FI Customer Credit Transfer<br>(pacs.008.001.08)|
|DS-03_Reject or Return Credit Transfer_<br>_Dataset_|Return – Payment Return<br>(pacs.004.001.09)<br>Reject – FI to FI Payment Status Report<br>(pacs.002.001.10)|
|_DS-05 Recall of Credit Transfer Dataset_|FI to FI Payment Cancellation Request<br>(camt.056.001.08)|
|_DS-06 Response to Recall of Credit_<br>_Transfer Dataset_|Negative Response: Resolution of<br>Investigation (camt.029.001.09)<br>Positive Response: Payment Return<br>(pacs.004.001.09)|
|_DS-07_<br>_Request_<br>_for_<br>_Recall_<br>_by_<br>_the_<br>_Originator Dataset_|FI to FI Payment Cancellation Request<br>(camt.056.001.08)|
|_DS-08 Response to the Request for_<br>_Recall by the Originator Dataset_|Negative Response: Resolution of<br>Investigation (camt.029.001.09)<br>Positive Response: Payment Return<br>(pacs.004.001.09)|
|_Request for Status Update on a Request_<br>_for Recall (step CT-02.07 under 4.3.2.3)_<br>_Request for Status Update on a Request_<br>_for Recall by the Originator (step 4C_<br>_under 4.3.2.4)_|FI To FI Payment Status Request<br>(pacs.028.001.03)|
|_DS-09 SCT Inquiry Dataset_|Claim Non-Receipt (camt.027.001.07)<br>Request to Modify Payment<br>(camt.087.001.06)|
|_DS-10 Response-to-SCT-Inquiry Dataset_|Negative/Positive Response: Resolution<br>of Investigation (camt.029.001.09)|
|_Request for Status Update on a SCT_<br>_Inquiry (step iii under 4.4.1)_|FI To FI Payment Status Request<br>(pacs.028.001.03)|

The Guidelines for the inter-PSP credit transfer message standards are mandatory.

<!-- page 8 -->

### **1.1 Coverage of the SEPA Implementation Guidelines**

The purpose of the SEPA Implementation Guidelines, hereafter referred to as the Guidelines, is to provide guidance on the use of the Global ISO 20022 XML standards in making SEPA core payments as defined in the SEPA scheme rulebooks and supplemented by processing requirements.

The Guidelines are fully aligned to the SEPA core requirements as defined in the Rulebook and identify message elements needed for inter-PSP processing while recognising message elements that may be available for use in Additional Optional Services (AOS), as shown below.

|**G**|**lobal ISO 20022 XML Mess**|**age Standards**||
|---|---|---|---|
|**Message**<br>**elements from**<br>**the ISO**<br>**messages**<br>**corresponding to**<br>**Rulebook**<br>**requirements**|**Message elements that**<br>**are mandatory in the**<br>**ISO messages or**<br>**needed for Inter-PSP**<br>**Processing**|**Message**<br>**elements from**<br>**the ISO**<br>**messages**<br>**available for**<br>**use by AOS**<br>**within an EPC**<br>**Governance**<br>**framework**|**Message**<br>**elements**<br>**from ISO**<br>**messages**<br>**not**<br>**applicable to**<br>**SEPA**|
|**EPC Implementat**<br>**Core Mandator**<br>**el**<br>-<br>**to be used as**<br>-<br>**to be used wi**<br>**(from or com**<br>**Note: yellow field**<br>**specific way for a**|**ion Guidelines for SEPA**<br>**y subset, identifying**<br>**ements**<br>**defined in ISO**<br>**th SEPA usage rules**<br>**pleting the Rulebook)**<br>**s can be used in a**<br>**n AOS.**|**To be**<br>**developed and**<br>**documented by**<br>**AOS**<br>**Communities**|**Not available**<br>**for use in**<br>**SEPA**<br>**payments**|
||**SEPA Payments**|||

Figure 1

These Guidelines define the SEPA Core Mandatory Subset<sup>2</sup> of the Global ISO 20022 XML standard that consists of message elements:

- required in the Rulebook as business requirements

- needed for processing by PSPs and clearing and settlement mechanisms

These message elements define the **SEPA core service** and are denoted by yellow shading in the message structures given in the following chapters. Only these elements are further detailed with relevant SEPA core requirements, such as the use of the message element, its components or the values that must be used. Usage rules, for example, may indicate limits on the number of repetitions, or code value restrictions, while format rules may be used to indicate the allowable combinations of components of a message element.

> 2 The SEPA Core Mandatory Subset is hereafter known as the SEPA core service.

<!-- page 9 -->

These Guidelines also recognise message elements and the usage rules in the ISO 20022 XML standard that may be available for use in an AOS, subject to a governance framework to be defined by the EPC. The definition and documentation of these message elements are a matter for the AOS communities involved. These message elements are denoted by white shading.

Where there are message elements that do not apply to SEPA payments, these are denoted with red shading in the right-most column of the message structures. To date, few such message elements have been identified.

- **1.2 Use of these Guidelines by the instructing and instructed parties**<sup>**3**</sup>

   - SEPA core payments are executed using messages only containing message elements defined as part of the SEPA Core Mandatory Subset (shaded yellow in Figure 2).

   - Payments that include message elements that are defined and documented by AOS communities (shaded white/yellow in Figure 2) are considered as SEPA payments, but not as SEPA core payments.

   - It is the responsibility of the instructing PSP of the message to ensure that message elements defined for use in an AOS are only included in messages sent to AOS community members.

   - The instructed PSP receiving a message containing AOS-related message elements, but which is not a member of the AOS community, may ignore the information, that is, not use it for processing, nor forward it to the next party in the chain. The instructed PSP, however, may reject the message for this reason.

### **1.3 Notation Conventions**

The Guidelines are presented in a similar format than the one used in the ISO 20022 XML standard.

|**#**|**SEPA**<br>**Mul**|**Message Element**|**SEPA Core Requirements**|
|---|---|---|---|
|1.00|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2|**_SEPA Usage Rule(s)_**<br>_(e.g. Mandatory)_<br>**_SEPA Format Rule(s)_**<br>**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**|
||||(Yellow: Message Element that is part of the SEPA Core<br>Service)|
||1..1||**XML Tag**<br>xs:choice|

> 3 Instructing and instructed parties include CSMs.

<!-- page 10 -->

|1.01|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2<br>++++Sublevel 3|**_SEPA Rulebook_** _(Attribute used in Rulebook)_<br>**_SEPA Usage Rule(s)_**<br>(_e.g. Only ‘SEPA’ is allowed.)_<br>**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>(Yellow: Message Element that is part of the SEPA Core<br>Service)<br>**_SEPA Code restrictions_**|
|---|---|---|---|
||||**_SEPA_**<br>_SingleEuroPaymentsArea_<br>_Payment must be executed following the Single Euro_<br>_Payments Area scheme._|
|1.02|1..1|Message root<br>+Group Header<br>++Sublevel 1<br>+++Sublevel 2<br>++++Sublevel 3|**ISO Name**<br>**ISO Definition** <br>**XML Tag**<br>**Type**<br>(White: Message Element that is not part of the Core<br>Service but is available for use in a SEPA AOS)|
|1.0n|0..1|Message root<br>+Group Header<br>++Sublevel 1|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>(Red: Message Element that is not to be used in SEPA<br>Payments)|

Figure 2

### Where:

- Column 1 indicates the message element Index number specific to these Implementation Guidelines. .

Components of message elements that are not allowed in SEPA payments or where no SEPA requirements are defined are not displayed in full as the ISO 20022 XML standard applies.

- Column 2 indicates the mandatory or optional status and the number of repetitions defined by the SEPA Core Requirements, e.g.:

   - 0..1 element is optional and may only be present once

   - 0..n element is optional with unlimited repetition

   - 1..1 element is mandatory and must be present exactly once

   - 1..n element is mandatory with unlimited repetition

The displayed SEPA multiplicity may thus differ from the one of the ISO 20022 XML standard. When an element is shaded yellow, possible remaining ISO 20022 occurrences are available for use in an AOS.

Empty elements are not allowed (i.e. a message shall not contain elements without content).

- Column 3 indicates the full path of an element where the last line contains the name of the message element as defined in the ISO 20022 XML standard.

<!-- page 11 -->

When an element contains sub-elements these are indented to the right and noted with a plus sign (+) per level.

- Column 4 specifies in italic characters the SEPA Core Requirements as additional rules to those specified in the ISO 20022 XML standard, which are shown in non-italic characters.

   - When defined in the Rulebook, the attribute is indicated by the attribute name and where applicable, the number, i.e., AT-XXXX. Those message elements are shaded yellow.

   - When the message element relates to inter-PSP processing requirements, it is shaded yellow.

   - When the message element specified in the ISO 20022 XML standard is used for SEPA payments without change (regarding the definition and any usage rules), no specific SEPA Core requirements are provided and is shaded yellow.

   - When the message element is specified in the ISO 20022 XML standard as optional, but is mandatory in SEPA Core requirements, this is specified as ‘Mandatory’ and is shaded yellow.

   - When the message element is not available for use in SEPA payments, this is indicated with red shading. Note that these message elements are similarly not available for use in an AOS.

   - The SEPA length is indicated for every message element (if applicable), even if it is the same length as in the ISO 20022 XML standard.

Column 4 may also indicate conditional relations between message components or elements, e.g. either component 1 or component 2 must be present, component 1 and component 2 are mutually exclusive. For XML Tag “xs:choice” (containing just one subsequent component or element due to applied restrictions on subsequent components or elements) column 4 may indicate, that the “choice” nature is lost due to applied restrictions i.e. only one element is shaded yellow.

### **1.4 Character Set**

The character set issue centres on the use of the full set characters in the message elements. Two considerations are:

- While PSPs must be allowed to use the character set currently in use at national level,

- PSPs throughout SEPA cannot be required to support the full character set used in SEPA countries.

Therefore:

- The ISO 20022 XML messages allow for the full range of global language requirements (UTF-8).

- PSPs must be able to support the Latin character set commonly used in international communication, as follows: a b c d e f g h i j k l m n o p q r s t u v w x y z

   - A B C D E F G H I J K L M N O P Q R S T U V W X Y Z

   - 0 1 2 3 4 5 6 7 8 9

<!-- page 12 -->

/ - ? : ( ) . , '  +

Space

- References, identifications and identifiers must respect the following [9]:

   - Content is restricted to the Latin character set as defined above

   - Content must not start or end with a ‘/’

   - Content must not contain ‘//’s

Note: When a slash is used as delimiter between the attribute number (AT-XXXX) or code (ABCD) and the data content, no space is allowed directly after this slash.

However, there may be bilateral or multilateral agreements to support one or more sets of characters beyond the Latin character set referred to above.

### **1.5 General Message Element Specifications**

### **1.5.1 BIC**

The BIC used to identify financial institutions (Agents in the ISO 20022 XML standards) may be either BIC 11 or BIC 8.

Depending on the version of the ISO 20022 message used, the BIC of a financial institution may be populated either in a <BIC> or in a <BICFI> element (Note: the latter applies to the pacs.028.001.01, camt.027.001.06, camt.087.001.05 and camt.029.001.08 messages).

### **1.6 Implementation of ISO 20022 XML rules**

This document should be read in conjunction with the ISO 20022 XML message standards.

### **1.7 Change Over Date**

As from the change-over date, receiving PSPs may only receive messages, including the r-messages, in the new version.

**Note: As of 22 November 2026, only the use of structured and hybrid addresses will be allowed (i.e. the provision of unstructured addresses is no longer allowed as from this date). For further details, please see EPC Guidance Document “Provision of Addresses under the EPC Payment Schemes” [10].**

<!-- page 13 -->

### **2** **<u>MANDATORY PSP-TO-PSP MESSAGES</u>**

### **2.1 Inter-PSP Payment Dataset (DS-02)**

### **2.1.1 Use of FI to FI Customer Credit Transfer (pacs.008.001.08)**

The message is used to transport the Payment instruction from the Originator PSP to the Beneficiary PSP, directly or through intermediaries.

The message caters for bulk and single payment instructions.

**Note:** It is allowed to send a mix of DS-02 and DS-11 transactions, i.e. one pacs.008.001.08 message can contain ‘Credit Transfer Transaction Information’ blocks as per DS-02 (the present section) and DS-11 (Inter-PSP Fee and/or Compensation Payment, refer to section 2.19). In such case:

- ‘Payment Type Information’ must be present only in ‘Credit Transfer Transaction Information’ in order to allow mentioning under ‘Category Purpose’ the codes necessary for such Fee and/or Compensation Payment transactions,

- ‘Credit Transfer Transaction Information’ block(s) relating to DS-11 transaction(s) must be formatted as per section 2.19 (not 2.1).

**Note:** The present section only describes the transactions as per DS-02, i.e. the Inter-PSP Payment Dataset.

<!-- page 14 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FICustomer Credit Transfer V08|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FICustomer Credit Transfer V08<br>Scope<br>The<br>FinancialInstitutionToFinancialInstitutionCustom<br>erCreditTransfer message is sent by the debtor<br>agent to the creditor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system. It is used to move funds from a<br>debtor account to a creditor.<br>FIToFICstmrCdtTrf<br>FIToFICustomerCreditTransferV08|
|1.0|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader93|
|1.1|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg<br>BatchBookingIndicator|
|1.4|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|1.5|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>18|

<!-- page 15 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.6|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Total Interbank Settlement Amount|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_le(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>_The fractional part has a maximum of two digits._<br>Total Interbank Settlement Amount<br>Total amount of money moved between the<br>instructing agent and the instructed agent.<br>TtlIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>**_ts_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999999999.99_|
|1.7|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T051 Settlement Date of the Credit Transfer._<br>**_le(s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>|
||||**Type**|ISODate|
|1.8|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Information<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>SttlmInf|
||||<br>**Type**|SettlementInstruction7|
|1.9|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Settlement Method|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**|**_le(s)_** _Only "CLRG", "INGA" and "INDA" are allowed._<br>Settlement Method<br>Method used to settle the (batch of) payment<br>instructions.|
||||**XML Tag**|SttlmMtd|
||||**Type**|SettlementMethod1Code|
||||**_SEPA Code Res_**|**_trictions_**|
||||**_CLRG_**|_ClearingSystem_|
|||||_Settlement is done through a payment clearing_<br>_system._|
||||**_INDA_**|_InstructedAgent_<br>_Settlement is done by the agent instructed to_<br>_execute a payment instruction._|
||||**_INGA_**|_InstructingAgent_<br>_Settlement is done by the agent instructing and_<br>_forwarding the payment to the next party in the_<br>_payment chain._|
|1.10|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct|
||||**Type**|CashAccount38|
|1.11|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys<br>|
||||**Type**|ClearingSystemIdentification3Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 16 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.12|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Infrastructure through which the payment<br>instruction is processed, as published in an<br>external clearing system identification code list.<br>Cd<br>ExternalCashClearingSystem1Code<br>1<br>**..** 3<br>_1_<br>_..3_|
|1.13|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Proprietary|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Proprietary<br>Clearing system identification in a proprietary<br>form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.14|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Instructing Reimbursement Agent<br>Agent through which the instructing agent will<br>reimburse the instructed agent.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstgRmbrsmntAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.15|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructing reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstgRmbrsmntAgtAcct<br>CashAccount38|
|1.16|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Instructed Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If InstructedReimbursementAgent<br>contains a branch of the InstructedAgent, then the<br>party in InstructedAgent will claim<br>reimbursement from that branch/will be paid by<br>that branch.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstdRmbrsmntAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.17|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructed reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstdRmbrsmntAgtAcct<br>CashAccount38|
|1.18|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If ThirdReimbursementAgent contains a<br>branch of the InstructedAgent, then the party in<br>InstructedAgent will claim reimbursement from<br>that branch/will be paid by that branch.<br>ThrdRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 17 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.19|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct<br>CashAccount38|
|1.20|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _'Payment Type Information' must be present in_<br>_either ‘Group Header’ or ‘Credit Transfer_<br>_Transaction Information’._<br>_'Payment Type Information' must not be present_<br>_here in case this message contains a mix of_<br>_'Credit Transfer Transaction Information' related_<br>_to DS-02 and DS-11._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation28|
|1.21|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>Priority2Code|
|1.22|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl<br>ClearingChannel2Code|
|1.23|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl<br>|
||||**Type**|ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|1.24|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the SEPA_<br>_electronic credit transfer Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_<br>_Payment must be executed following the Single_<br>_Euro Paments Areascheme_|
|1.25|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_y  ._<br>Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 18 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.26|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_le(s)_** _Only used if bilaterally agreed between the_<br>_Debtor PSP and the Creditor PSP._<br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm<br>|
||||**Type**|LocalInstrument2Choice|
||1..1||**XML Tag**|xs:choice|
|1.27|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|1.28|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_.._ <br>Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|1.29|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>**_le(s)_** _Depending on the agreement between the_<br>_Originator and the Originator PSP, ‘Category_<br>_Purpose’ may be forwarded to the Beneficiary_<br>_PSP._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp<br>CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|
|1.30|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|1.31|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|1.32|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Instructing Agent|<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>**_le(s)_** _Only 'BICFI' is allowed_<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 19 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.33|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Credit Transfer Transaction Information<br>Set of elements providing information specific to<br>the individual credit transfer(s).<br>CdtTrfTxInf<br>CreditTransferTransaction39|
|2.1|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Payment Identification<br>Set of elements used to reference a payment<br>instruction.<br>PmtId<br>|
||||**Type**|PaymentIdentification7|
|2.2|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Instruction Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the instruction.<br>Usage: The instruction identification is a point to<br>point reference that can be used between the<br>instructing party and the instructed party to refer<br>to the individual instruction. It can be included in<br>several messages related to the instruction.<br>InstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s Reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_e(s)_** _A customer reference that must be passed on in_<br>_the end-to-end chain. In the event that no_<br>_reference was given, "NOTPROVIDED" must be_<br>_used._<br>End To End Identification<br>Unique identification, as assigned by the<br>initiating party, to unambiguously identify the<br>transaction. This identification is passed on,<br>unchanged, throughout the entire end-to-end<br>chain.<br>Usage: The end-to-end identification can be used<br>for reconciliation or to link tasks relating to the<br>transaction. It can be included in several<br>messages related to the transaction.<br>Usage: In case there are technical limitations to<br>pass on multiple references, the end-to-end<br>identification must be passed on throughout the<br>entire end-to-end chain.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 20 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.4|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_e(s)_** _Must contain a reference that is meaningful to_<br>_the Originator’s PSP and is unique over time._<br>_Mandatory._<br>Transaction Identification<br>Unique identification, as assigned by the first<br>instructing agent, to unambiguously identify the<br>transaction that is passed on, unchanged,<br>throughout the entire interbank chain.<br>Usage: The transaction identification can be used<br>for reconciliation, tracking or to link tasks<br>relating to the transaction on the interbank level.<br>Usage: The instructing agent has to make sure<br>that the transaction identification is unique for a<br>pre-agreed period.<br>TxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.5|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|2.6|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.7|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _‘Payment Type Information’ must be present in_<br>_either ‘Group Header’ or ‘Credit Transfer_<br>_Transaction Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation28|
|2.8|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>Priority2Code|
|2.9|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl|
||||**Type**|ClearingChannel2Code|
|2.10|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.|
||||**XML Tag**<br>**Te**|<br>SvcLvl<br>ServiceLevel8Choice|
||1..1||**yp**<br>**XML Tag**|xs:choice|

<!-- page 21 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.11|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the SEPA_<br>_electronic credit transfer Scheme._<br>**_le(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Res_**|**_trictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_<br>_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|2.12|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br><br>|
|2.13|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Length_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_1_<br>_.._ _35_<br>**_le(s)_** _Only used if bilaterally agreed between the_<br>_Debtor PSP and the Creditor PSP._<br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm<br>|
||||**Type**|LocalInstrument2Choice|
|2.14|1..1<br>1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**XML Tag**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|xs:choice<br>Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.15|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.16|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>**_le(s)_** _Depending on the agreement between the_<br>_Originator and the Originator PSP, ‘Category_<br>_Purpose’ may be forwarded to the Beneficiary_<br>_PSP._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp<br>CategoryPurpose1Choice|

<!-- page 22 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
||1..1||**XML Tag**|xs:choice|
|2.17|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_4_|
|2.18|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.19|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigit_**<br>**TotalDigits**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>**_e(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>**_s_**<br>_2_<br>18|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|2.20|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|2.21|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.<br>SttlmPrty|
||||**Type**|Priority3Code|
|2.22|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn|
||||**Type**|SettlementDateTimeIndication1|
|2.23|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Time Request|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Time Request<br>Provides information on the requested settlement<br>time(s) of the payment instruction.<br>SttlmTmReq<br>SettlementTimeRequest2|
|2.24|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Acceptance Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime|

<!-- page 23 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.25|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Pooling Adjustment Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Pooling Adjustment Date<br>Date used for the correction of the value date of a<br>cash pool movement that has been posted with a<br>different value date.<br>PoolgAdjstmntDt<br>|
||||**Type**|ISODate|
|2.26|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructed Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Instructed Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>InstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_|
|2.27|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Exchange Rate|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|**..**<br>Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_|
||||**TotalDigits**|11|
|2.28|1..1|FITo FICustomer Credit Transfer V08|**_SEPA Usage Rule(_**|**_s)_** _Only "SLEV" is allowed._|
|||+Credit Transfer Transaction Information|**ISO Name**|Charge Bearer|
|||++Charge Bearer|**ISO Definition**|Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>|
||||**XML Tag**<br>|ChrgBr<br>|
||||**Type**<br>**_SEPA Code Restric_**<br>|ChargeBearerType1Code<br>**_tions_**<br>|
||||**_SLEV_**|_FollowingServiceLevel_|
|||||_Charges are to be applied following the rules_<br>|
|||||_agreed in the service level and/or scheme._|
|2.29|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Charges Information|**ISO Name**<br>**ISO Definition**|Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the payment<br>transaction.|
||||**XML Tag**<br>|ChrgsInf<br>|
||||**Type**|Charges7|
|2.30|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 1|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Previous Instructing Agent 1<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt1|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.31|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Previous Instructing Agent 1Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt1Acct|
||||**Type**|CashAccount38|
|2.32|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 2|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 2<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt2<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 24 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.33|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Previous Instructing Agent 2Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt2Acct<br>CashAccount38|
|2.34|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 3<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt3<br>BranchAndFinancialInstitutionIdentification6|
|2.35|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 3Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt3Acct<br>CashAccount38|
|2.36|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructing Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.37|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.38|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 1|**ISO Name**<br>**ISO Definition**|Intermediary Agent 1<br>Agent between the debtor's agent and the<br>creditor's agent.|
||||**XML Tag**|Usage: If more than one intermediary agent is<br>present, then IntermediaryAgent1 identifies the<br>agent between the DebtorAgent and the<br>IntermediaryAgent2.<br>IntrmyAgt1|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|2.39|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 1Account<br>Unambiguous identification of the account of the<br>intermediary agent 1 at its servicing agent in the<br>payment chain.<br>IntrmyAgt1Acct|
||||**Type**|CashAccount38|
|2.40|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 2|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 2<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If more than two intermediary agents are<br>present, then IntermediaryAgent2 identifies the<br>agent between the IntermediaryAgent1 and the<br>IntermediaryAgent3.<br>IntrmyAgt2|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.41|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 2Account<br>Unambiguous identification of the account of the<br>intermediary agent 2 at its servicing agent in the<br>payment chain.<br>IntrmyAgt2Acct<br>CashAccount38|

<!-- page 25 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.42|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 3<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If IntermediaryAgent3 is present, then it<br>identifies the agent between the<br>IntermediaryAgent 2 and the CreditorAgent.<br>IntrmyAgt3<br>BranchAndFinancialInstitutionIdentification6|
|2.43|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 3Account<br>Unambiguous identification of the account of the<br>intermediary agent 3 at its servicing agent in the<br>payment chain.<br>IntrmyAgt3Acct<br>CashAccount38|
|2.44|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||<br>**Type**|PartyIdentification135|
|2.45|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P006 Name of the Originator Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_70_|
|2.46|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Postal Address|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_.._ <br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>|
||||**Type**|PostalAddress24|
|2.47|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>|_AT-P007 Identification code of the Originator_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>|
||||**XML Tag**|Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.48|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC’, 'LEI' and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|2.49|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a|
|||++++Private Identification|**XML Tag**<br>**Type**|person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 26 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.50|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.51|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.52|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Initiating Party<br>Party that initiates the payment.<br>Usage: This can be either the debtor or a party<br>that initiates the credit transfer on behalf of the<br>debtor.<br>InitgPty<br>PartyIdentification135|
|2.53|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||**Type**|PartyIdentification135|
|2.54|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P001 Name of the Originator._<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.55|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P005 Address of the Originator (only_<br>_mandatory when the Originator PSP or the_<br>_Beneficiary PSP is located in a non-EEA SEPA_<br>_country or territory)._<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden. The use of ‘Country’ is_<br>_mandatory when either the Debtor Agent or_<br>_Creditor Agent is located in a non-EEA SEPA_<br>_country or territory._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|

<!-- page 27 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.56|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.57|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.58|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.59|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.60|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.61|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Building Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.62|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.63|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.64|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Room|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 28 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.65|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.66|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.67|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Town Location Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.68|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.69|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Country Sub Division|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_.._ <br>Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.70|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>|
|||++++Country|**Pattern**|[A-Z]{2,2}|
|2.71|0..2|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_le(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70|
||||<br>**_SEPA Lenth_**|_1_<br>_70_|
|2.72|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification|**_g_**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>_AT-P004 The Originator Identification Code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.73|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Either ‘AnyBIC’, 'LEI' and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|

<!-- page 29 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.74|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|
|2.75|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.76|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.77|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Mandatory._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>|
||||**Type**|CashAccount38|
|2.78|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id|
||||**Type**|AccountIdentification4Choice|
||1..1||**XML Tag**|xs:choice|
|2.79|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Identification<br>++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier|
||||**Pattern**|[A-Z]{22}[0-9]{22}[a-zA-Z0-9]{130}|
|2.80|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|,,,<br>Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr|
||||**Type**|GenericAccountIdentification1|
|2.81|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Type<br>Specifies the nature, or use of the account.<br>Tp<br>CashAccountType2Choice|

<!-- page 30 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.82|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|
|2.83|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.84|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Proxy|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|_AT-P003 The Proxy/alias of the account of the_<br>_Originator._<br>**_(s)_** _AT-P003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned._<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.<br>Prxy<br>ProxAccountIdentification1|
|2.85|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Agent|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>_AT-D002 The BIC code of the Originator PSP._<br>**_(s)_** _Only 'BICFI' is allowed._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 31 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.86|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|2.87|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_(s)_** _Only 'BICFI' is allowed._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.88|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>CashAccount38|
|2.89|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>PartyIdentification135|
|2.90|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|_AT-E001 Name of the Beneficiary._<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_70_|
|2.91|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address|**_g_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>_AT-E004 The address of the Beneficiary._<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.92|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Address Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|

<!-- page 32 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.93|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.94|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.95|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.96|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.97|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Building Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.98|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_..70_|
|2.99|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Post Box|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.100|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Room|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_70_|
|2.101|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Post Code|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|

<!-- page 33 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.102|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.103|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Town Location Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.104|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.105|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.106|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode|
|||++++Country|**Pattern**|[A-Z]{22}|
|2.107|0..2|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|,<br>**_le(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70|
||||**_SEPA Length_**|_1_<br>_70_|
|2.108|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification|<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>_AT-E005 Beneficiary Identification Code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.109|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Either ‘AnyBIC’, 'LEI' or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|2.110|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|

<!-- page 34 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.111|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>|
||||**Pattern**|[A-Z]{2,2}|
|2.112|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.113|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>|
||||**Type**|CashAccount38|
|2.114|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id<br>|
||||**Type**|AccountIdentification4Choice|
||1..1||**XML Tag**|xs:choice|
|2.115|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Identification<br>++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier<br>[A-Z]{2,2}[0-9]{2,2}[a-zA-Z0-9]{1,30}|
|2.116|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr|
||||**Type**|GenericAccountIdentification1|
|2.117|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Type<br>Specifies the nature, or use of the account.<br>Tp<br>CashAccountType2Choice|

<!-- page 35 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.118|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|
|2.119|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Name<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>Nm<br>Max70Text<br>1<br>**..** 70|
||||**_SEPA Length_**|_1_<br>_70_|
|2.120|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Proxy|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>_AT-E003 The Proxy/alias of the account of the_<br>_Beneficiary._<br>**_(s)_** _AT-E003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned._<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>Proxy<br>Specifies an alternate assumed name for the<br>identification of the account.<br>Prxy<br>ProxyAccountIdentification1|
|2.121|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>PartyIdentification135|

<!-- page 36 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.122|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>**_e(s)_** _'Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.123|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.124|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.125|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||<br>**Type**|OrganisationIdentification29|
|2.126|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||**Type**|PersonIdentification13|
|2.127|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode|
||||**Pattern**|[A-Z]{2,2}|
|2.128|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>|
||||**Type**|Contact4|
|2.129|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instruction For Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction For Creditor Agent<br>Further information related to the processing of<br>the payment instruction, provided by the<br>initiating party, and intended for the creditor<br>agent.<br>InstrForCdtrAgt<br>InstructionForCreditorAgent1|

<!-- page 37 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.130|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instruction For Next Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instruction For Next Agent<br>Further information related to the processing of<br>the payment instruction that may need to be acted<br>upon by the next agent.<br>Usage: The next agent may not be the creditor<br>agent.<br>The instruction can relate to a level of service,<br>can be an instruction that has to be executed by<br>the agent, or can be information required by the<br>next agent.<br>InstrForNxtAgt|
||||**Type**|InstructionForNextAgent1|
|2.131|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T007 Purpose of the Credit Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers,<br>that is initiating party, (ultimate) debtor,<br>(ultimate) creditor to provide information<br>concerning the nature of the payment. Purpose is<br>a content element, which is not used for<br>processing by any of the agents involved in the<br>payment chain.<br>Purp|
||||**Type**|Purpose2Choice|
||1..1||**XML Tag**|xs:choice|
|2.132|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Purpose<br>+++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Underlying reason for the payment transaction, as<br>published in an external purpose code list.<br>Cd<br>ExternalPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.133|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Purpose<br>+++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.134|0..<br>10|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Regulatory Reporting|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Regulatory Reporting<br>Information needed due to regulatory and<br>statutory requirements.<br>RgltryRptg<br>|
||||**Type**|RegulatoryReporting3|
|2.135|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Tax|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax<br>Provides details on the tax.<br>Tax<br>TaxInformation8|
|2.136|0..<br>10|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Related Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Related Remittance Information<br>Provides information related to the handling of<br>the remittance information by any of the agents in<br>the transaction processing chain.<br>RltdRmtInf<br>RemittanceLocation7|

<!-- page 38 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.137|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 Remittance Information._<br>_Note: If agreed with the Originator as per DS-01_<br>_of Annex V (Extended Remittance Information),_<br>_in case the pain.001 contained an ERI and the_<br>_Beneficiary PSP does not support ERI, this_<br>_element can cater for AT-T010 'The unstructured_<br>_Remittance Information sent by the Originator to_<br>_the Beneficiary in the Credit Transfer_<br>_Instruction'._<br>**_(s)_** _Either ‘Structured’ or ‘Unstructured’ may be_<br>_present._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|2.138|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Unstructured|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only one occurrence of ‘Unstructured’ is_<br>_allowed._<br>_‘Unstructured’ may carry structured remittance_<br>_information, as agreed between the Originator_<br>_and the Beneficiary._<br>_If the commercial trade name of the payee is_<br>_different from its legal name (AT-E001 The name_<br>_of the Beneficiary), then the commercial trade_<br>_name must be provided here. The location of_<br>_where the transaction took place (if different_<br>_from AT-E004 The address of the Beneficiary) as_<br>_well as the transaction date and time can also be_<br>_provided here. Each piece of information must be_<br>_followed by a slash to clearly differentiate from_<br>_the other information included under this data_<br>_element (a special character other than a slash_<br>_can be used instead (e.g., “+”) in case the slash_<br>_is used for other purposes). [Example: The_<br>_Shopping Paradise/Boulevard des Marchands_<br>_123/2020-12-24T11:37/Purchase Nr_<br>_1234567890AZ - Merry Christmas.] For further_<br>_information, please refer to “EPC088-22 EPC_<br>_Guidance Document – Improve Transparency for_<br>_Retail Payment End-Users”._<br>Unstructured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in an<br>unstructured form.<br>Ustrd<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|

<!-- page 39 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.139|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Only one occurrence of ‘Structured’ is allowed._<br>_‘Structured’ can be used, provided the tags and_<br>_the data within the ‘Structured’ element (i.e._<br>_excluding <Strd> and </Strd>) do not exceed_<br>_140 characters in length._<br>Structured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in a<br>structured form.<br>Strd|
||||<br>**Type**|StructuredRemittanceInformation16|
|2.140|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Referred Document Information<br>Provides the identification and the content of the<br>referred document.<br>RfrdDocInf|
|||++++ReferredDocumentInformation|<br>**Type**|ReferredDocumentInformation7|
|2.141|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Referred Document Amount<br>Provides details on the amounts of the referred<br>document.<br>RfrdDocAmt|
|||++++ReferredDocumentAmount|**Type**|RemittanceAmount2|
|2.142|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _When present, the Creditor PSP is not obliged to_<br>_validate the reference information._<br>_When used both ‘Type’ and ‘Reference’ must be_<br>_present._<br>Creditor Reference Information<br>Reference information provided by the creditor to<br>allow the identification of the underlying<br>documents.<br>CdtrRefInf|
||||**Type**|CreditorReferenceInformation2|
|2.143|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>Type<br>Specifies the type of creditor reference.|
|||++++Creditor Reference Information<br>|**XML Tag**<br>|Tp<br>|
|||+++++Type|**Type**|CreditorReferenceType2|
|2.144|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Code Or Proprietary<br>Coded or proprietary format creditor reference<br>type.<br>CdOrPrtry<br>CreditorReferenceType1Choice|
|||++++++Code Or Proprietary|||
||1..1||**XML Tag**|xs:choice|
|2.145|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary<br>+++++++Code|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only "SCOR" is allowed._<br>Code<br>Type of creditor reference, in a coded form.<br>Cd<br>DocumentType3Code|
||||**_SEPA Code Rest_**|**_rictions_**|
||||**_SCOR_**|_StructuredCommunicationReference_|
|||||_Document is a structured communication_<br>_reference provided by the creditor to identify the_<br>_referred transaction._|

<!-- page 40 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.146|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary<br>+++++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Creditor reference type, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.147|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Issuer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if ‘Reference’ is populated with an_<br>_identifier issued or governed by a known_<br>_institution. E.g. “ISO” should be mentioned here_<br>_if ‘Reference’ is populated with a RF Creditor_<br>_Reference (ISO 11649 )._<br>Issuer<br>Entity that assigns the credit reference type.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.148|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>_If a Creditor Reference contains a check digit,_<br>_the receiving PSP is not required to validate this._<br>_If the receiving PSP validates the check digit and_<br>_if this validation fails, the PSP may continue its_<br>_processing and send the transaction to the next_<br>_party in the chain._<br>_RF Creditor Reference must be used (ISO 11649)_<br>_in case “ISO” is mentionded under ‘Issuer'._<br>Reference<br>Unique reference, as assigned by the creditor, to<br>unambiguously refer to the payment transaction.<br>Usage: If available, the initiating party should<br>provide this reference in the structured remittance<br>information, to enable reconciliation by the<br>creditor upon receipt of the amount of money.<br>If the business context requires the use of a<br>creditor reference or a payment remit<br>identification, and only one identifier can be<br>passed through the end-to-end chain, the<br>creditor's reference or payment remittance<br>identification should be quoted in the end-to-end<br>transaction identification.<br>Ref<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.149|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Invoicer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Invoicer<br>Identification of the organisation issuing the<br>invoice, when it is different from the creditor or<br>ultimate creditor.<br>Invcr|
||||**Type**|PartyIdentification135|
|2.150|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Invoicee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Invoicee<br>Identification of the party to whom an invoice is<br>issued, when it is different from the debtor or<br>ultimate debtor.<br>Invcee<br>PartyIdentification135|

<!-- page 41 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**||**Inter-PSP Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.151|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Tax Remittance|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax Remittance<br>Provides remittance information about a payment<br>made for tax-related purposes.<br>TaxRmt<br>TaxInformation7|
|2.152|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++GarnishmentRemittance|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Garnishment Remittance<br>Provides remittance information about a payment<br>for garnishment-related purposes.<br>GrnshmtRmt<br>Garnishment3|
|2.153|0..3|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Additional Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Remittance Information<br>Additional information, in free text form, to<br>complement the structured remittance<br>information.<br>AddtlRmtInf<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|
|2.154|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|3.0|0..n|FITo FICustomer Credit Transfer V08<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 42 -->

### **2.2 Inter-PSP Return SEPA Credit Transfer Dataset (DS-03)**

### **2.2.1 Use of the Payment Return (pacs.004.001.09)**

The message is used to transport the Credit Transfer Return instruction between PSPs, directly or through intermediaries.

The message can also be used to return instructions of SEPA Credit Transfers with Extended Remittance Information (ERI, please refer to section ‘Inter-PSP payment with use of the Extended Remittance Information option’ below) whereby only ATT010 ‘The unstructured Remittance Information sent by the Originator to the Beneficiary in the SEPA Credit Transfer Instruction’ will be forwarded.

The message caters for bulk and single return instructions.

**Note** : Attribute AT-R001 ‘The Type of R-message’ is implied by the ‘Message Name’, ‘pacs.004.001.09’, and the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional).

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 43 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|
|||Document|**XML Tag**<br>Document<br>**Type**<br>Document|
||1..1|Payment Return V09|**ISO Name**<br>Payment Return V09<br>**ISO Definition**<br>Scope<br>The PaymentReturn message is sent by an agent<br>to the previous agent in the payment chain to<br>undo a payment previously settled.<br>**XML Tag**<br>PmtRtr<br>**Type**<br>PaymentReturnV09|
|1.0|1..1|Payment Return V09<br>+Group Header|**ISO Name**<br>Group Header<br>**ISO Definition**<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>**XML Tag**<br>GrpHdr<br>**Type**<br>GroupHeader90|
|1.1|1..1|Payment Return V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>Message Identification<br>**ISO Definition**<br>Point to point reference, as assigned by the<br>instructing party and sent to the next party in the<br>chain, to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>**XML Tag**<br>MsgId<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br> <br><br>|
||||**_SEPA Length_**<br>_1_<br>_.._ _35_|
|1.2|1..1|Payment Return V09<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>Creation Date Time<br>**ISO Definition**<br>Date and time at which the message was created.<br>**XML Tag**<br>CreDtTm<br>**Type**<br>ISODateTime|
|1.3|0..2|Payment Return V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>Authorisation<br>**ISO Definition**<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>**XML Tag**<br>Authstn<br>**Type**<br>Authorisation1Choice|
|1.4|0..1|Payment Return V09<br>+Group Header<br>++Batch Booking|**ISO Name**<br>Batch Booking<br>**ISO Definition**<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>**XML Tag**<br>BtchBookg|
||||**Type**<br>BatchBookingIndicator|
|1.5|1..1|Payment Return V09<br>+Group Header<br>++Number Of Transactions|**ISO Name**<br>Number Of Transactions<br>**ISO Definition**<br>Number of individual transactions contained in<br>the message.<br>**XML Tag**<br>NbOfTxs<br>**Type**<br>Max15NumericText<br>**Pattern**<br>[0-9]{1,15}|

<!-- page 44 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.6|0..1|Payment Return V09<br>+Group Header<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>18|
|1.7|0..1|Payment Return V09<br>+Group Header<br>++Group Return|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Return<br>Indicates whether the return applies to the whole<br>group of transactions or to individual transactions<br>within the original group(s).<br>GrpRtr<br>TrueFalseIndicator|
|1.8|1..1|Payment Return V09<br>+Group Header<br>++Total Returned Interbank Settlement<br>Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**|**_s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>_The fractional part has a maximum of two digits._|
||||**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Total Returned Interbank Settlement Amount<br>Total amount of money moved between the<br>instructing agent and the instructed agent in the<br>return message.<br>TtlRtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999999999.99_|
|1.9|1..1|Payment Return V09<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R005 Settlement Date for the Return._<br>**_s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt|
||||<br>**Type**|ISODate|
|1.10|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Information<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>SttlmInf|
||||**Type**|SettlementInstruction7|
|1.11|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Method|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_s)_** _Only "CLRG", "INGA" and "INDA" are allowed._<br>Settlement Method<br>Method used to settle the (batch of) payment<br>instructions.<br>SttlmMtd|
||||<br>**Type**|SettlementMethod1Code|
||||**_SEPA Code Restri_**|**_ctions_**|
||||**_CLRG_**|_ClearingSystem_<br>_Settlement is done through a payment clearing_<br>_system._|
||||**_INDA_**|_InstructedAgent_<br>_Settlement is done by the agent instructed to_<br>_execute a payment instruction._|
||||**_INGA_**|_InstructingAgent_<br>_Settlement is done by the agent instructing and_<br>_forwarding the payment to the next party in the_<br>_payment chain._|

<!-- page 45 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**I**|**nter-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.12|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct<br>CashAccount38|
|1.13|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys|
||||<br>**Type**|ClearingSystemIdentification3Choice|
||1..1||**XML Tag**|xs:choice|
|1.14|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Infrastructure through which the payment<br>instruction is processed, as published in an<br>external clearing system identification code list.<br>Cd<br>ExternalCashClearingSystem1Code<br>1<br>**..** 3<br>_1_<br>_.._ _3_|
|1.15|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Clearing system identification in a proprietary<br>form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|1.16|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>Instructing Reimbursement Agent<br>Agent through which the instructing agent will<br>reimburse the instructed agent.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstgRmbrsmntAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.17|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructing reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstgRmbrsmntAgtAcct<br>CashAccount38|
|1.18|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If InstructedReimbursementAgent<br>contains a branch of the InstructedAgent, then the<br>party in InstructedAgent will claim<br>reimbursement from that branch/will be paid by<br>that branch.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstdRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.19|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructed reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstdRmbrsmntAgtAcct<br>CashAccount38|

<!-- page 46 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**I**|**nter-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.20|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If ThirdReimbursementAgent contains a<br>branch of the InstructedAgent, then the party in<br>InstructedAgent will claim reimbursement from<br>that branch/will be paid by that branch.<br>ThrdRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.21|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct<br>CashAccount38|
|1.22|0..1|Payment Return V09<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.23|0..1|Payment Return V09<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.0|0..1|Payment Return V09<br>+Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Sub-elements of ‘Original Group Information’_<br>_must be present in either 'Original Group_<br>_Information’ or in ‘Transaction Information’._<br>Original Group Information<br>Information concerning the original group of<br>transactions, to which the message refers.<br>OrgnlGrpInf<br>OriginalGroupHeader18|
|2.1|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.2|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Name Identification|<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|Payment Return V09<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 47 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.4|0..n|Payment Return V09<br>+Original Group Information<br>++Return Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Return Reason Information<br>Provides detailed information on the return<br>reason.<br>RtrRsnInf|
||||**Type**|PaymentReturnReason6|
|3.0|1..n|Payment Return V09<br>+Transaction Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transactions,<br>to which the return message refers.<br>TxInf<br>PaymentTransaction112|
|3.1|1..1|Payment Return V09<br>+Transaction Information<br>++Return Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-R003 Specific Reference of the PSP Initiating_<br>_the Return._<br>**_(s)_** _Mandatory._<br>Return Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the returned transaction.<br>Usage: The instructing party is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>RtrId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.2|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Sub-elements of ‘Original Group Information’_<br>_must be present in either 'Original Group_<br>_Information’ or in ‘Transaction Information’._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>|
||||**Type**|OriginalGroupInformation29|
|3.3|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|3.4|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.5|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 48 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.6|0..1|Payment Return V09<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lh_**|**_(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
||||**_engt_**|_.._|
|3.7|1..1|Payment Return V09<br>+Transaction Information<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.8|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Originator’s PSP and is unique over time._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.9|0..1|Payment Return V09<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.10|0..1|Payment Return V09<br>+Transaction Information<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 49 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.11|1..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>**_s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.12|0..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Original Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the OriginalInterbankSettlementDate is<br>the interbank settlement date of the original<br>instruction return message, and not of the return<br>message.<br>OrgnlIntrBkSttlmDt<br>|
||||**Type**|ISODate|
|3.13|1..1|Payment Return V09<br>+Transaction Information<br>++Returned Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>**_s)_** _The amount must be the same as in ‘Original_<br>_Interbank Settlement Amount’._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Returned Interbank Settlement Amount<br>Amount of money to be moved between the<br>instructing agent and the instructed agent in the<br>returned instruction.<br>RtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.14|0..1|Payment Return V09<br>+Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the InterbankSettlementDate is the<br>interbank settlement date of the return message,<br>and not of the original instruction.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 50 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**<br>**S**|**-PSP Return Credit Transfer**<br>**EPA Core Requirements**|
|---|---|---|---|---|
|3.15|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.|
||||**XML Tag**<br>**Type**|Usage: the SettlementPriority is the settlement<br>priority of the return message, and not of the<br>original instruction.<br>SttlmPrty<br>Priority3Code|
|3.16|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn<br>SettlementDateTimeIndication1|
|3.17|0..1|Payment Return V09<br>+Transaction Information<br>++Returned Instructed Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Returned Instructed Amount<br>Amount of money to be moved between the<br>debtor and the creditor, before deduction of<br>charges, in the returned transaction.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>RtrdInstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.18|0..1|Payment Return V09<br>+Transaction Information<br>++Exchange Rate|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_<br>11|
|3.19|0..1|Payment Return V09<br>+Transaction Information<br>++Compensation Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Compensation Amount<br>Amount of money asked or paid as compensation<br>for the processing of the instruction.<br>CompstnAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.20|0..1|Payment Return V09<br>+Transaction Information<br>++Charge Bearer|**_SEPA Usage Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Only "SLEV" is allowed._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>Usage: The ChargeBearer applies to the return<br>message, not to the original instruction.<br>ChrgBr<br>ChargeBearerType1Code|
||||**_SEPA Code Restrict_**|**_ions_**|
||||**_SLEV_**|_FollowingServiceLevel_<br>_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|

<!-- page 51 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.21|0..n|Payment Return V09<br>+Transaction Information<br>++Charges Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the processing of<br>the return transaction.<br>ChrgsInf<br>Charges7|
|3.22|0..1|Payment Return V09<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by the clearing<br>system, to unambiguously identify the return<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.23|0..1|Payment Return V09<br>+Transaction Information<br>++Instructing Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).|
||||**XML Tag**<br>**Type**|Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.24|0..1|Payment Return V09<br>+Transaction Information<br>++Instructed Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.25|0..1|Payment Return V09<br>+Transaction Information<br>++Return Chain|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Return Chain<br>Provides all parties (agents and non-agents)<br>involved in a return transaction.<br>RtrChain|
||||<br>**Type**|TransactionParties7|
|3.26|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Mandatory._<br>_Only one occurrence of ‘Return Reason_<br>_Information’ is allowed._<br>Return Reason Information<br>Provides detailed information on the return<br>reason.<br>RtrRsnInf|
||||<br>**Type**|PaymentReturnReason6|
|3.27|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R002 Identification of the type of party_<br>_initiating the "R"-message._<br>**_e(s)_** _Mandatory._<br>_Limited to 'AnyBIC' for an Agent or ‘Name’ for a_<br>_non-financial institution._<br>_'Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the return.<br>Orgtr<br>PartyIdentification135|

<!-- page 52 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.28|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R004 Reason Code for Non-Acceptance of the_<br>_credit transfer._<br>**_s)_** _Mandatory._<br>Reason<br>Specifies the reason for the return.<br>Rsn<br>ReturnReason5Choice|
||1..1||**XML Tag**|xs:choice|
|3.29|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_See Message Element Specifications below._<br>Code<br>Reason for the return, as published in an external<br>reason code list.<br>Cd<br>ExternalReturnReason1Code<br>1<br>**..** 4<br>_1_<br>_..4_|
|3.30|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Proprietary|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Proprietary<br>Reason for the return, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.31|0..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Additional Information|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Additional Information<br>Further details on the return reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|3.32|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_An exact copy of all attributes of the received_<br>_DS-02 which is being returned._<br>**_s)_** _Mandatory_<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>|
||||**Type**|OriginalTransactionReference28|
|3.33|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.34|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AT4Chi|
|3.35|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**ype**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|mountypeoce<br>_AT-T051 Settlement Date of the credit transfer._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 53 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.36|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>|
|3.37|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|3.38|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.39|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.40|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Extended Remittance Information) of_<br>_the SCT Rulebook (refer to section ‘Inter-PSP_<br>_payment with use of the Extended Remittance_<br>_Information option’ below), then‘Local_<br>_Instrument/Code’ must be populated with "PERI"_<br>_(Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.41|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.42|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|

<!-- page 54 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.43|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>|
||||**Type**|RemittanceInformation16|
|3.44|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|3.45|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator identification code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||**Type**|Party40Choice|
|3.46|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|3.47|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.48|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|

<!-- page 55 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**I**|**nter-PSP Return Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.49|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.50|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.51|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|3.52|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C001 IBAN of the Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>|
||||**Type**|CashAccount38|
|3.53|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.|
||||**XML Tag**<br>|UltmtCdtr<br>|
||||**Type**|Party40Choice|
|3.54|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.55|0..n|Payment Return V09<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 56 -->

|**#**|**SEPA**|**Message Element**|**I**|**nter-PSP Return Credit Transfer**|
|---|---|---|---|---|
||**Mult**|||**SEPA Core Requirements**|
|4.0|0..n|Payment Return V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 57 -->

### **2.2.2 Message Element Specifications**

Reasons for an inter-PSP **return** present in the Rulebook are mapped to the ISO codes as follows:

|**ISO**<br>**Code**|**ISO Name**|**SEPA Core Reason as specified in the**<br>**Rulebook**|
|---|---|---|
|AC01|IncorrectAccountNumber|Account identifier invalid (i.e. invalid<br>IBAN or account number does not exist)|
|AC04|ClosedAccountNumber|Account closed|
|AC06|BlockedAccount|Account blocked, reason not specified|
|AG01|TransactionForbidden|Credit transfer forbidden on this type of<br>account (e.g. savings account)|
|AG02|InvalidBankOperationCode|Operation/transaction<br>code<br>incorrect,<br>invalid file format<br>_Usage Rule_: To be used for incorrect<br>‘operation/transaction’ code or invalid file<br>format.|
|AM05|Duplication|Duplicate payment|
|BE04|MissingCreditorAddress|Account address invalid|
|CNOR|Creditor bank is not registered|Creditor PSP is not registered under this<br>BIC in the CSM|
|ERIN|ERIOptionNotSupported|The Extended Remittance Information<br>(ERI) option is not supported|
|MD07|EndCustomerDeceased|Beneficiary deceased|
|MS02|NotSpecifiedReasonCustomerGenerated|By order of the Beneficiary|
|MS03|NotSpecifiedReasonAgentGenerated|Reason not specified|
|RC01|BankIdentifierIncorrect|PSP identifier incorrect, eg, invalid BIC|
|RR01|MissingDebtorAccountOrIdentification|Regulatory Reason|
|RR02|MissingDebtorsNameOrAddress|Regulatory Reason|
|RR03|MissingCreditorsNameOrAddress|Regulatory Reason|
|RR04|RegulatoryReason|Regulatory Reason|

<!-- page 58 -->

### **2.3 Inter-PSP Reject SEPA Credit Transfer Dataset (DS-03)**

### **2.3.1 Use of the FI to FI Payment Status Report (pacs.002.001.10)**

When the code “RJCT” (Rejected) is used in the ‘Status Reason’, the message transports the Credit Transfer Reject instruction between PSPs, directly or through intermediaries.

The message can also be used to reject instructions of SEPA Credit Transfers with Extended Remittance Information (ERI, please refer to section ‘Inter-PSP payment with use of the Extended Remittance Information option’ below) whereby only ATT010 ‘The unstructured Remittance Information sent by the Originator to the Beneficiary in the SEPA Credit Transfer Instruction’ will be forwarded.

The message caters for bulk and single reject instructions.

**Note** : Attribute AT-R001 ‘The type of R-message’ is implied by the ‘Message Name’, ‘pacs.002.001.10’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional)and ‘Status’ set to “RJCT”.

**Note** : Attribute AT-R005 ‘The Settlement Date for the Return’ is not applicable to rejects.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 59 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**I**|**nter-PSP Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FIPayment Status Report V10|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FIPayment Status Report V10<br>Scope<br>The FIToFIPaymentStatusReport message is sent<br>by an instructed agent to the previous party in the<br>payment chain. It is used to inform this party<br>about the positive or negative status of an<br>instruction (either single or file). It is also used to<br>report on a pending instruction.<br>FIToFIPmtStsRpt<br>FIToFIPaymentStatusReportV10|
|1.0|1..1|FITo FIPayment Status Report V10<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the status report<br>message.<br>GrpHdr<br>GroupHeader91|
|1.1|1..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>|
||||**Type**|ISODateTime|
|1.3|0..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.4|0..1|FITo FIPayment Status Report V10<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Original Group Information And Status<br>Original group information concerning the group<br>of transactions, to which the status report<br>message refers to.<br>OrgnlGrpInfAndSts<br>OriginalGroupHeader17|

<!-- page 60 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|
|2.1|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Message Identification|**ISO Name**<br>Original Message Identification<br>**ISO Definition**<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>**XML Tag**<br>OrgnlMsgId<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
|2.2|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Message Name Identification|**_SEPA Usage Rule(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>**ISO Name**<br>Original Message Name Identification<br>**ISO Definition**<br>Specifies the original message name identifier to<br>which the message refers.<br>**XML Tag**<br>OrgnlMsgNmId<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br> <br><br>|
||||**_SEPA Length_**<br>_1_<br>_.._ _35_|
|2.3|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Creation Date Time|**ISO Name**<br>Original Creation Date Time<br>**ISO Definition**<br>Date and time at which the original message was<br>created.<br>**XML Tag**<br>OrgnlCreDtTm<br>**Type**<br>ISODateTime|
|2.4|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Number Of Transactions|**ISO Name**<br>Original Number Of Transactions<br>**ISO Definition**<br>Number of individual transactions contained in<br>the original message.<br>**XML Tag**<br>OrgnlNbOfTxs<br>**Type**<br>Max15NumericText<br><br>|
||||**Pattern**<br>[0-9]{1,15}|
|2.5|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Original Control Sum|**ISO Name**<br>Original Control Sum<br>**ISO Definition**<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>**XML Tag**<br>OrgnlCtrlSum<br>**Type**<br>DecimalNumber<br>**_SEPA FractDigits_**<br>_17_|
||||<br>**TotalDigits**<br>18|
|2.6|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Group Status|**_SEPA Rulebook_**<br>_AT-R001 Type of R Message._<br>**_SEPA Usage Rule(s)_** _Only "RJCT" and "PART" are allowed._<br>**ISO Name**<br>Group Status<br> <br>|
||||**ISO Definition**<br>Specifies the status of a group of transactions.<br>**XML Tag**<br>GrpSts<br>**Type**<br>ExternalPaymentGroupStatus1Code<br>**ISO Length**<br>1<br>**..** 4<br> <br><br>|
||||**_SEPA Length_**<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restrictions_**|
||||**_PART_**<br>_PartiallyAccepted_|
||||_A number of transactions have been accepted,_<br>_whereas another number of transactions have not_<br>_yet achieved 'accepted' status._|
||||**_RJCT_**<br>_Rejected_<br>_Payment initiation or individual transaction_<br>_included in the payment initiation has been_<br>_rejected_|
|2.7|0..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information|_._<br>**_SEPA Usage Rule(s)_** _Only one occurrence is allowed._<br>_‘Status Reason Information’ must be present_<br>_either in ‘Original Group Information And_<br>_Status’ or in ‘Transaction Information and_<br>_Status’._<br>**ISO Name**<br>Status Reason Information<br>**ISO Definition**<br>Provides detailed information on the status<br>reason.<br>**XML Tag**<br>StsRsnInf<br>**Type**<br>StatusReasonInformation12|

<!-- page 61 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.8|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R002 Identification of the type of party that_<br>_initiated the reject._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_originating the status or ‘Name’ to indicate the_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Orgtr<br>PartyIdentification135|
|2.9|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R004 Reason Code for Non-Acceptance._<br>**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.<br>Rsn|
||||**Type**|StatusReason6Choice|
||1..1||**XML Tag**|xs:choice|
|2.10|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_See Message Element Specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code|
||||**ISO Length**<br>**_SEPA Length_**|1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.11|1..1|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.12|0..n|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Status Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|2.13|0..n|FITo FIPayment Status Report V10<br>+Original Group Information And Status<br>++Number Of Transactions Per Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Number Of Transactions Per Status<br>Detailed information on the number of<br>transactions for each identical transaction status.<br>NbOfTxsPerSts<br>NumberOfTransactionsPerStatus5|
|3.0|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Transaction Information And Status<br>Information concerning the original transactions,<br>to which the status report message refers.<br>TxInfAndSts<br>PaymentTransaction110|

<!-- page 62 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**I**|**nter-PSP Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.1|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R003 Specific reference of the PSP that_<br>_initiated the reject._<br>**_e(s)_** _Mandatory._<br>Status Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the reported status.<br>Usage: The instructing party is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>StsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.2|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|3.3|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Instruction Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.4|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_e(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.5|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_e(s)_** _Mandatory._<br>_Must contain a reference that is unique over time._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.6|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original UETR|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_.._ <br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|

<!-- page 63 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.7|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Transaction Status|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R001 Type of R-message._<br>**_(s)_** _Only "RJCT" is allowed._<br>Transaction Status<br>Specifies the status of a transaction, in a coded<br>form.<br>TxSts<br>ExternalPaymentTransactionStatus1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_RJCT_**|_Rejected_<br>_Payment instruction has been rejected._|
|3.8|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _Only one occurrence of ‘Status Reason_<br>_Information’ is allowed._<br>_‘Status Reason Information’ must be present_<br>_either in ‘Original Group Information and_<br>_Status’ or in ‘Transaction Information and_<br>_Status’._<br>Status Reason Information<br>Provides detailed information on the status<br>reason.|
||||**XML Tag**<br>|StsRsnInf<br>|
||||**Type**|StatusReasonInformation12|
|3.9|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R002 Identification of the type of party that_<br>_initiated the reject._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' to identify the PSP or CSM_<br>_originating the status or ‘Name’ to indicate the_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the status.<br>Orgtr|
||||**Type**|PartyIdentification135|
|3.10|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R004 Reason Code for Non-Acceptance of the_<br>_credit transfer._<br>**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.<br>Rsn|
||||**Type**|StatusReason6Choice|
||1..1||**XML Tag**|xs:choice|
|3.11|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Code|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|_See Message Element Specifications below._<br>Code<br>Reason for the status, as published in an external<br>reason code list.<br>Cd<br>ExternalStatusReason1Code<br>1<br>**..** 4<br>_1_<br>_4_|
|3.12|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Reason<br>++++Proprietary|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 64 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**I**|**nter-PSP Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.13|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Status Reason Information<br>+++Additional Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Additional Information<br>Further details on the status reason.<br>Usage: Additional information can be used for<br>several purposes such as the reporting of repaired<br>information.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|3.14|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Charges Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Charges Information<br>Provides information on the charges related to the<br>processing of the rejection of the instruction.<br>Usage: This is passed on for information<br>purposes only. Settlement of the charges will be<br>done separately.<br>ChrgsInf<br>|
||||**Type**|Charges7|
|3.15|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Acceptance Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime|
|3.16|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Effective Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Effective Interbank Settlement Date<br>Date and time at which a transaction is completed<br>and cleared, that is, payment is effected.<br>FctvIntrBkSttlmDt<br>DateAndDateTime2Choice|
|3.17|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Account Servicer Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Account Servicer Reference<br>Unique reference, as assigned by the account<br>servicing institution, to unambiguously identify<br>the instruction.<br>AcctSvcrRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.18|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.19|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Instructing Agent|**_g_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>**_e(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 65 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.20|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.21|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_An exact copy of all attributes of the received_<br>_DS-02 which is being rejected._<br>**_(s)_** _Mandatory_<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.|
||||**XML Tag**<br>**Type**|OrgnlTxRef<br>OriginalTransactionReference28|
|3.22|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.23|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.24|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the credit transfer._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.25|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt|
|3.26|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|

<!-- page 66 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|
|3.27|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>Creditor Scheme Identification<br>**ISO Definition**<br>Credit party that signs the mandate.<br>**XML Tag**<br>CdtrSchmeId<br>**Type**<br>PartyIdentification135|
|3.28|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>Settlement Information<br>**ISO Definition**<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>**XML Tag**<br>SttlmInf<br>**Type**<br>SettlementInstruction7|
|3.29|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>**ISO Name**<br>Payment Type Information<br>**ISO Definition**<br>Set of elements used to further specify the type of<br>transaction.<br>**XML Tag**<br>PmtTpInf<br>**Type**<br>PaymentTypeInformation27|
|3.30|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>Payment Method<br>**ISO Definition**<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>**XML Tag**<br>PmtMtd<br>**Type**<br>PaymentMethod4Code|
|3.31|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>Mandate Related Information<br>**ISO Definition**<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>**XML Tag**<br>MndtRltdInf<br>**Type**<br>MandateRelatedInformation14|
|3.32|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>**ISO Name**<br>Remittance Information<br>**ISO Definition**<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>**XML Tag**<br>RmtInf<br>**Type**<br>RemittanceInformation16|
|3.33|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_SEPA Usage Rule(s)_** _Only 'Party' is allowed._<br>**ISO Name**<br>Ultimate Debtor<br>**ISO Definition**<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>**XML Tag**<br>UltmtDbtr<br>**Type**<br>Party40Choice|

<!-- page 67 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**I**|**nter-PSP Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.34|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.35|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|3.36|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.37|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.38|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.39|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.40|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Tpe**|Part40Choice|
|3.41|1..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Creditor Account|**y**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 68 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**I**|**nter-PSP Reject Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.42|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_le(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|3.43|0..1|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer_<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.44|0..n|FITo FIPayment Status Report V10<br>+Transaction Information And Status<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|FITo FIPayment Status Report V10<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 69 -->

### **2.3.2 Message Element Specifications**

The reasons for an inter-PSP reject present in the Rulebook are mapped to ISO codes as follows:

|**ISO**<br>**Code**|**ISO Name**|**SEPA Core Reason as specified in the**<br>**Rulebook**|
|---|---|---|
|AC01|IncorrectAccountNumber|Account identifier incorrect (i.e. invalid<br>IBAN)|
|AG02|InvalidBankOperationCode|Operation/transaction<br>code<br>incorrect,<br>invalid file format<br>_Usage Rule_: To be used for incorrect<br>‘operation/transaction’ code.|
|AM05|Duplication|Duplicate payment|
|ED05|SettlementFailed|Settlement of the SEPA Credit Transfer<br>has failed|
|ERIN|ERIOptionNotSupported|The Extended Remittance Information<br>(ERI) option is not supported|
|FF01|InvalidFileFormat|Operation/transaction<br>code<br>incorrect,<br>invalid file format|
|MS03|NotSpecifiedReasonAgentGenerated|Reason not specified|
|RC01|BankIdentifierIncorrect|PSP identifier incorrect (i.e. invalid BIC)|
|RR01|MissingDebtorAccountOrIdentification|Regulatory Reason|
|RR02|MissingDebtorsNameOrAddress|Regulatory Reason|
|RR03|MissingCreditorsNameOrAddress|Regulatory Reason|
|RR04|RegulatoryReason|Regulatory Reason|
|TM01|CutOffTime|File received after Cut-off Time|
|DNOR|DebtorBankIsNotRegistered|Debtor PSP is not registered under this<br>BIC in the CSM|
|CNOR|CreditorBankIsNotRegistered|Creditor PSP is not registered under this<br>BIC in the CSM|

<!-- page 70 -->

### **2.4 Inter-PSP Recall of SEPA Credit Transfer Dataset (DS-05)**

### **2.4.1 Use of FI-to-FI Payment Cancellation Request (camt.056.001.08)**

The message is used to submit the request to cancel a pacs.008 or to cancel specified transactions from the Originator PSP to the next PSP in the chain or to the CSM, or from the CSM to the next PSP in the chain, where the following apply:

- Index 4.3 ‘Cancellation Identification’ can only be populated with AT-R053 ‘The specific reference of the Originator PSP initiating the Recall’.

- Index 4.19 ‘Originator’ can only be populated with AT-R002 ‘Identification of the type of party initiating the “R”-message’.

- Index 4.20 ‘Reason’ is to be populated with AT-R051 ‘The Recall reason code’.

- Index 4.21 ‘Code’ can only be populated with ISO codes “DUPL” (Duplicate payment), “TECH” (Technical problem) and “FRAD” (Fraudulent origin).

- Index 4.23 ‘Additional Information’ is allowed only when “FRAD” is used as Recall reason code and in such case is to be populated with AT-R052 ‘Additional Information to AT-R051 The Recall reason code’.

The message can also be used to recall a SEPA Credit Transfer with Extended Remittance Informantion (ERI, please refer to section ‘Inter-PSP payment with use of the Extended Remittance Information option’ below) whereby only AT-T010 ‘The unstructured Remittance Information sent by the Originator to the Beneficiary in the Credit Transfer Instruction’ will be forwarded.

The message caters for single or group cancellation requests. Group cancellation requests allow recall of single or multiple transactions from single or multiple original messages.

**Note** : Attribute AT-R001 ‘Type of R-message’ is implied by the ‘Message Name’, ‘camt.056.001.08’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional) and ‘Reason’ set to “DUPL”, “TECH” or “FRAD” (under ‘Code’).

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes. **Note** : Only one Recall can be sent for a given SCT Transaction during the periods mentioned in the SCT Rulebook [1]. The Originator PSP is not allowed to send another Recall for the same initial SCT Transaction.

<!-- page 71 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|
|||Document|**XML Tag**<br>Document<br>**Type**<br>Document|
||1..1|FITo FIPayment Cancellation Request V08|**ISO Name**<br>FITo FIPayment Cancellation Request V08<br>**ISO Definition**<br>Scope<br>The FIToFIPaymentCancellationRequest<br>message is sent by a case creator/case assigner to<br>a case assignee.<br>This message is used to request the cancellation<br>of an original payment instruction. The<br>FIToFIPaymentCancellationRequest message is<br>exchanged between the instructing agent and the<br>instructed agent to request the cancellation of a<br>interbank payment message previously sent (such<br>as FIToFICustomerCreditTransfer,<br>FIToFICustomerDirectDebit or<br>FinancialInstitutionCreditTransfer).<br>The FIToFIPaymentCancellationRequest<br>message supports both the request for<br>cancellation (the instructed agent - or assignee -<br>has not yet processed and forwarded the payment<br>instruction) as well as the request for refund<br>(payment has been fully processed already by the<br>instructed agent - or assignee).<br>**XML Tag**<br>FIToFIPmtCxlReq<br>**Type**<br>FIToFIPaymentCancellationRequestV08|
|1.0|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment|**ISO Name**<br>Assignment<br>**ISO Definition**<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.<br>**XML Tag**<br>Assgnmt|
||||**Type**<br>CaseAssignment5|
|1.1|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Identification|**ISO Name**<br>Identification<br>**ISO Definition**<br>Uniquely identifies the case assignment.<br>**XML Tag**<br>Id<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>_Instructing Party._<br>**_SEPA Usage Rule(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Assigner<br>**ISO Definition**<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>**XML Tag**<br>Assgnr<br>**Type**<br>Party40Choice|
|1.3|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>_Instructed Party._<br>**_SEPA Usage Rule(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Assignee<br>**ISO Definition**<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>**XML Tag**<br>Assgne<br>**Type**<br>Party40Choice|

<!-- page 72 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.4|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm<br>ISODateTime|
|2.0|0..1|FITo FIPayment Cancellation Request V08<br>+Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Case<br>Identifies the investigation case.<br>Case|
||||**Type**|Case5|
|3.0|0..1|FITo FIPayment Cancellation Request V08<br>+Control Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Control Data<br>Provides details on the number of transactions<br>and the control sum of the message.<br>CtrlData|
||||**Type**|ControlData1|
|3.1|1..1|FITo FIPayment Cancellation Request V08<br>+Control Data<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText|
||||**Pattern**|[0-9]{1,15}|
|3.2|0..1|FITo FIPayment Cancellation Request V08<br>+Control Data<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>|
||||**TotalDigits**|18|
|4.0|1..n|FITo FIPayment Cancellation Request V08<br>+Underlying|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Underlying<br>Identifies the payment instruction to be cancelled.<br>Undrlyg|
||||**Type**|UnderlyingTransaction23|
|4.1|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Original Group Information And<br>Cancellation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Original Group Information And Cancellation<br>Provides information on the original message, to<br>which the cancellation refers.<br>OrgnlGrpInfAndCxl|
||||<br>**Type**|OriginalGroupHeader15|
|4.2|1..n|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**|**_s)_** _Mandatory._<br>Transaction Information<br>Provides information on the original transactions<br>to which the cancellation request message refers.|
||||**XML Tag**|<br>TxInf|
||||<br>**Type**|PaymentTransaction106|
|4.3|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R053 The Specific reference of the Originator_<br>_PSP initiating the Recall._<br>**_s)_** _Mandatory._<br>_This element must be transported up to the_<br>_Creditor Agent._<br>Cancellation Identification<br>Unique and unambiguous identifier of a<br>cancellation request, as assigned by the assigner.<br>Usage: The cancellation request identification can<br>be used for reconciliation or to link tasks relating<br>to the cancellation request.<br>CxlId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 73 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.4|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Case<br>Set of elements to uniquely and unambiguously<br>identify an exception or an investigation<br>workflow.<br>Case<br>Case5|
|4.5|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|4.6|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.7|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|4.8|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++OriginalCreation DateTime|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|4.9|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|4.10|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_e(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 74 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.11|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|4.12|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original UETR|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_.._ <br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|4.13|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|4.14|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Interbank Settlement Amount|**_g_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|_.._ <br>_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>**_(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|4.15|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the Credit Transfer._<br>**_(s)_** _Mandatory._<br>Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|4.16|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 75 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.17|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|4.18|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Cancellation Reason Information<br>Provides detailed information on the cancellation<br>reason.<br>CxlRsnInf|
||||**Type**|PaymentCancellationReason5|
|4.19|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_AT-R002 Identification of the type of party_<br>_initiating the "R"-message._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' for an Agent or ‘Name’ for a_<br>_non-financial institution._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the cancellation request.|
||||**XML Tag**<br>|Orgtr<br>|
||||**Type**|PartyIdentification135|
|4.20|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-R051 Recall reason code._<br>**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the cancellation.<br>Rsn<br>|
||||**Type**|CancellationReason33Choice|
||1..1||**XML Tag**|xs:choice|
|4.21|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Reason<br>|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Only "DUPL", "TECH" or "FRAD" are allowed._<br>Code<br>Reason for the cancellation request, in a coded<br>form.<br>Cd<br>|
|||+++++Code|**Type**<br>**ISO Length**|ExternalCancellationReason1Code<br>1<br>4|
||||<br>**_SEPA Length_**|**..** <br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_DUPL_**|_DuplicatePayment_|
|||||_Payment is a duplicate of another payment._|
||||**_FRAD_**|_FraudulentOrigin_<br>_Cancellation requested following a transaction_<br>_that was originated fraudulently. The use of the_<br>_FraudulentOrigin code should be governed by_<br>_jurisdictions._|
||||**_TECH_**|_TechnicalProblem_<br>_Cancellation requested following technical_<br>|
|||||_problems resulting in an erroneous transaction._|
|4.22|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Reason<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Proprietary<br>Reason for the cancellation request, in a<br>proprietary form.<br>Prtry<br>Max35Text|
|||+++++Proprietary|**ISO Length**<br>**_SEPA Length_**|1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 76 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.23|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Additional Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R052 Additional information to AT-R051 The_<br>_Recall reason code_<br>**_s)_** _Only allowed when "FRAD" is used as a Recall_<br>_reason code._<br>_Only one occurrence is allowed._<br>Additional Information<br>Further details on the cancellation request reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|4.24|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of the initially sent_<br>_DS-02 which is to be cancelled._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|4.25|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_|
|4.26|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Amount|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**..**<br>Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|4.27|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|4.28|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|4.29|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Requested Execution Date|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|

<!-- page 77 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.30|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|4.31|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|4.32|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category Purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||**Type**|PaymentTypeInformation27|
|4.33|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>|
|||++++PaymentMethod|**Type**|PaymentMethod4Code|
|4.34|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|4.35|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|

<!-- page 78 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.36|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||**Te**|Part40Choice|
|4.37|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>_AT-P001 Name of the Originator - Mandatory._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator’s Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|4.38|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|4.39|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|4.40|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|4.41|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.42|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Te**|CashAccount38|
|4.43|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 Name of the Beneficiary - Mandatory._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|

<!-- page 79 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.44|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||**Type**|CashAccount38|
|4.45|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>|
||||**Type**|Party40Choice|
|4.46|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|4.47|0..n|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData|
||||**Type**|SupplementaryData1|
|5.0|0..n|FITo FIPayment Cancellation Request V08<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 80 -->

- **2.5 Inter-PSP Negative Response to a Recall of SEPA Credit Transfer Dataset (DS-06)**

### **2.5.1 Use of Resolution of Investigation (camt.029.001.09)**

In the context of a Recall of an SCT, this message is used to transmit a negative response to:

- a Recall of Credit Transfer message (FI-to-FI Payment Cancellation Request V01, camt.056.001.08);

- a Request for Status Update on a Recall of Credit Transfer message (FI-to-FI Payment Status Request, pacs.028.001.03, refer to section ‘Request for Status Update on a Recall of Credit Transfer’ below);

where the following apply:

- Index 3.0 ‘Status’: only sub-element ‘Confirmation’ can be used, populated with “RJCR” (Rejected Cancellation Request) only.

- Index 4.21 ‘Additional Information’ under ‘Cancellation Status Reason Information’:

   - A mandatory occurrence starting with “ATR053/” followed by the information as per attribute description ‘The specific reference of the Originator PSP initiating the Recall’.

   - In addition:

      - if index 4.19 ‘Code’ under ‘Reason’ is set to “LEGL”, two further occurrences are allowed to precise the reason and these must start with “ATR057/”, and/or

      - if ‘Code’ under ‘Reason’ was “FRAD” (Fraudulent originated SCT) in the camt.056.001.08 (DS-05), then up to ten further optional occurrences are allowed, all starting with “FRAD/” followed by all information available to file a legal claim to recover the funds in case of reason code ‘Fraudulent originated SCT’.

   - As a consequence, the ‘SEPA Mult.’ is set to [1..13].

The message caters for a single or a group negative response.

**Note** : Attribute AT-R001 ‘The type of R-message’ is implied by the ‘Message Name’, ‘camt.029.001.09’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional), and ‘Status’ set to “RJCR”.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 81 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Negative Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|
|||Document|**XML Tag**<br>Document<br>**Type**<br>Document|
||1..1|Resolution Of Investigation V09|**ISO Name**<br>Resolution Of Investigation V09<br>**ISO Definition**<br>Scope<br>The ResolutionOfInvestigation message is sent by<br>a case assignee to a case creator/case assigner.<br>This message is used to inform of the resolution<br>of a case, and optionally provides details about.<br>- the corrective action undertaken by the case<br>assignee;<br>- information on the return where applicable.<br>**XML Tag**<br>RsltnOfInvstgtn<br>**Type**<br>ResolutionOfInvestigationV09|
|1.0|1..1|Resolution Of Investigation V09<br>+Assignment|**ISO Name**<br>Assignment<br>**ISO Definition**<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The Assigner must be the sender of this<br>confirmation and the Assignee must be the<br>receiver.<br>**XML Tag**<br>Assgnmt|
||||**Type**<br>CaseAssignment5|
|1.1|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Identification|**ISO Name**<br>Identification<br>**ISO Definition**<br>Uniquely identifies the case assignment.<br>**XML Tag**<br>Id<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35|
||||<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
|1.2|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>_Instructing Party._<br>**_SEPA Usage Rule(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Assigner<br>**ISO Definition**<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>**XML T**<br>A|
||||**ag**<br>ssgnr<br>**Type**<br>Party40Choice|
|1.3|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>_Instructed Party._<br>**_SEPA Usage Rule(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Assignee<br>**ISO Definition**<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>**XML Tag**<br>Assgne|
||||<br><br>**Type**<br>Party40Choice|
|1.4|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>Creation Date Time<br>**ISO Definition**<br>Date and time at which the assignment was<br>created.<br>**XML Tag**<br>CreDtTm<br>**Type**<br>ISODateTime|
|2.0|0..1|Resolution Of Investigation V09<br>+Resolved Case|**ISO Name**<br>Resolved Case<br>**ISO Definition**<br>Identifies a resolved case.<br>**XML Tag**<br>RslvdCase|
||||**Type**<br>Case5|
|3.0|1..1|Resolution Of Investigation V09<br>+Status|**_SEPA Usage Rule(s)_** _Only ‘Confirmation’ is allowed._<br>**ISO Name**<br>Status<br>**ISO Definition**<br>Indicates the status of the investigation.<br>**XML Tag**<br>Sts<br>**Type**<br>InvestigationStatus5Choice|
||1..1||**XML Tag**<br>xs:choice|

<!-- page 82 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Neg**|**ative Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.1|1..1|Resolution Of Investigation V09<br>+Status<br>++Confirmation|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>**_SEPA Code Restr_**<br>|**_(s)_** _Only "RJCR" is allowed._<br>Confirmation<br>Specifies the status of the investigation, in a<br>coded form.<br>Conf<br>ExternalInvestigationExecutionConfirmation1Co<br>de<br>1<br>**..** 4<br>_1_<br>_.._ _4_<br>**_ictions_**<br>|
||||**_RJCR_**|_RejectedCancellationRequest_<br>_Used when a requested cancellation has been_<br>_rejected._|
|3.2|1..n|Resolution Of Investigation V09<br>+Status<br>++Rejected Modification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Rejected Modification<br>Reason for the rejection of a modification<br>request, in a coded form.<br>RjctdMod<br>MdifitiSttR1Chi|
|3.3|1..1|Resolution Of Investigation V09<br>+Status<br>++Duplicate Of|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|ocaonauseasonoce<br>Duplicate Of<br>Indicates a duplicated case.<br>Usage: When present, the case identified in the<br>message must be closed. The case identified as<br>duplicated (in this component) will be pursued.<br>DplctOf|
|3.4|1..1|Resolution Of Investigation V09<br>+Status<br>++Assignment Cancellation Confirmation|<br>**Type**<br>**ISO Name**<br>**ISO Definition**|Case5<br>Assignment Cancellation Confirmation<br>Indicates whether the cancellation of the<br>assignment is confirmed or rejected.<br>Usage: If yes, the cancellation of the assignment<br>is confirmed.<br>If no, the cancellation of the assignment is<br>rejected and the investigation process will|
|4.0|1..n|Resolution Of Investigation V09<br>+Cancellation Details|**XML Tag**<br>**Type**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>continue.<br>AssgnmtCxlConf<br>YesNoIndicator<br>**_(s)_** _Mandatory._<br>Cancellation Details<br>Specifies the details of the underlying<br>transactions being cancelled.<br>CxlDtls<br>UnderlyingTransaction22|
|4.1|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Original Group Information And Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information And Status<br>Provides information on the original cancellation<br>message, to which the resolution refers.<br>OrgnlGrpInfAndSts<br>OriginalGroupHeader14|
|4.2|0..n|Resolution Of Investigation V09<br>+Cancellation Details<br>++Original Payment Information And Status|**ISO Name**<br>**ISO Definition**|Original Payment Information And Status<br>Provides information on the original (group of)<br>transactions, to which the cancellation status<br>refers.|
|4.3|1..n|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status|**XML Tag**<br>**Type**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|OrgnlPmtInfAndSts<br>OriginalPaymentInstruction30<br>**_(s)_** _Mandatory._<br>Transaction Information And Status<br>Provides details on the original transactions to<br>which the cancellation request message refers.<br>TxInfAndSts<br>PaymentTransaction102|

<!-- page 83 -->

|**#**|**SEPA**|**Message Element**|**Inter-PSP Ne**|**gative Response to Recall of Credit Transfer**<br>|
|---|---|---|---|---|
||**Mult**|||**SEPA Core Requirements**|
|4.4|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Mandatory._<br>Cancellation Status Identification<br>Unique and unambiguous identifier of a<br>cancellation request status, as assigned by the<br>assigner.<br>Usage: The cancellation status identification can<br>be used for reconciliation or to link tasks relating<br>to the cancellation request.<br>CxlStsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.5|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies the resolved case.<br>RslvdCase<br>Case5|
|4.6|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|4.7|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.8|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.9|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++OriginalCreation DateTime|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|4.10|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 84 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Neg**|**ative Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.11|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.12|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.13|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.14|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>|
|||||f0-9]{3}-[a-f0-9]{12}|
|4.15|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Transaction Cancellation Status|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>_Only "RJCR" is allowed._<br>Transaction Cancellation Status<br>Specifies the status of the transaction cancellation<br>request.<br>TxCxlSts<br>CancellationIndividualStatus1Code|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_RJCR_**|_RejectedCancellationReuest_|
|||||_q_<br>_Cancellation request is rejected_|
|4.16|1..n|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Cancellation Status Reason Information<br>Provides detailed information on the cancellation<br>status reason.<br>CxlStsRsnInf<br>CancellationStatusReason4|

<!-- page 85 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Neg**|**ative Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.17|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 The Name of the Beneficiary or AT-_<br>_C002 The BIC code of the Beneficiary PSP_<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' for an Agent or ‘Name’ for a_<br>_non-financial institution._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the cancellation status.<br>Orgtr<br>PartyIdentification135|
|4.18|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_AT-R057 Reason Code for non-acceptance of the_<br>_Recall._<br>**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.|
||||**XML Tag**<br>|Rsn<br>|
||||**Type**|CancellationStatusReason3Choice|
||1..1||**XML Tag**|xs:choice|
|4.19|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Reason<br>+++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only “AC04”, “AM04”, ARDT”, “CUST”,_<br>_"LEGL", “NOAS” or “NOOR” are allowed_<br>Code<br>Reason for the cancellation status, in a coded<br>form.<br>Cd|
||||**Type**<br>|ExternalPaymentCancellationRejection1Code<br><br>|
||||**ISO Length**<br>**_SEPA Length_**|1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**<br>|**_ictions_**<br>|
||||**_AC04_**|_ClosedAccountNumber_|
|||||_Account number specified has been closed on the_<br>_receiver’s books._|
||||**_AM04_**|_InsufficientFunds_<br>_Amount of funds available to cover specified_<br>_message amount is insufficient._|
||||**_ARDT_**|_AlreadyReturned_<br>_Cancellation not accepted as the transaction has_|
|||||_already been returned._|
||||**_CUST_**|_CustomerDecision_<br>_Reported when the cancellation cannot be_<br>_accepted because of a customer decision_<br>_(Creditor)._|
||||**_LEGL_**|_LegalDecision_<br>_Reported when the cancellation cannot be_<br>_accepted because of regulatory rules._|
||||**_NOAS_**|_NoAnswerFromCustomer_<br>_No response from beneficiary (to the cancellation_<br>_request)._|
||||**_NOOR_**|_NoOriginalTransactionReceived_<br>_Original transaction (subject to cancellation)_<br> _id_|
|4.20|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Reason<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_never receve._<br>Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 86 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Nega**|**tive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.21|1..<br>13|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Additional Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R053 The specific reference of the Originator_<br>_PSP initiating the Recall._<br>_AT-R057 Reason code for non-acceptance of the_<br>_Recall._<br>**_s)_** _Mandatory._<br>_First occurrence is mandatory and must start_<br>_with "ATR053/" followed by the information as_<br>_per attribute description._<br>_When reason code is "LEGL" under 4.19, two_<br>_further occurrences are allowed to precise the_<br>_reason and must start with "ATR057/"._<br>_When reason code was "FRAD" in the camt.056,_<br>_then up to ten further optional occurrences are_<br>_allowed, all starting with "FRAD/" followed by_<br>_all information available to file a legal claim to_<br>_recover the funds in case of reason code_<br>_‘Fraudulent originated SEPA Credit Transfer’._<br>Additional Information<br>Further details on the cancellation status reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|4.22|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Resolution Related Information<br>Reference of a return or a reversal transaction that<br>is initiated to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf|
||||**Type**|ResolutionData1|
|4.23|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|4.24|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt|
||||**Type**|ISODate|
|4.25|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Assigner|**ISO Name**<br>**ISO Definition**<br>|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>|
||||**XML Tag**|Assgnr|
||||<br>**Te**|Part40Choice|
|4.26|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Assignee|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne<br>Party40Choice|

<!-- page 87 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Neg**|**ative Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.27|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_An exact copy of all attributes of the initially sent_<br>_DS-02 which is to be cancelled._<br>**_(s)_** _Mandatory._<br>_The yellow shaded message elements under_<br>_‘Original Transaction Reference’ must be_<br>_populated with the same value as the message_<br>_elements of the original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>|
||||**Type**|OriginalTransactionReference28|
|4.28|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro_<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|4.29|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>|
||||**Type**|AmountType4Choice|
|4.30|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T051 Settlement Date of the Credit Transfer_<br>_in Euro_<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>|
||||**Type**|ISODate|
|4.31|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|4.32|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>|
|4.33|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|

<!-- page 88 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Neg**|**ative Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.34|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|4.35|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category Purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then‘Local Instrument/Code’ must be populated_<br>_with ‘"PERI" (Payment with Extended_<br>_Remittance Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation27|
|4.36|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++PaymentMethod|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|4.37|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|4.38|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|4.39|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 Name of the Originator Reference_<br>_Party._<br>_AT-P007 Identification Code of the Originator_<br>_Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|

<!-- page 89 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Ne**|**gative Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.40|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 Name of the Originator - Mandatory._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator’s Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|4.41|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|4.42|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.43|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>|
||||**Type**|CashAccount38|
|4.44|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.45|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|4.46|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 Name of the Beneficiary – Mandatory._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Type**|Part40Choice|
|4.47|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 90 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Neg**|**ative Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.48|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E007 Name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 Identification Code of the Beneficiary_<br>_Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>|
||||**Type**|Party40Choice|
|4.49|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp|
||||<br>**Type**|Purpose2Choice|
|5.0|0..1|Resolution Of Investigation V09<br>+Modification Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Modification Details<br>Specifies the details of the underlying transaction<br>being modified.<br>ModDtls|
||||**Type**|PaymentTransaction107|
|6.0|0..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Claim Non Receipt Details<br>Specifies the details of the underlying transaction<br>for which a claim non receipt has been initiated.<br>ClmNonRctDtls|
||||**Type**|ClaimNonReceipt2Choice|
|7.0|0..1|Resolution Of Investigation V09<br>+Statement Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Statement Details<br>Details on the underlying statement entry.<br>StmtDtls|
||||**Type**|StatementResolutionEntry4|
|8.0|0..1|Resolution Of Investigation V09<br>+Correction Transaction|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Correction Transaction<br>References a transaction initiated to fix the case<br>under investigation.<br>CrrctnTx|
||||**Type**|CorrectiveTransaction4Choice|
|9.0|0..1|Resolution Of Investigation V09<br>+Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Related Information<br>Reference to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|
|10.0|0..n|Resolution Of Investigation V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 91 -->

- **2.6 Inter-PSP Positive Response to a Recall of SEPA Credit Transfer Dataset (DS-06)**

- **2.6.1 Use of inter-PSP return credit transfer message (pacs.004.001.09)**

The positive response to a:

- Recall of Credit Transfer message (camt.056.001.08);

- Request for Status Update on a Recall of Credit Transfer message (pacs.028.001.03, refer to section ‘Request for Status Update on a Recall of Credit Transfer’ below);

is to be made using an inter-PSP return credit transfer message (pacs.004.001.09), where the following apply:

- Index 1.9 ‘Interbank Settlement Date’ to be populated with AT-R056 ‘The Settlement Date for the positive response to a Recall’.

- Index 3.13 ‘Returned Interbank Settlement Amount’ to be populated with ATR054 ‘The returned amount of a positive response to the Recall in euro’.

- Index 3.17 ‘Returned Instructed Amount’ may be used.

- Index 3.22 ‘Amount’ (under ‘Charges Information’) to be populated with AT-R055 ‘The fee for the positive response to the Recall in euro’, if any.

- Index 3.24 ‘Financial Institution Identification’ (under ‘Agent’ under ‘Charges Information’) to be populated with AT-C002 ‘The BIC code of the Beneficiary PSP’.

- Index 3.31 ‘Originator’ to be populated with AT-R002 ‘The Identification of the type of party initiating the “R” message.

- Index 3.33 ‘Reason/Code’ (under ‘Return Reason Information’) to be populated only with “FOCR” (Following Cancellation Request).

- Index 3.35 ‘Additional Information’ (under ‘Return Reason Information’) to be used with a mandatory occurrence starting with “ATR053/” followed by the information as per attribute description ‘The Specific Reference of the Originator PSP initiating the Recall’.

The message caters for a single or a group positive response.

**Note** : Attribute AT-R001 ‘The type of R-message’ is implied by the ‘Message Name’, ‘pacs.004.001.09’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional)and ‘Reason’ under ‘Return Reason Information’ set to “FOCR”.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 92 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Po**|**sitive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Payment Return V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Return V09<br>Scope<br>The PaymentReturn message is sent by an agent<br>to the previous agent in the payment chain to<br>undo a payment previously settled.<br>PmtRtr<br>PaymentReturnV09|
|1.0|1..1|Payment Return V09<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader90|
|1.1|1..1|Payment Return V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Message Identification<br>Point to point reference, as assigned by the<br>instructing party and sent to the next party in the<br>chain, to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Payment Return V09<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|Payment Return V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn<br>Authorisation1Choice|
|1.4|0..1|Payment Return V09<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg|
||||**Type**|BatchBookingIndicator|
|1.5|1..1|Payment Return V09<br>+Group Header<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 93 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Posi**|**tive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.6|0..1|Payment Return V09<br>+Group Header<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>18|
|1.7|0..1|Payment Return V09<br>+Group Header<br>++Group Return|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Group Return<br>Indicates whether the return applies to the whole<br>group of transactions or to individual transactions<br>within the original group(s).<br>GrpRtr|
||||**Type**|TrueFalseIndicator|
|1.8|1..1|Payment Return V09<br>+Group Header<br>++Total Returned Interbank Settlement<br>Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rl()_**|**_s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>_The fractional part has a maximum of two digits._|
||||**_ues_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Total Returned Interbank Settlement Amount<br>Total amount of money moved between the<br>instructing agent and the instructed agent in the<br>return message.<br>TtlRtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999999999.99_|
|1.9|1..1|Payment Return V09<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R056 Settlement Date for the positive_<br>_response to a Recall._<br>**_s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt|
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

<!-- page 94 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Pos**|**itive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.12|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct<br>CashAccount38|
|1.13|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys|
||||<br>**Type**|ClearingSystemIdentification3Choice|
||1..1||**XML Tag**|xs:choice|
|1.14|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Infrastructure through which the payment<br>instruction is processed, as published in an<br>external clearing system identification code list.<br>Cd<br>ExternalCashClearingSystem1Code<br>1<br>**..** 3<br>_1_<br>_.._ _3_|
|1.15|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Clearing system identification in a proprietary<br>form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|1.16|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>Instructing Reimbursement Agent<br>Agent through which the instructing agent will<br>reimburse the instructed agent.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstgRmbrsmntAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.17|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructing reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstgRmbrsmntAgtAcct<br>CashAccount38|
|1.18|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If InstructedReimbursementAgent<br>contains a branch of the InstructedAgent, then the<br>party in InstructedAgent will claim<br>reimbursement from that branch/will be paid by<br>that branch.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstdRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.19|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructed reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstdRmbrsmntAgtAcct<br>CashAccount38|

<!-- page 95 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Pos**|**itive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.20|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If ThirdReimbursementAgent contains a<br>branch of the InstructedAgent, then the party in<br>InstructedAgent will claim reimbursement from<br>that branch/will be paid by that branch.<br>ThrdRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.21|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct<br>CashAccount38|
|1.22|0..1|Payment Return V09<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.23|0..1|Payment Return V09<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.0|0..1|Payment Return V09<br>+Original Group Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Sub-elements of ‘Original Group Information’_<br>_must be present in either 'Original Group_<br>_Information’ or in ‘Transaction Information’._<br>Original Group Information<br>Information concerning the original group of<br>transactions, to which the message refers.<br>OrgnlGrpInf<br>OriginalGroupHeader18|
|2.1|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.2|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Name Identification|<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>**_(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|Payment Return V09<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 96 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Po**|**sitive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.4|0..n|Payment Return V09<br>+Original Group Information<br>++Return Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Return Reason Information<br>Provides detailed information on the return<br>reason.<br>RtrRsnInf<br>PaymentReturnReason6|
|3.0|1..n|Payment Return V09<br>+Transaction Information|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transactions,<br>to which the return message refers.<br>TxInf<br>PaymentTransaction112|
|3.1|1..1|Payment Return V09<br>+Transaction Information<br>++Return Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Mandatory._<br>Return Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the returned transaction.<br>Usage: The instructing party is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>RtrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.2|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|**_le(s)_** _Sub-elements of ‘Original Group Information’_<br>_must be present in either 'Original Group_<br>_Information’ or in ‘Transaction Information’._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OiilGIfti29|
|3.3|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Identification|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|rgnaroupnormaon<br>Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.4|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.5|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|3.6|0..1|Payment Return V09<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 97 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Pos**|**itive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.7|1..1|Payment Return V09<br>+Transaction Information<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.8|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Originator’s PSP and is unique over time._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.9|0..1|Payment Return V09<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.10|0..1|Payment Return V09<br>+Transaction Information<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.11|1..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>**_(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 98 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Pos**|**itive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.12|0..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the OriginalInterbankSettlementDate is<br>the interbank settlement date of the original<br>instruction return message, and not of the return<br>message.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|3.13|1..1|Payment Return V09<br>+Transaction Information<br>++Returned Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-R054 The returned amount of a positive_<br>_response to the Recall in euro._<br>**_(s)_** _The amount must be equal to the ‘Original_<br>_Interbank Settlement Amount’ less, if present, the_<br>_‘Amount’ under ‘Charges Information’._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Returned Interbank Settlement Amount<br>Amount of money to be moved between the<br>instructing agent and the instructed agent in the<br>returned instruction.<br>RtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.14|0..1|Payment Return V09<br>+Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the InterbankSettlementDate is the<br>interbank settlement date of the return message,<br>and not of the original instruction.<br>IntrBkSttlmDt|
||||**Type**|ISODate|
|3.15|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.|
||||**XML Tag**<br>**Type**|Usage: the SettlementPriority is the settlement<br>priority of the return message, and not of the<br>original instruction.<br>SttlmPrty<br>Priority3Code|
|3.16|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn<br>SettlementDateTimeIndication1|

<!-- page 99 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Posit**|**ive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.17|0..1|Payment Return V09<br>+Transaction Information<br>++Returned Instructed Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Returned Instructed Amount<br>Amount of money to be moved between the<br>debtor and the creditor, before deduction of<br>charges, in the returned transaction.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>RtrdInstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.18|0..1|Payment Return V09<br>+Transaction Information<br>++Exchange Rate|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_<br>11|
|3.19|0..1|Payment Return V09<br>+Transaction Information<br>++Compensation Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>|Compensation Amount<br>Amount of money asked or paid as compensation<br>for the processing of the instruction.<br>CompstnAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>|
||||**_SEPA Inclusive_**|_0_<br>**..**|
|3.20|0..1|Payment Return V09<br>+Transaction Information<br>++Charge Bearer|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restric_**<br>|**_s)_** _Only "SLEV" is allowed._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>Usage: The ChargeBearer applies to the return<br>message, not to the original instruction.<br>ChrgBr<br>ChargeBearerType1Code<br>**_tions_**<br>|
||||**_SLEV_**|_FollowingServiceLevel_<br>_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|3.21|0..1|Payment Return V09<br>+Transaction Information<br>++Charges Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _Only one occurrence is allowed._<br>Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the processing of<br>the return transaction.<br>ChrgsInf<br>Charges7|

<!-- page 100 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Po**|**sitive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.22|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigit_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-R055 Fee for the positive response to the_<br>_Recall in euro._<br>**_e(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Amount<br>Transaction charges to be paid by the charge<br>bearer.<br>Amt<br>ActiveOrHistoricCurrencyAndAmount<br>**_s_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.23|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Agent<br>Agent that takes the transaction charges or to<br>which the transaction charges are due.<br>Agt<br>BranchAndFinancialInstitutionIdentification6|
|3.24|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Financial Institution Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_e(s)_** _Only 'BICFI' is allowed._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId<br>|
||||**Type**|FinancialInstitutionIdentification18|
|3.25|0..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId<br>BranchData3|
|3.26|0..1|Payment Return V09<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by the clearing<br>system, to unambiguously identify the return<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.27|0..1|Payment Return V09<br>+Transaction Information<br>++Instructing Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 101 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Pos**|**itive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.28|0..1|Payment Return V09<br>+Transaction Information<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.29|0..1|Payment Return V09<br>+Transaction Information<br>++Return Chain|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Return Chain<br>Provides all parties (agents and non-agents)<br>involved in a return transaction.<br>RtrChain<br>|
||||**Type**|TransactionParties7|
|3.30|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>_Only one occurrence of ‘Return Reason_<br>_Information’ is allowed._<br>Return Reason Information<br>Provides detailed information on the return<br>reason.<br>RtrRsnInf|
||||**Type**|PaymentReturnReason6|
|3.31|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-R002 Identification of the type of party_<br>_initiating the "R" message._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' for an Agent or ‘Name’ for a_<br>_non-financial institution._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the return.<br>Orgtr<br>|
||||**Type**|PartyIdentification135|
|3.32|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the return.<br>Rsn|
||||**Type**|ReturnReason5Choice|
||1..1||**XML Tag**|xs:choice|
|3.33|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only "FOCR" is allowed._<br>Code<br>Reason for the return, as published in an external<br>reason code list.<br>Cd<br>ExternalReturnReason1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_FOCR_**|_FollowingCancellationRequest_|
|||||_Return following a cancellation request_|
|3.34|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the return, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 102 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Posi**|**tive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.35|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Additional Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|_AT-R053 Specific Reference of the Originator_<br>_PSP initiating the recall._<br>**_s)_** _Mandatory._<br>_Only one occurence starting with “ATR053/”_<br>_followed by the information as per attribute_<br>_description is allowed._<br>Additional Information<br>Further details on the return reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_105_|
|3.36|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference|**_g_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>_An exact copy of all attributes of the received_<br>_DS-02 which is being returned._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.37|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>|
|3.38|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**..**<br>Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.39|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the credit transfer._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.40|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>|
|3.41|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|

<!-- page 103 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Pos**|**itive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.42|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.43|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.44|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.45|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.46|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.47|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.48|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|

<!-- page 104 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Po**|**sitive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.49|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.50|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 IBAN of the account of the Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|3.51|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.52|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct|
||||**Type**|CashAccount38|
|3.53|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>|
||||**XML Tag**|CdtrAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|3.54|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||<br>**Type**|CashAccount38|
|3.55|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor|
||||**ISO Definition**<br>**XML T**|Party to which an amount of money is due.<br>Cd|
||||**ag**<br>**Type**|tr<br>Party40Choice|
|3.56|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 105 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Pos**|**itive Response to Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.57|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|3.58|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer_<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.59|0..n|Payment Return V09<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|Payment Return V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 106 -->

- **2.7 Request for Status Update on a Recall of SEPA Credit Transfer**

### **2.7.1 Use of the FI to FI Payment Status Request (pacs.028.001.03)**

This message is sent to the Beneficiary PSP in case the Originator PSP did not receive a response to a Recall, where the following applies:

- Index 3.3 ‘Original Instruction Identification’ must be populated with the ‘Cancellation Identification’ (AT-R053) of the related camt.056 transaction information.

The message caters for a single or group status request.

**Note:** The use case of the message is implied by the ‘Message Name’, ‘pacs.028.001.03’, the ‘Original Message Name Identification’ must begin with camt.056 (the addition of a variant number and version number is optional) and the population of index 3.3 ‘Original Instruction Identification’.

**Note:** Message elements under ‘Original Transaction Reference’ are based on DS-02 attributes _._

<!-- page 107 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for**|**Status Update on a Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FIPayment Status Request V03|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FIPayment Status Request V03<br>The<br>FinancialInstitutionToFinancialInstitutionPayme<br>ntStatusRequest message is sent by the debtor<br>agent to the creditor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system.  It is used to request a<br>FIToFIPaymentStatusReport message containing<br>information on the status of a previously sent<br>instruction.<br>FIToFIPmtStsReq<br>FIToFIPaymentStatusRequestV03|
|1.0|1..1|FITo FIPayment Status Request V03<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the status request<br>message.<br>GrpHdr<br>GroupHeader91|
|1.1|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm|
||||**Type**|ISODateTime|
|1.3|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.4|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructed Agent|**yp**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..1|FITo FIPayment Status Request V03<br>+Original Group Information|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>_Only one occurence is allowed._<br>Original Group Information<br>Original group information concerning the group<br>of transactions, to which the status request<br>message refers to.<br>OrgnlGrpInf<br>OriginalGroupInformation27|

<!-- page 108 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for St**|**atus Update on a Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.2|1..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Message Name Identification|<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_.._ <br>**_s)_** _Must begin with ‘camt.056’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.3|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|2.4|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original message.<br>OrgnlNbOfTxs<br>Max15NumericText|
||||**Pattern**|[0-9]{115}|
|2.5|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|,<br>Original Control Sum<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>_17_|
||||**TotalDigits**|18|
|3.0|1..n|FITo FIPayment Status Request V03<br>+Transaction Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_s)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transaction,<br>to which the status request message refers.<br>TxInf|
||||**Te**|PamentTransaction113|
|3.1|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Status Request Identification|**yp**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|y<br>**_s)_** _Mandatory._<br>_This ID must be forwarded to the Beneficiary_<br>_PSP (and therefore it is not a point-to-point_<br>_reference)._<br>Status Request Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the status request.<br>Usage: The instructing party is the party sending<br>the request message and not the party that sent<br>the original instruction that is being reported on.<br>StsReqId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.2|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Group Information|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Original Group Information<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|

<!-- page 109 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for S**|**tatus Update on a Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.3|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Mandatory._<br>_Must be populated with the cancellation ID_<br>_(AT-R053) of the related camt.056 'Transaction_<br>_Information'._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.4|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_e(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|3.5|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_e(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.6|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.7|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Acceptance Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime|
|3.8|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 110 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for S**|**tatus Update on a Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.9|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructing Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.10|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructed Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.11|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.12|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_|
||||<br>**TotalDigits**<br>**_SEPA Inclusive_**|<br>18<br>_0.01_<br>**..** _999999999.9_|
|3.13|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||**Type**|AmountType4Choice|
|3.14|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the credit_<br>_transfer._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.15|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt|
|3.16|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|

<!-- page 111 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for S**|**tatus Update on a Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.17|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.18|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.19|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 The category purpose of the credit_<br>_transfer._<br>_AT-T001 The identification code of the Scheme._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.20|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.21|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.22|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.23|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|

<!-- page 112 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for S**|**tatus Update on a Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.24|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 The name of the Originator._<br>_AT-P005 The address of the Originator._<br>_AT-P004 The Originator identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.25|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|3.26|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.27|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.28|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP_<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.29|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML T**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdAA|
||||**ag**|trgtcct<br>|
||||**Type**|CashAccount38|
|3.30|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Tpe**|Part40Choice|
|3.31|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**y**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 113 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for S**|**tatus Update on a Recall of Credit Transfer**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.32|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|3.33|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer_<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.34|0..n|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|FITo FIPayment Status Request V03<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 114 -->

### **2.8 Request for Recall by the Originator Dataset (DS-07)**

### **2.8.1 Use of FI-to-FI Payment Cancellation Request (camt.056.001.08)**

The message is used to submit the request made by the Originator to cancel a pacs.008 for other reasons than those allowed in a Recall (refer to section ‘Inter-PSP Recall of Credit Transfer Dataset’ above). As a consequence, the following apply:

- Index 4.3 ‘Cancellation Identification’ can only be populated with AT-R072 ‘The specific reference of the Originator PSP for the Request for Recall by the Originator’.

- Index 4.19 ‘Originator’ can only be populated with AT-P001 ‘The name of the Originator’.

- Index 4.20 ‘Reason’ is to be populated with AT-R071 ‘Reason code for the Request for Recall by the Originator’.

- Index 4.21 ‘Code’ can only be populated with ISO codes “AC03” (Wrong IBAN), “AM09” (Wrong Amount) and “CUST” (Requested By Customer).

- Index 4.23 ‘Additional Information’ is to be populated with AT-R073 ‘Additional Information to AT-R071 Reason code for the Request for Recall by the Originator’ which can be used in accordance with above reason codes.

The message can also be used for a Request for Recall by the Originator of a Credit Transfer with Extended Remittance Information (ERI, please refer to section ‘Inter-PSP payment with use of the Extended Remittance Information option’ below) whereby only AT-T010 ‘The unstructured Remittance Information sent by the Originator to the Beneficiary in the Credit Transfer Instruction’ will be forwarded.

The message caters for single or group cancellation requests.

**Note** : The use case of the message is implied by the ‘Message Name’, ‘camt.056.001.08’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional), ‘Originator’ set to AT-P001 ‘The name of the Originator’ and ‘Reason’ set to “AC03”, “AM09” or ‘CUST’ (under ‘Code’).

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

**Note** : Only one Request for Recall by the Originator can be sent for a given SCT Transaction. The Originator PSP is not allowed to send another Request for Recall by the Originator for the same initial SCT Transaction

<!-- page 115 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request for Recall by the Originator**<br>**SEPA Core Requirements**|
|---|---|---|---|
|||Document|**XML Tag**<br>Document<br>**Type**<br>Document|
||1..1|FITo FIPayment Cancellation Request V08|**ISO Name**<br>FITo FIPayment Cancellation Request V08<br>**ISO Definition**<br>Scope<br>The FIToFIPaymentCancellationRequest<br>message is sent by a case creator/case assigner to<br>a case assignee.<br>This message is used to request the cancellation<br>of an original payment instruction. The<br>FIToFIPaymentCancellationRequest message is<br>exchanged between the instructing agent and the<br>instructed agent to request the cancellation of a<br>interbank payment message previously sent (such<br>as FIToFICustomerCreditTransfer,<br>FIToFICustomerDirectDebit or<br>FinancialInstitutionCreditTransfer).<br>The FIToFIPaymentCancellationRequest<br>message supports both the request for<br>cancellation (the instructed agent - or assignee -<br>has not yet processed and forwarded the payment<br>instruction) as well as the request for refund<br>(payment has been fully processed already by the<br>instructed agent - or assignee).<br>**XML Tag**<br>FIToFIPmtCxlReq<br>**Type**<br>FIToFIPaymentCancellationRequestV08|
|1.0|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment|**ISO Name**<br>Assignment<br>**ISO Definition**<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.<br>**XML Tag**<br>Assgnmt|
||||**Type**<br>CaseAssignment5|
|1.1|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Identification|**ISO Name**<br>Identification<br>**ISO Definition**<br>Uniquely identifies the case assignment.<br>**XML Tag**<br>Id<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>_Instructing Party._<br>**_SEPA Usage Rule(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Assigner<br>**ISO Definition**<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>**XML Tag**<br>Assgnr<br>**Type**<br>Party40Choice|
|1.3|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>_Instructed Party._<br>**_SEPA Usage Rule(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Assignee<br>**ISO Definition**<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>**XML Tag**<br>Assgne<br>**Type**<br>Party40Choice|

<!-- page 116 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Requ**|**est for Recall by the Originator**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.4|1..1|FITo FIPayment Cancellation Request V08<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm<br>ISODateTime|
|2.0|0..1|FITo FIPayment Cancellation Request V08<br>+Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Case<br>Identifies the investigation case.<br>Case|
||||**Type**|Case5|
|3.0|0..1|FITo FIPayment Cancellation Request V08<br>+Control Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Control Data<br>Provides details on the number of transactions<br>and the control sum of the message.<br>CtrlData|
||||**Type**|ControlData1|
|3.1|1..1|FITo FIPayment Cancellation Request V08<br>+Control Data<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText|
||||**Pattern**|[0-9]{1,15}|
|3.2|0..1|FITo FIPayment Cancellation Request V08<br>+Control Data<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>|
||||**TotalDigits**|18|
|4.0|1..n|FITo FIPayment Cancellation Request V08<br>+Underlying|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Underlying<br>Identifies the payment instruction to be cancelled.<br>Undrlyg|
||||**Type**|UnderlyingTransaction23|
|4.1|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Original Group Information And<br>Cancellation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Original Group Information And Cancellation<br>Provides information on the original message, to<br>which the cancellation refers.<br>OrgnlGrpInfAndCxl|
||||<br>**Type**|OriginalGroupHeader15|
|4.2|1..n|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**|**_s)_** _Mandatory._<br>Transaction Information<br>Provides information on the original transactions<br>to which the cancellation request message refers.|
||||**XML Tag**|<br>TxInf|
||||<br>**Type**|PaymentTransaction106|
|4.3|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R072 The specific reference of the Originator_<br>_PSP for the Request for Recall by the Originator._<br>**_s)_** _Mandatory._<br>_This element must be transported up to the_<br>_Creditor Agent._<br>Cancellation Identification<br>Unique and unambiguous identifier of a<br>cancellation request, as assigned by the assigner.<br>Usage: The cancellation request identification can<br>be used for reconciliation or to link tasks relating<br>to the cancellation request.<br>CxlId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 117 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Recall by the Originator**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.4|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Case<br>Set of elements to uniquely and unambiguously<br>identify an exception or an investigation<br>workflow.<br>Case<br>Case5|
|4.5|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|4.6|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.7|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|4.8|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group Information<br>++++OriginalCreation DateTime|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|4.9|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|4.10|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original End To End Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 118 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Recall by the Originator**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.11|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|4.12|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original UETR|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_.._ <br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|4.13|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|4.14|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Interbank Settlement Amount|**_g_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|_.._ <br>_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>**_(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|4.15|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the Credit Transfer._<br>**_(s)_** _Mandatory._<br>Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|4.16|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 119 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Recall by the Originator**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.17|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne<br>BranchAndFinancialInstitutionIdentification6|
|4.18|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Cancellation Reason Information<br>Provides detailed information on the cancellation<br>reason.<br>CxlRsnInf|
||||**Te**|PamentCancellationReason5|
|4.19|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Originator|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|y<br>_AT-P001 The name of the Originator._<br>**_(s)_** _Mandatory._<br>_Only 'Name' is allowed._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the cancellation request.<br>Orgtr|
||||<br>**Type**|PartyIdentification135|
|4.20|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R071 Reason code for the Request for Recall_<br>_by the Originator._<br>**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the cancellation.<br>Rsn|
||||**Te**|CancellationReason33Choice|
||1..1||**yp**<br>**XML Tag**|xs:choice|
|4.21|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Reason<br>+++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_(s)_** _Only "AC03", "AM09" or "CUST" are allowed._<br>Code<br>Reason for the cancellation request, in a coded<br>form.<br>Cd<br>ExternalCancellationReason1Code<br>1<br>**..** 4|
||||**_SEPA Length_**|_1_<br>_..4_|
||||<br>**_SEPA Code Restr_**|<br>**_ictions_**|
||||**_AC03_**|_InvalidCreditorAccountNumber_<br>_Wrong account number in Credit Transfer._|
||||**_AM09_**|_WrongAmount_<br>_Amount is not the amount agreed or expected._|
||||**_CUST_**|_RequestedByCustomer_<br>_Cancellation requested by the Debtor._|
|4.22|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Reason<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Reason for the cancellation request, in a<br>proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Lth_**|_1_<br>_35_|
|4.23|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Cancellation Reason Information<br>++++Additional Information|**_eng_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>_AT-R073 Additional information to AT-R071_<br>_Reason code for the Request for Recall by the_<br>_Originator._<br>**_(s)_** _Only one occurrence is allowed._<br>Additional Information<br>Further details on the cancellation request reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|

<!-- page 120 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Requ**|**est for Recall by the Originator**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.24|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of the original Inter-PSP Payment_<br>_dataset (DS-02) to which the Request for Recall_<br>_by the Originator relates to._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|4.25|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|4.26|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|4.27|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|4.28|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|4.29|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Requested Execution Date|**yp**<br>**ISO Name**<br>**ISO Definition**<br>|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>|
|4.30|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**XML Tag**<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ReqdExctnDt<br>DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|4.31|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|

<!-- page 121 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Recall by the Originator**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.32|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category Purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then ‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|4.33|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++PaymentMethod|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|4.34|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|4.35|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>|
||||**XML Tag**<br>**Type**|RmtInf<br>RemittanceInformation16|
|4.36|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|4.37|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 Name of the Originator - Mandatory._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator’s Identification Code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|

<!-- page 122 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Re**|**quest for Recall by the Originator**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.38|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|4.39|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.40|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct|
||||<br>**Type**|CashAccount38|
|4.41|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstittionIdentification6|
|4.42|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|u<br>Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|4.43|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>|_AT-E001 Name of the Beneficiary_<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>|
||||**XML Tag**|Cdtr|
||||**Te**|Part40Choice|
|4.44|1..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Creditor Account|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|y<br>_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||<br>**T**|ChAt38|
|4.45|0..1|FITo FIPayment Cancellation Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**ype**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|asccoun<br>_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|

<!-- page 123 -->

<!-- Start of picture text -->
# SEPA Message Element Request for Recall by the Originator<br>Mult SEPA Core Requirements<br>4.46 0..1 FITo FIPayment Cancellation Request V08 SEPA Rulebook AT-T007 The purpose of the SEPA Credit<br>+Underlying Transfer.<br>++Transaction Information ISO Name Purpose<br>+++Original Transaction Reference ISO Definition Underlying reason for the payment transaction.<br>++++Purpose<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>XML Tag Purp<br>Type Purpose2Choice<br>4.47 0..n FITo FIPayment Cancellation Request V08 ISO Name Supplementary Data<br>+Underlying ISO Definition Additional information that cannot be captured in<br>++Transaction Information the structured elements and/or any other specific<br>+++Supplementary Data block.<br>XML Tag SplmtryData<br>Type SupplementaryData1<br>5.0 0..n FITo FIPayment Cancellation Request V08 ISO Name Supplementary Data<br>+Supplementary Data ISO Definition Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>XML Tag SplmtryData<br>Type SupplementaryData1<br><!-- End of picture text -->

<!-- page 124 -->

- **2.9 Inter-PSP Negative Response to the Request for Recall by the Originator Dataset (DS-08)**

### **2.9.1 Use of Resolution of Investigation (camt.029.001.09)**

In the context of a Request for Recall by the Originator of an SCT, this message is used to transmit a negative response to a:

- Request for Recall by the Originator message (FI-to-FI Payment Cancellation Request V01, camt.056.001.08);

- Request for Status Update on a Request for Recall by the Originator message (FI-to-FI Payment Status Request, pacs.028.001.03, refer to section ‘Request for Status Update on a Request for Recall by the Originator’ below);

where the following apply:

- Index 3.0 ‘Status’: only sub-element ‘Confirmation’ can be used, populated with “RJCR” (Rejected Cancellation Request).

- Index 4.21 ‘Additional Information’:

   - A mandatory occurrence starting with “ATR072/” followed by the information as per attribute description ‘The specific reference of the Originator PSP for the Request for Recall by the Originator’.

   - In addition, when reason code was “AC03” (Wrong IBAN) in the camt.056, up to ten occurrences are allowed all starting with “ATR078/” followed by the information as per attribute description ‘Provision of all information available to file a legal claim to recover the funds in case of reason code ‘wrong unique identifier of the Beneficiary account’ (optional)’.

`o` As a consequence, the ‘SEPA Mult.’ is set to [1..11].

The message caters for a single or a group negative response.

**Note** : The use case of the message is implied by the ‘Message Name’, ‘camt.029.001.09’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional)  and ‘Status’ set to “RJCR”.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 125 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Negative Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Resolution Of Investigation V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Of Investigation V09<br>Scope<br>The ResolutionOfInvestigation message is sent by<br>a case assignee to a case creator/case assigner.<br>This message is used to inform of the resolution<br>of a case, and optionally provides details about.<br>- the corrective action undertaken by the case<br>assignee;<br>- information on the return where applicable.<br>RsltnOfInvstgtn<br>ResolutionOfInvestigationV09|
|1.0|1..1|Resolution Of Investigation V09<br>+Assignment|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The Assigner must be the sender of this<br>confirmation and the Assignee must be the<br>receiver.<br>Assgnmt|
||||**Type**|CaseAssignment5|
|1.1|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructing Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>Assgnr<br>Party40Choice|
|1.3|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_Instructed Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>Assgne|
||||<br>**Type**|Party40Choice|
|1.4|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm<br>ISODateTime|
|2.0|0..1|Resolution Of Investigation V09<br>+Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies a resolved case.<br>RslvdCase<br>Case5|
|3.0|1..1|Resolution Of Investigation V09<br>+Status|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only ‘Confirmation’ is allowed._<br>Status<br>Indicates the status of the investigation.<br>Sts<br>InvestigationStatus5Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 126 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Negative Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.1|1..1|Resolution Of Investigation V09<br>+Status<br>++Confirmation|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>**_SEPA Code Restr_**<br>|**_(s)_** _Only "RJCR" is allowed._<br>Confirmation<br>Specifies the status of the investigation, in a<br>coded form.<br>Conf<br>ExternalInvestigationExecutionConfirmation1Co<br>de<br>1<br>**..** 4<br>_1_<br>_.._ _4_<br>**_ictions_**<br>|
||||**_RJCR_**|_RejectedCancellationRequest_<br>_Used when a requested cancellation has been_<br>_rejected._|
|3.2|1..n|Resolution Of Investigation V09<br>+Status<br>++Rejected Modification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Rejected Modification<br>Reason for the rejection of a modification<br>request, in a coded form.<br>RjctdMod<br>MdifitiSttR1Chi|
|3.3|1..1|Resolution Of Investigation V09<br>+Status<br>++Duplicate Of|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|ocaonauseasonoce<br>Duplicate Of<br>Indicates a duplicated case.<br>Usage: When present, the case identified in the<br>message must be closed. The case identified as<br>duplicated (in this component) will be pursued.<br>DplctOf|
|3.4|1..1|Resolution Of Investigation V09<br>+Status<br>++Assignment Cancellation Confirmation|<br>**Type**<br>**ISO Name**<br>**ISO Definition**|Case5<br>Assignment Cancellation Confirmation<br>Indicates whether the cancellation of the<br>assignment is confirmed or rejected.<br>Usage: If yes, the cancellation of the assignment<br>is confirmed.<br>If no, the cancellation of the assignment is<br>rejected and the investigation process will|
|4.0|1..n|Resolution Of Investigation V09<br>+Cancellation Details|**XML Tag**<br>**Type**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>continue.<br>AssgnmtCxlConf<br>YesNoIndicator<br>**_(s)_** _Mandatory._<br>Cancellation Details<br>Specifies the details of the underlying<br>transactions being cancelled.<br>CxlDtls<br>UnderlyingTransaction22|
|4.1|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Original Group Information And Status|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information And Status<br>Provides information on the original cancellation<br>message, to which the resolution refers.<br>OrgnlGrpInfAndSts<br>OriginalGroupHeader14|
|4.2|0..n|Resolution Of Investigation V09<br>+Cancellation Details<br>++Original Payment Information And Status|**ISO Name**<br>**ISO Definition**|Original Payment Information And Status<br>Provides information on the original (group of)<br>transactions, to which the cancellation status<br>refers.|
|4.3|1..n|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status|**XML Tag**<br>**Type**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|OrgnlPmtInfAndSts<br>OriginalPaymentInstruction30<br>**_(s)_** _Mandatory._<br>Transaction Information And Status<br>Provides details on the original transactions to<br>which the cancellation request message refers.<br>TxInfAndSts<br>PaymentTransaction102|

<!-- page 127 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Negative Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.4|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Mandatory._<br>Cancellation Status Identification<br>Unique and unambiguous identifier of a<br>cancellation request status, as assigned by the<br>assigner.<br>Usage: The cancellation status identification can<br>be used for reconciliation or to link tasks relating<br>to the cancellation request.<br>CxlStsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.5|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies the resolved case.<br>RslvdCase<br>Case5|
|4.6|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|4.7|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.8|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.9|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Group Information<br>++++OriginalCreation DateTime|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|4.10|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 128 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Negative Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.11|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.12|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|4.13|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|4.14|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>|
|||||f0-9]{3}-[a-f0-9]{12}|
|4.15|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Transaction Cancellation Status|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>_Only "RJCR" is allowed._<br>Transaction Cancellation Status<br>Specifies the status of the transaction cancellation<br>request.<br>TxCxlSts<br>CancellationIndividualStatus1Code|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_RJCR_**|_RejectedCancellationReuest_|
|||||_q_<br>_Cancellation request is rejected_|
|4.16|1..n|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Cancellation Status Reason Information<br>Provides detailed information on the cancellation<br>status reason.<br>CxlStsRsnInf<br>CancellationStatusReason4|

<!-- page 129 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Negative Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.17|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 The name of the Beneficiary or AT-_<br>_C002 The BIC code of the Beneficiary PSP._<br>**_(s)_** _Mandatory._<br>_Limited to 'AnyBIC' for an Agent or ‘Name’ for a_<br>_non-financial institution._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the cancellation status.<br>Orgtr<br>PartyIdentification135|
|4.18|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Reason|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_AT-R077 Reason Code for non-acceptance of the_<br>_Request for Recall by the Originator._<br>**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the status report.|
||||**XML Tag**<br>|Rsn<br>|
||||**Type**|CancellationStatusReason3Choice|
||1..1||**XML Tag**|xs:choice|
|4.19|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Reason<br>+++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only "AC04", "AM04", "ARDT", "CUST",_<br>_"LEGL", "NOAR" or "NOOR" are allowed._<br>Code<br>Reason for the cancellation status, in a coded<br>form.<br>Cd|
||||**Type**<br>**ISO Length**<br>**_SEPA Length_**|ExternalPaymentCancellationRejection1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**<br>|**_ictions_**<br>|
||||**_AC04_**|_ClosedAccountNumber_|
|||||_Account number specified has been closed on the_<br>_receiver’s books._|
||||**_AM04_**|_InsufficientFunds_<br>_Amount of funds available to cover specified_<br>_message amount is insufficient._|
||||**_ARDT_**|_AlreadyReturned_<br>_Cancellation not accepted as the transaction has_|
|||||_already been returned._|
||||**_CUST_**|_CustomerDecision_<br>_Reported when the cancellation cannot be_<br>_accepted because of a customer decision_<br>_(Creditor)._|
||||**_LEGL_**|_LegalDecision_<br>_Reported when the cancellation cannot be_<br>_accepted because of regulatory rules._|
||||**_NOAS_**|_NoAnswerFromCustomer_<br>_No response from beneficiary (to the cancellation_<br>_request)._|
||||**_NOOR_**|_NoOriginalTransactionReceived_<br>_Original transaction (subject to cancellation)_<br> _id_|
|4.20|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Reason<br>+++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_never receve._<br>Proprietary<br>Reason for the status, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 130 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Negative Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.21|1..<br>11|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Cancellation Status Reason Information<br>++++Additional Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-R072 The specific reference of the Originator_<br>_PSP for the Request for Recall by the Originator._<br>_AT-R078 Provision of all information available_<br>_to file a legal claim to recover the funds in case_<br>_of reason code ‘wrong unique identifier of the_<br>_Beneficiary account’._<br>**_s)_** _Mandatory._<br>_First occurrence is mandatory and must start_<br>_with "ATR072/" followed by the information as_<br>_per attribute description._<br>_When reason code was "AC03" (Wrong IBAN) in_<br>_the camt.056, then up to ten further occurrences_<br>_are allowed, all starting with "ATR078/"_<br>_followed by the information as per attribute_<br>_description ._<br>Additional Information<br>Further details on the cancellation status reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_.._ _105_|
|4.22|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Related Information<br>Reference of a return or a reversal transaction that<br>is initiated to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|
|4.23|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|4.24|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|4.25|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr|
||||**Type**|Party40Choice|
|4.26|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne<br>Party40Choice|

<!-- page 131 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Negative Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.27|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of the original Inter-PSP Payment_<br>_Dataset (DS-02) to which the Request for Recall_<br>_by the Originator relates to._<br>**_(s)_** _Mandatory._<br>_The yellow shaded elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|4.28|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro_<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|4.29|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>|
||||**Type**|AmountType4Choice|
|4.30|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the Credit Transfer_<br>_in Euro_<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|4.31|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|4.32|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Requested Execution Date|**ISO Name**<br>**ISO Definition**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.|
|4.33|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|**XML Tag**<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ReqdExctnDt<br>DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|

<!-- page 132 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Negative Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.34|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|4.35|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category Purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then ‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation27|
|4.36|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++PaymentMethod|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|4.37|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|4.38|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|4.39|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|

<!-- page 133 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Negative Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.40|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 Name of the Originator - Mandatory._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator’s Identification Code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|4.41|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|4.42|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|4.43|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>|
||||**Type**|CashAccount38|
|4.44|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|4.45|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|4.46|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 Name of the Beneficiary – Mandatory._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary Identification Code._<br>**_(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Tpe**|Part40Choice|
|4.47|1..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Creditor Account|**y**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 134 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Negative Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.48|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>|
||||**Type**|Party40Choice|
|4.49|0..1|Resolution Of Investigation V09<br>+Cancellation Details<br>++Transaction Information And Status<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp|
||||<br>**Type**|Purpose2Choice|
|5.0|0..1|Resolution Of Investigation V09<br>+Modification Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Modification Details<br>Specifies the details of the underlying transaction<br>being modified.<br>ModDtls|
||||**Type**|PaymentTransaction107|
|6.0|0..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Claim Non Receipt Details<br>Specifies the details of the underlying transaction<br>for which a claim non receipt has been initiated.<br>ClmNonRctDtls|
||||**Type**|ClaimNonReceipt2Choice|
|7.0|0..1|Resolution Of Investigation V09<br>+Statement Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Statement Details<br>Details on the underlying statement entry.<br>StmtDtls|
||||**Type**|StatementResolutionEntry4|
|8.0|0..1|Resolution Of Investigation V09<br>+Correction Transaction|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Correction Transaction<br>References a transaction initiated to fix the case<br>under investigation.<br>CrrctnTx|
||||**Type**|CorrectiveTransaction4Choice|
|9.0|0..1|Resolution Of Investigation V09<br>+Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Related Information<br>Reference to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|
|10.0|0..n|Resolution Of Investigation V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 135 -->

- **2.10 Inter-PSP Positive Response to the Request for Recall by the Originator Dataset (DS-08)**

- **2.10.1 Use of inter-PSP return credit transfer message (pacs.004.001.09)**

In the context of a Request for Recall by the Originator of an SCT, this message is used to transmit a positive response to a:

- Request for Recall by the Originator message (FI-to-FI Payment Cancellation Request V01, camt.056.001.08);

- Request for Status Update on a Request for Recall by the Originator message (FI-to-FI Payment Status Request, pacs.028.001.03, refer to section ‘Request for Status Update on a Request for Recall by the Originator’ below);

where the following apply:

- Index 1.9 ‘Interbank Settlement Date’ to be populated with AT-R076 ‘The settlement date for the positive response to the Request for Recall by the Originator’.

- Index 3.13 ‘Returned Interbank Settlement Amount’ to be populated with ATR074 ‘The returned amount of the positive response to the Request for Recall by the Originator’.

- Index 3.17 ‘Returned Instructed Amount’ may be used.

- Index 3.22 ‘Amount’ (under ‘Charges Information’) to be populated with ATR075 ‘Fee for the positive response to the Request for Recall by the Originator’, if any.

- Index 3.24 ‘Financial Institution Identification’ (under ‘Agent’ under ‘Charges Information’) to be populated with AT-C002 ‘The BIC code of the Beneficiary PSP’.

- Index 3.31 ‘Originator’ to be populated with AT-R002 ‘The Identification of the type of party initiating the “R” message.

- Index 3.33 ‘Reason/Code’ (under ‘Return Reason Information’) to be populated only with “FOCR” (Following Cancellation Request).

- Index 3.35 ‘Additional Information’ (under ‘Return Reason Information’) to be used with a mandatory occurrence starting with “ATR072/” followed by the information as per attribute description ‘The specific reference of the Originator PSP for the Request for Recall by the Originator’.

The message caters for a single or a group positive response.

**Note:** Attribute AT-R001 ‘The type of R-message’ is implied by the ‘Message Name’, ‘pacs.004.001.09’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional), ‘Reason’ under ‘Return Reason Information’ set to “FOCR” and Originator set to AT-E001 ‘Name of the Beneficiary’.

**Note:** Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 136 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Payment Return V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Return V09<br>Scope<br>The PaymentReturn message is sent by an agent<br>to the previous agent in the payment chain to<br>undo a payment previously settled.<br>PmtRtr<br>PaymentReturnV09|
|1.0|1..1|Payment Return V09<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader90|
|1.1|1..1|Payment Return V09<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Message Identification<br>Point to point reference, as assigned by the<br>instructing party and sent to the next party in the<br>chain, to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Payment Return V09<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..2|Payment Return V09<br>+Group Header<br>++Authorisation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Authorisation<br>User identification or any user key to be used to<br>check whether the initiating party is allowed to<br>initiate transactions from the account specified in<br>the message.<br>Usage: The content is not of a technical nature,<br>but reflects the organisational structure at the<br>initiating side.<br>The authorisation element can typically be used<br>in relay scenarios, payment initiations, payment<br>returns or payment reversals that are initiated on<br>behalf of a party different from the initiating<br>party.<br>Authstn<br>Authorisation1Choice|
|1.4|0..1|Payment Return V09<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg|
||||**Type**|BatchBookingIndicator|
|1.5|1..1|Payment Return V09<br>+Group Header<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|

<!-- page 137 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.6|0..1|Payment Return V09<br>+Group Header<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>18|
|1.7|0..1|Payment Return V09<br>+Group Header<br>++Group Return|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Group Return<br>Indicates whether the return applies to the whole<br>group of transactions or to individual transactions<br>within the original group(s).<br>GrpRtr<br>|
||||**Type**|TrueFalseIndicator|
|1.8|1..1|Payment Return V09<br>+Group Header<br>++Total Returned Interbank Settlement<br>Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**|**_s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>_The fractional part has a maximum of two digits._|
||||**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|Total Returned Interbank Settlement Amount<br>Total amount of money moved between the<br>instructing agent and the instructed agent in the<br>return message.<br>TtlRtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>_2_|
||||**TotalDigits**<br>|18<br><br>|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999999999.99_|
|1.9|1..1|Payment Return V09<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-R076 The settlement date for the positive_<br>_response to the Request for Recall by the_<br>_Originator._<br>**_s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|1.10|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Ta**|Settlement Information<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>SttlmInf|
||||**g**<br>**Type**|SettlementInstruction7|
|1.11|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Method|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_s)_** _Only "CLRG", "INGA" and "INDA" are allowed._<br>Settlement Method<br>Method used to settle the (batch of) payment<br>instructions.<br>SttlmMtd<br>|
||||**Type**|SettlementMethod1Code|
||||**_SEPA Code Restric_**|**_tions_**|
||||**_CLRG_**|_ClearingSystem_<br>_Settlement is done through a payment clearing_<br>_system._|
||||**_INDA_**|_InstructedAgent_<br>_Settlement is done by the agent instructed to_<br>_execute a payment instruction._|
||||**_INGA_**|_InstructingAgent_<br>_Settlement is done by the agent instructing and_<br>_forwarding the payment to the next party in the_<br>_payment chain._|

<!-- page 138 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**|**-PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.12|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct<br>CashAccount38|
|1.13|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys|
||||<br>**Type**|ClearingSystemIdentification3Choice|
||1..1||**XML Tag**|xs:choice|
|1.14|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Infrastructure through which the payment<br>instruction is processed, as published in an<br>external clearing system identification code list.<br>Cd<br>ExternalCashClearingSystem1Code<br>1<br>**..** 3<br>_1_<br>_.._ _3_|
|1.15|1..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Clearing System<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Clearing system identification in a proprietary<br>form.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|1.16|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_.._ <br>Instructing Reimbursement Agent<br>Agent through which the instructing agent will<br>reimburse the instructed agent.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstgRmbrsmntAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.17|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructing Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructing reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstgRmbrsmntAgtAcct<br>CashAccount38|
|1.18|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If InstructedReimbursementAgent<br>contains a branch of the InstructedAgent, then the<br>party in InstructedAgent will claim<br>reimbursement from that branch/will be paid by<br>that branch.<br>Usage: If InstructingAgent and InstructedAgent<br>have the same reimbursement agent, then only<br>InstructingReimbursementAgent must be used.<br>InstdRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.19|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Instructed Reimbursement Agent<br>Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>instructed reimbursement agent account at its<br>servicing agent in the payment chain.<br>InstdRmbrsmntAgtAcct<br>CashAccount38|

<!-- page 139 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.20|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent<br>Agent at which the instructed agent will be<br>reimbursed.<br>Usage: If ThirdReimbursementAgent contains a<br>branch of the InstructedAgent, then the party in<br>InstructedAgent will claim reimbursement from<br>that branch/will be paid by that branch.<br>ThrdRmbrsmntAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.21|0..1|Payment Return V09<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct<br>CashAccount38|
|1.22|0..1|Payment Return V09<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.23|0..1|Payment Return V09<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.0|0..1|Payment Return V09<br>+Original Group Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Sub-elements of ‘Original Group Information’_<br>_must be present in either 'Original Group_<br>_Information’ or in ‘Transaction Information’._<br>Original Group Information<br>Information concerning the original group of<br>transactions, to which the message refers.<br>OrgnlGrpInf<br>OriginalGroupHeader18|
|2.1|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.2|1..1|Payment Return V09<br>+Original Group Information<br>++Original Message Name Identification|<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>**_(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|0..1|Payment Return V09<br>+Original Group Information<br>++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 140 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.4|0..n|Payment Return V09<br>+Original Group Information<br>++Return Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Return Reason Information<br>Provides detailed information on the return<br>reason.<br>RtrRsnInf<br>PaymentReturnReason6|
|3.0|1..n|Payment Return V09<br>+Transaction Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transactions,<br>to which the return message refers.<br>TxInf<br>PaymentTransaction112|
|3.1|1..1|Payment Return V09<br>+Transaction Information<br>++Return Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory._<br>Return Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the returned transaction.<br>Usage: The instructing party is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>RtrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.2|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|**_(s)_** _Sub-elements of ‘Original Group Information’_<br>_must be present in either 'Original Group_<br>_Information’ or in ‘Transaction Information’._<br>Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OiilGIfti29|
|3.3|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Identification|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|rgnaroupnormaon<br>Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.4|1..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.5|0..1|Payment Return V09<br>+Transaction Information<br>++Original Group Information<br>+++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|3.6|0..1|Payment Return V09<br>+Transaction Information<br>++Original Instruction Identification|**yp**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if provided in the original instruction._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 141 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.7|1..1|Payment Return V09<br>+Transaction Information<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.8|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Originator’s PSP and is unique over time._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.9|0..1|Payment Return V09<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.10|0..1|Payment Return V09<br>+Transaction Information<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.11|1..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>**_(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 142 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.12|0..1|Payment Return V09<br>+Transaction Information<br>++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the OriginalInterbankSettlementDate is<br>the interbank settlement date of the original<br>instruction return message, and not of the return<br>message.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|3.13|1..1|Payment Return V09<br>+Transaction Information<br>++Returned Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>|_AT-R074 The returned amount of the positive_<br>_response to the Request for Recall by the_<br>_Originator in euro._<br>**_s)_** _The amount must be equal to the ‘Original_<br>_Interbank Settlement Amount’ less, if present, the_<br>_‘Amount’ under ‘Charges Information’._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Returned Interbank Settlement Amount<br>Amount of money to be moved between the<br>instructing agent and the instructed agent in the<br>returned instruction.<br>RtrdIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>_2_<br>18<br><br>|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|3.14|0..1|Payment Return V09<br>+Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>Usage: the InterbankSettlementDate is the<br>interbank settlement date of the return message,<br>and not of the original instruction.<br>IntrBkSttlmDt<br>ISODate|
|3.15|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.<br>Usage: the SettlementPriority is the settlement<br>priority of the return message, and not of the<br>original instruction.<br>SttlmPrty<br>Priority3Code|
|3.16|0..1|Payment Return V09<br>+Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn<br>SettlementDateTimeIndication1|

<!-- page 143 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.17|0..1|Payment Return V09<br>+Transaction Information<br>++Returned Instructed Amount|**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Returned Instructed Amount<br>Amount of money to be moved between the<br>debtor and the creditor, before deduction of<br>charges, in the returned transaction.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>RtrdInstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.18|0..1|Payment Return V09<br>+Transaction Information<br>++Exchange Rate|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_<br>11|
|3.19|0..1|Payment Return V09<br>+Transaction Information<br>++Compensation Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>|Compensation Amount<br>Amount of money asked or paid as compensation<br>for the processing of the instruction.<br>CompstnAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>|
||||**_SEPA Inclusive_**|_0_<br>**..**|
|3.20|0..1|Payment Return V09<br>+Transaction Information<br>++Charge Bearer|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA Code Restric_**<br>|**_s)_** _Only "SLEV" is allowed._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>Usage: The ChargeBearer applies to the return<br>message, not to the original instruction.<br>ChrgBr<br>ChargeBearerType1Code<br>**_tions_**<br>|
||||**_SLEV_**|_FollowingServiceLevel_<br>_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|3.21|0..1|Payment Return V09<br>+Transaction Information<br>++Charges Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_s)_** _Only one occurrence is allowed._<br>Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the processing of<br>the return transaction.<br>ChrgsInf<br>Charges7|

<!-- page 144 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.22|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigit_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-R075 Fee for the positive response to the_<br>_Request for Recall by the Originator in euro._<br>**_e(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Amount<br>Transaction charges to be paid by the charge<br>bearer.<br>Amt<br>ActiveOrHistoricCurrencyAndAmount<br>**_s_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.23|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Agent<br>Agent that takes the transaction charges or to<br>which the transaction charges are due.<br>Agt<br>BranchAndFinancialInstitutionIdentification6|
|3.24|1..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Financial Institution Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_e(s)_** _Only 'BICFI' is allowed._<br>Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId<br>|
||||**Type**|FinancialInstitutionIdentification18|
|3.25|0..1|Payment Return V09<br>+Transaction Information<br>++Charges Information<br>+++Agent<br>++++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId<br>BranchData3|
|3.26|0..1|Payment Return V09<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by the clearing<br>system, to unambiguously identify the return<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.27|0..1|Payment Return V09<br>+Transaction Information<br>++Instructing Agent|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the return message and not the party that sent the<br>original instruction that is being returned.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 145 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.28|0..1|Payment Return V09<br>+Transaction Information<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).|
||||**XML Tag**<br>**Type**|Usage: The instructed agent is the party receiving<br>the return message and not the party that received<br>the original instruction that is being returned.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.29|0..1|Payment Return V09<br>+Transaction Information<br>++Return Chain|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Return Chain<br>Provides all parties (agents and non-agents)<br>involved in a return transaction.<br>RtrChain|
||||**Type**|TransactionParties7|
|3.30|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Mandatory._<br>_Only one occurrence of ‘Return Reason_<br>_Information’ is allowed._<br>Return Reason Information<br>Provides detailed information on the return<br>reason.<br>RtrRsnInf<br>|
||||**Type**|PaymentReturnReason6|
|3.31|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Originator|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-R002 The Identification of the type of party_<br>_initiating the “R” message_<br>**_(s)_** _Mandatory._<br>_Only ‘Name’ is allowed._<br>_‘Name’ is limited to 70 characters in length._<br>Originator<br>Party that issues the return.<br>Orgtr|
||||**Type**|PartyIdentification135|
|3.32|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Mandatory._<br>Reason<br>Specifies the reason for the return.<br>Rsn<br>|
||||**Type**|ReturnReason5Choice|
||1..1||**XML Tag**|xs:choice|
|3.33|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only "FOCR" is allowed._<br>Code<br>Reason for the return, as published in an external<br>reason code list.<br>Cd<br>ExternalReturnReason1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_FOCR_**|_FollowingCancellationRequest_<br>_Return following a cancellation request_|
|3.34|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Reason<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the return, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 146 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.35|1..1|Payment Return V09<br>+Transaction Information<br>++Return Reason Information<br>+++Additional Information|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|_AT-R072 The specific reference of the Originator_<br>_PSP for the Request for Recall by the Originator._<br>**_s)_** _Mandatory._<br>_Only one occurence starting with “ATR072/”_<br>_followed by the information as per attribute_<br>_description is allowed._<br>Additional Information<br>Further details on the return reason.<br>AddtlInf<br>Max105Text<br>1<br>**..** 105<br>_1_<br>_105_|
|3.36|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference|**_g_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>_An exact copy of all attributes of the received_<br>_DS-02 which is being returned._<br>**_s)_** _Mandatory_<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.37|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>|
|3.38|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**..**<br>Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.39|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the credit transfer._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.40|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>|
|3.41|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|

<!-- page 147 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.42|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.43|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.44|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then ‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.45|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.46|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.47|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.48|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 Name of the Originator Reference_<br>_Party._<br>_AT-P007 Identification code of the Originator_<br>_Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|

<!-- page 148 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.49|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator identification code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.50|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|3.51|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.52|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.53|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.54|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.55|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary identification code._<br>**_(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Type**|Part40Choice|
|3.56|1..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 149 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Positive Response to RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.57|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 Name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 Identification code of the Beneficiary_<br>_Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|3.58|0..1|Payment Return V09<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer_<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.59|0..n|Payment Return V09<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|4.0|0..n|Payment Return V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 150 -->

- **2.11 Request for Status Update on a Request for Recall by the Originator**

### **2.11.1 Use of FI To FI Payment Status Request (pacs.028.001.03)**

This message is sent to the Beneficiary PSP in case the Originator PSP did not receive a response to a Request for Recall by the Originator, where the following applies:

- Index 3.3 ‘Original Instruction Identification’ must be populated with the ‘Cancellation Identification’ (AT-R072) of the related camt.056 transaction information.

In an SCT context, the message caters for a single or group status request.

**Note:** The use case of the message is implied by the ‘Message Name’, ‘pacs.028.001.03’, the ‘Original Message Name Identification’ must begin with camt.056 (the addition of a variant number and version number is optional) and the population of index 3.3 ‘Original Instruction Identification’.

**Note:** Message elements under ‘Original Transaction Reference’ are based on DS-02 attributes _._

<!-- page 151 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Re**|**quest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FIPayment Status Request V03|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FIPayment Status Request V03<br>The<br>FinancialInstitutionToFinancialInstitutionPayme<br>ntStatusRequest message is sent by the debtor<br>agent to the creditor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system.  It is used to request a<br>FIToFIPaymentStatusReport message containing<br>information on the status of a previously sent<br>instruction.<br>FIToFIPmtStsReq<br>FIToFIPaymentStatusRequestV03|
|1.0|1..1|FITo FIPayment Status Request V03<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the status request<br>message.<br>GrpHdr<br>GroupHeader91|
|1.1|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm|
||||**Type**|ISODateTime|
|1.3|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.4|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructed Agent|**yp**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..1|FITo FIPayment Status Request V03<br>+Original Group Information|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>_Only one occurence is allowed._<br>Original Group Information<br>Original group information concerning the group<br>of transactions, to which the status request<br>message refers to.<br>OrgnlGrpInf<br>OriginalGroupInformation27|

<!-- page 152 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Requ**|**est for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.2|1..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Message Name Identification|<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_.._ <br>**_s)_** _Must begin with ‘camt.056’. The addition of a_<br>_variant number and version number is optional_<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|2.3|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Creation Date Time|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|2.4|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Number Of Transactions<br>Number of individual transactions contained in<br>the original message.<br>OrgnlNbOfTxs<br>Max15NumericText|
||||**Pattern**|[0-9]{115}|
|2.5|0..1|FITo FIPayment Status Request V03<br>+Original Group Information<br>++Original Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|,<br>Original Control Sum<br>Total of all individual amounts included in the<br>original message, irrespective of currencies.<br>OrgnlCtrlSum<br>DecimalNumber<br>_17_|
||||**TotalDigits**|18|
|3.0|1..n|FITo FIPayment Status Request V03<br>+Transaction Information|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_s)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transaction,<br>to which the status request message refers.<br>TxInf|
||||**Te**|PamentTransaction113|
|3.1|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Status Request Identification|**yp**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|y<br>**_s)_** _Mandatory._<br>_This ID must be forwarded to the Beneficiary_<br>_PSP (and therefore it is not a point-to-point_<br>_reference)._<br>Status Request Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the status request.<br>Usage: The instructing party is the party sending<br>the request message and not the party that sent<br>the original instruction that is being reported on.<br>StsReqId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.2|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Group Information|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Original Group Information<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|

<!-- page 153 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.3|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory._<br>_Must be populated with the cancellation ID_<br>_(AT-R072) of the related camt.056 'Transaction_<br>_Information'._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.4|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|3.5|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.6|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.7|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Acceptance Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime|
|3.8|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 154 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.9|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructing Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.10|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructed Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.11|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|**_(s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriinalTransactionReference28|
|3.12|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|g<br>_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_|
||||<br>**TotalDigits**<br>**_SEPA Inclusive_**|<br>18<br>_0.01_<br>**..** _999999999.9_|
|3.13|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||**Type**|AmountType4Choice|
|3.14|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the credit_<br>_transfer._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.15|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt|
|3.16|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|

<!-- page 155 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.17|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.18|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>|
||||**Type**|SettlementInstruction7|
|3.19|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 The category purpose of the credit_<br>_transfer._<br>_AT-T001 The identification code of the Scheme._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then ‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.20|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.21|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.22|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance Information sent by the_<br>_Originator to the Beneficiary in the Credit_<br>_Transfer Instruction or AT-T010 The_<br>_unstructured Remittance Information sent by the_<br>_Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|

<!-- page 156 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.23|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||**Type**|Party40Choice|
|3.24|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 The name of the Originator._<br>_AT-P005 The address of the Originator._<br>_AT-P004 The Originator identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.25|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|3.26|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.27|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|3.28|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP_<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|3.29|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Te**|CashAccount38|
|3.30|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|

<!-- page 157 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Req**|**uest for Status Update on a RFRO**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.31|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||**Type**|CashAccount38|
|3.32|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>|
||||**Type**|Party40Choice|
|3.33|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.34|0..n|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData|
||||**Type**|SupplementaryData1|
|4.0|0..n|FITo FIPayment Status Request V03<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 158 -->

### **2.12 Inter-PSP SCT Inquiry Dataset (DS-09) for Claim Non-Receipt**

### **2.12.1 Use of Claim Non-Receipt (camt.027.001.07)**

This message is used to transport the Claim Non-Receipt from the Originator PSP to the Beneficiary PSP, directly or through intermediaries.

The message caters also for Claim Non-Receipt inquiries of SEPA Credit Transfers with Extended Remittance Information (ERI, please refer to section ‘Inter-PSP payment with use of the Extended Remittance Information option’ below) whereby only AT-T010 ‘The unstructured Remittance Information sent by the Originator to the Beneficiary in the SEPA Credit Transfer Instruction’ will be forwarded.

The message caters for a single claim only.

**Note** : Attribute AT-Q001 ‘SCT inquiry reason code’ is implied by the ‘Message Name’, ‘camt.027.001.07’ and the Original Message Name Identification must begin with pacs.008 (the addition of a variant number and version number is optional).

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 159 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Inquiry for Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
|0|1..1|Claim Non Receipt V07|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Claim Non Receipt V07<br>The Claim Non Receipt message is sent by a case<br>creator/case assigner to a case assignee.<br>This message is used to initiate an investigation<br>for missing funds at the creditor (missing credit<br>entry to its account) or at an agent along the<br>processing chain (missing cover for a received<br>payment instruction).<br>ClmNonRct<br>|
||||**Type**|ClaimNonReceiptV07|
|1.0|1..1|Claim Non Receipt V07<br>+Assignment|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.<br>Assgnmt<br>CaseAssignment5|
|1.1|1..1|Claim Non Receipt V07<br>+Assignment<br>++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|Claim Non Receipt V07<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_Instructing Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>Assgnr<br>|
||||**Type**|Party40Choice|
|1.3|1..1|Claim Non Receipt V07<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructed Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>Assgne<br>Party40Choice|
|1.4|1..1|Claim Non Receipt V07<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm|
||||**Type**|ISODateTime|
|2.0|1..1|Claim Non Receipt V07<br>+Case|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Case<br>Identifies the investigation case.<br>Case<br>Case5|

<!-- page 160 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Inquiry for Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|Claim Non Receipt V07<br>+Case<br>++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-Q002 The specific SCT inquiry reference of_<br>_the Participant initiating the SCT inquiry._<br>Identification<br>Uniquely identifies the case.<br>Id<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.2|1..1|Claim Non Receipt V07<br>+Case<br>++Creator|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Limited to 'BICFI' to identify the Originator PSP_<br>_of the original credit transfer._<br>_Only 'Agent' is allowed._<br>Creator<br>Party that created the investigation case.<br>Cretr|
||||**Type**|Party40Choice|
|2.3|0..1|Claim Non Receipt V07<br>+Case<br>++Reopen Case Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Reopen Case Indication<br>Indicates whether or not the case was previously<br>closed and is now re-opened.<br>ReopCaseIndctn<br>|
||||**Type**|YesNoIndicator|
|3.0|1..1|Claim Non Receipt V07<br>+Underlying|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Underlying<br>Identifies the payment instruction for which the<br>Creditor has not received the funds.<br>Usage: In case of a missing cover, it must be the<br>identification of the related payment instruction.<br>In case of a claim non receipt initiated by the<br>debtor, it must be the identification of the<br>instruction.<br>Undrlyg<br>UnderlyingTransaction5Choice|
||1..1||**XML Tag**|xs:choice|
|3.1|1..1|Claim Non Receipt V07<br>+Underlying<br>++Initiation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Initiation<br>Set of elements used to reference the details of<br>the original payment initiation.<br>Initn|
|3.2|1..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank|<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|UnderlyingPaymentInstruction5<br>Interbank<br>Set of elements used to reference the details of<br>the original interbank payment transaction.<br>IntrBk<br>UnderlyingPaymentTransaction4|
|3.3|1..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_e(s)_** _Mandatory._<br>Original Group Information<br>Set of elements used to provide information on<br>the original message.<br>OrgnlGrpInf<br>|
||||**Type**|UnderlyingGroupInformation1|
|3.4|1..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Group Information<br>++++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 161 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Inquiry for Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.5|1..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Group Information<br>++++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Must begin with 'pacs.008'. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.6|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Group Information<br>++++OriginalCreation DateTime|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|3.7|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Group Information<br>++++Original Message Delivery Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Delivery Channel<br>Original channel used for the delivery of the<br>message, to allow the receiver of the request to<br>locate the payment with greater ease.<br>OrgnlMsgDlvryChanl<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.8|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..**35|
||||<br>**_SEPA Length_**|<br>_1_<br>_.._ _35_|
|3.9|1..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.10|1..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.11|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|

<!-- page 162 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Inquiry for Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.12|1..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|<br>_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>**_s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|3.13|1..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the Credit Transfer._<br>Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|3.14|1..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of DS-02 of the_<br>_initially sent pacs.008 to which the claim relates._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|3.15|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.16|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||**Type**|AmountType4Choice|
|3.17|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 163 -->

|**#**|**SEPA**|**Message Element**|**Inter-**|**PSP Inquiry for Claim Non-Receipt**<br>|
|---|---|---|---|---|
||**Mult**|||**SEPA Core Requirements**|
|3.18|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|3.19|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt|
|3.20|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.21|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.22|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category Purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then ‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||**Type**|PaymentTypeInformation27|
|3.23|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++PaymentMethod|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.24|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|

<!-- page 164 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Inquiry for Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.25|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>|
||||**Type**|RemittanceInformation16|
|3.26|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|3.27|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator’s Identification Code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||**Type**|Party40Choice|
|3.28|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|3.29|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.30|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|

<!-- page 165 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Inquiry for Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.31|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.32|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.33|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary Identification Code._<br>**_(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|3.34|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||<br>**Type**|CashAccount38|
|3.35|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due|
||||**XML Tag**<br>**Type**|.<br>UltmtCdtr<br>Party40Choice|
|3.36|0..1|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer_<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.37|1..1|Claim Non Receipt V07<br>+Underlying<br>++Statement Entry|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Statement Entry<br>Reference details on the underlying statement<br>cash entry.<br>StmtNtry<br>UnderlyingStatementEntry3|

<!-- page 166 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-**|**PSP Inquiry for Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.0|0..1|Claim Non Receipt V07<br>+Cover Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Cover Details<br>Provides the cover related information of a claim<br>non receipt investigation. The absence of the<br>cover details means that the message is not a<br>cover related investigation.<br>CoverDtls<br>MissingCover4|
|5.0|0..1|Claim Non Receipt V07<br>+Instruction For Assignee|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-Q003 Additional Information to AT-Q001_<br>_SCT inquiry reason code_<br>Instruction For Assignee<br>Further information related to the processing of<br>the investigation that may need to be acted upon<br>by the assignee.<br>InstrForAssgne<br>|
||||**Type**|InstructionForAssignee1|
|5.1|1..1|Claim Non Receipt V07<br>+Instruction For Assignee<br>++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory._<br>_Only "INQR" is allowed._<br>Code<br>Coded information related to the processing of<br>the investigation instruction, provided by the<br>assigner, and intended for the assignee.<br>Cd<br>ExternalAgentInstruction1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_INQR_**|_InquiryReason_<br>_Additional Information to an inquiry reason must_|
|||||_be provided._|
|5.2|1..1|Claim Non Receipt V07<br>+Instruction For Assignee<br>++Instruction Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory._<br>_The text shall be in a comprehensible language_<br>_to the Scheme Participant receiving the SCT_<br>_inquiry who is obliged to act upon this_<br>_information received._<br>Instruction Information<br>Further information complementing the coded<br>instruction or instruction to the assignee.<br>InstrInf<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|
|6.0|0..n|Claim Non Receipt V07<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 167 -->

### **2.13 Inter-PSP Negative Response to Claim Non-Receipt (DS-10)**

### **2.13.1 Use of Resolution of Investigation (camt.029.001.09)**

This message is used to transmit a negative response to a:

- Claim Non-Receipt message (Claim Non-Receipt, camt.027.001.07);

- Request for Status Update on a Claim Non-Receipt message (FI-to-FI Payment Status Request, pacs.028.001.03, refer to section ‘Request for Status Update on a SCT Inquiry’ below);

where the following apply:

- Index 3.0 ‘Status’: only sub-element ‘Confirmation’ is allowed, populated with “RJNR” (Rejected Claim Non Receipt) only.

- Under index 6.0 ‘Claim Non Receipt Details’, only index 6.2 ‘Rejected’ is allowed, populated with “NOOR” (No Original Transaction Received), “RNPR” (Original Transaction Received but Not Processable), “ARJT” (Already Rejected Transaction), “ARDT” (Already Returned Transaction) or “RR04” (Regulatory Reason).

In the context of a Claim Non-Receipt, the message caters for a single response only.

**Note:** The use case of the message is implied by the ‘Message Name’, ‘camt.029.001.09’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional) and ‘Status’ set to “RJNR” (Rejected Claim Non-Receipt).

**Note:** A negative response implies that a Claim Non-Receipt is rejected by the receiving party. Also, please refer to the description in the message below under the ‘Claim Non-Receipt Details’ block.

<!-- page 168 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Negative Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Resolution Of Investigation V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Resolution Of Investigation V09<br>The ResolutionOfInvestigation message is sent by<br>a case assignee to a case creator/case assigner.<br>This message is used to inform of the resolution<br>of a case, and optionally provides details about.<br>- the corrective action undertaken by the case<br>assignee<br>- information on the return where applicable<br>RsltnOfInvstgtn<br>|
||||**Type**|ResolutionOfInvestigationV09|
|1.0|1..1|Resolution Of Investigation V09<br>+Assignment|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.<br>Assgnmt|
||||**Type**|CaseAssignment5|
|1.1|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructing Party._<br>**_e(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>Assgnr<br>Party40Choice|
|1.3|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructed Party._<br>**_e(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>Assgne<br>Party40Choice|
|1.4|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm|
||||**Type**|ISODateTime|
|2.0|1..1|Resolution Of Investigation V09<br>+Resolved Case|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory_<br>Resolved Case<br>Identifies a resolved case.<br>RslvdCase<br>Case5|

<!-- page 169 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Negative Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-Q002 The specific SCT inquiry reference of_<br>_the Participant initiating the SCT inquiry._<br>Identification<br>Uniquely identifies the case.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Creator|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'Agent' is allowed._<br>_Limited to BICFI to identify the Originator PSP_<br>_of the original credit transfer._<br>Creator<br>Party that created the investigation case.<br>Cretr<br>Party40Choice|
|2.3|0..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Reopen Case Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Reopen Case Indication<br>Indicates whether or not the case was previously<br>closed and is now re-opened.<br>ReopCaseIndctn<br>YesNoIndicator|
|3.0|1..1|Resolution Of Investigation V09<br>+Status|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Ta**|**_e(s)_** _Only 'Confirmation' is allowed._<br>Status<br>Indicates the status of the investigation.<br>St|
||||**g**<br>|s<br>|
||||**Type**<br>|InvestigationStatus5Choice<br>|
||1..1||**XML Tag**|xs:choice|
|3.1|1..1|Resolution Of Investigation V09<br>+Status<br>++Confirmation|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Only "RJNR" is allowed._<br>Confirmation<br>Specifies the status of the investigation, in a<br>coded form.<br>Conf<br>ExternalInvestigationExecutionConfirmation1Co<br>de<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**<br>**_RJNR_**|**_ictions_**<br>_RejectedClaimNonReceipt_<br>_The claim for non-receipt of a payment_<br>_instruction is rejected._|
|3.2|1..n|Resolution Of Investigation V09<br>+Status<br>++Rejected Modification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Rejected Modification<br>Reason for the rejection of a modification<br>request, in a coded form.<br>RjctdMod<br>MdifiiSR1Chi|
|3.3|1..1|Resolution Of Investigation V09<br>+Status<br>++Duplicate Of|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|ocatontatuseasonoce<br>Duplicate Of<br>Indicates a duplicated case.<br>Usage: When present, the case identified in the<br>message must be closed. The case identified as<br>duplicated (in this component) will be pursued.<br>DplctOf|
|3.4|1..1|Resolution Of Investigation V09<br>+Status<br>++Assignment Cancellation Confirmation|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Case5<br>Assignment Cancellation Confirmation<br>Indicates whether the cancellation of the<br>assignment is confirmed or rejected.<br>Usage: If yes, the cancellation of the assignment<br>is confirmed.<br>If no, the cancellation of the assignment is<br>rejected and the investigation process will<br>continue.<br>AssgnmtCxlConf<br>YesNoIndicator|

<!-- page 170 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Negative Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.0|0..n|Resolution Of Investigation V09<br>+Cancellation Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Cancellation Details<br>Specifies the details of the underlying<br>transactions being cancelled.<br>CxlDtls|
|5.0|1..1|Resolution Of Investigation V09<br>+Modification Details|<br>**Type**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|UnderlyingTransaction22<br>**_(s)_** _Mandatory._<br>Modification Details<br>Specifies the details of the underlying transaction<br>being modified.<br>ModDtls<br>PaymentTransaction107|
|5.1|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Modification Status Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory._<br>Modification Status Identification<br>Unique and unambiguous identifier of a<br>modification request status, as assigned by the<br>assigner.<br>Usage: The modification status identification can<br>be used for reconciliation or to link tasks relating<br>to the modification request.<br>ModStsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.2|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies the resolved case.<br>RslvdCase<br>Case5|
|5.3|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|5.4|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.5|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.6|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|5.7|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Payment Information<br>Identification|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Payment Information Identification<br>Unique identification, as assigned by the original<br>sending party, to unambiguously identify the<br>original payment information group.<br>OrgnlPmtInfId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 171 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Negative Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.8|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.9|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original End To End Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|5.10|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_e(s)_** _Mandatory._<br>_This information must be taken from the camt._<br>_027 and is used for allowing the Originator PSP_<br>_to recognise the transaction._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|5.11|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.12|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|5.13|0..n|Resolution Of Investigation V09<br>+Modification Details<br>++Modification Status Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Modification Status Reason Information<br>Provides detailed information on the modification<br>status reason.<br>ModStsRsnInf<br>ModificationStatusReason2|
|5.14|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Related Information<br>Reference of a return or a reversal transaction that<br>is initiated to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|

<!-- page 172 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.15|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|5.16|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|5.17|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr<br>Party40Choice|
|5.18|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne|
||||<br>**Type**|Party40Choice|
|5.19|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_s)_** _Mandatory._<br>_Only Debtor Agent and Creditor Agent must be_<br>_used._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef|
||||**Type**|OriginalTransactionReference28|
|5.20|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|5.21|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||<br>**Type**|AmountType4Choice|
|5.22|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 173 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Negative Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.23|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|5.24|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Requested Execution Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|
|5.25|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>|
|||+++CreditorSchemeIdentification|**Type**|PartyIdentification135|
|5.26|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>|
||||**Type**|SettlementInstruction7|
|5.27|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Payment Type Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PamentTeInformation27|
|5.28|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Payment Method|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|yyp<br>Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|5.29|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|5.30|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf|
||||**Te**|RemittanceInformation16|
|5.31|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Ultimate Debtor|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|5.32|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|5.33|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|

<!-- page 174 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Negative Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.34|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>**_(s)_** _Mandatory._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|5.35|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|5.36|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_(s)_** _Mandatory._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|5.37|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|5.38|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|5.39|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||**Type**|CashAccount38|
|5.40|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>|
||||**Type**|Party40Choice|
|5.41|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Purpose|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|6.0|1..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|_AT-Q004 Non-receipt of the SEPA Credit_<br>_Transfer/non-execution due to regulatory reason._<br>**_(s)_** _Mandatory._<br>Claim Non Receipt Details<br>Specifies the details of the underlying transaction<br>for which a claim non receipt has been initiated.<br>ClmNonRctDtls<br>ClaimNonReceit2Choice|
||1..1||**yp**<br>**XML Tag**|p<br>xs:choice|

<!-- page 175 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Negative Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|6.1|1..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details<br>++Accepted|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Accepted<br>Claim non-receipt is accepted and processed by<br>the agent.<br>Accptd<br>|
|6.2|1..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details<br>++Rejected|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ClaimNonReceipt2<br>Rejected<br>Specifies that the claim non receipt has been<br>rejected and provides the reason for the rejection.<br>Rjctd<br>ClaimNonReceiptRejectReason1Choice|
||1..1||**XML Tag**|xs:choice|
|6.3|1..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details<br>++Rejected<br>+++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Reason for the rejection, in a coded form.<br>Cd<br>ExternalClaimNonReceiptRejection1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|6.4|1..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details<br>++Rejected<br>+++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Reason for the rejection, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|7.0|0..1|Resolution Of Investigation V09<br>+Statement Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Statement Details<br>Details on the underlying statement entry.<br>StmtDtls<br>|
|8.0|0..1|Resolution Of Investigation V09<br>+Correction Transaction|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|StatementResolutionEntry4<br>Correction Transaction<br>References a transaction initiated to fix the case<br>under investigation.<br>CrrctnTx<br>|
|9.0<br>10.0|0..1<br>0..n|Resolution Of Investigation V09<br>+Resolution Related Information<br>Resolution Of Investigation V09<br>+Supplementary Data|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|CorrectiveTransaction4Choice<br>Resolution Related Information<br>Reference to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1<br>Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 176 -->

### **2.14 Inter-PSP Positive Response to Claim Non-Receipt (DS-10)**

### **2.14.1 Use of Resolution of Investigation (camt.029.001.09)**

This message is used to transmit a positive response to a:

- Claim Non-Receipt message (Claim Non-Receipt, camt.027.001.07);

- Request for Status Update on a Claim Non-Receipt message (FI-to-FI Payment Status Request, pacs.028.001.03, refer to section ’Request for Status Update on a SCT Inquiry’ below);

where the following apply:

- Index 3.0 ‘Status’: only sub-element ‘Confirmation’ is allowed, populated with “ACNR” (Accepted Claim Non Receipt) only.

- Under index 6.0 ‘Claim Non Receipt Details’, only index 6.1 ‘Accepted’ and the relevant sub-elements are allowed.

- Under index 9.0 ‘Resolution Related Information’, only 9.8 ‘Charges’ and relevant sub-elements are allowed to accomodate AT-Q007 ‘Fee for handling the SCT Inquiry’.

In the context of a Claim Non-Receipt, the message caters for a single response only.

**Note:** The use case of the message is implied by the ‘Message Name’, ‘camt.029.001.09’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional) and ‘Status’ set to “ACNR”.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

**Note:** A positive response implies that a Claim Non-Receipt is accepted by the receiving party.

**Note:** The payment of the charges is to be effectuated according to the current interPSP practices related to such matters. It is recommended to use the pacs.008 as described for this specific usage as per below section ‘Inter-PSP Fee and/or Compensation Payment’. When paying the charges, the Originator PSP must provide ‘AT-Q002 The specific SCT inquiry reference of the Participant initiating the SCT inquiry’  and ‘AT-Q009 Reference of the Beneficiary Bank for interbank fee and/or compensation payment’ in order to allow the Beneficiary PSP to allocate the payment to the right case. Moreover, the IBAN provided under ‘Resolution Related Information/Charges’ is the one corresponding to AT-Q008 ‘The IBAN of the account to be credited at the Beneficiary PSP’ in the inter-PSP payment message.

<!-- page 177 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Resolution Of Investigation V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Resolution Of Investigation V09<br>The ResolutionOfInvestigation message is sent by<br>a case assignee to a case creator/case assigner.<br>This message is used to inform of the resolution<br>of a case, and optionally provides details about.<br>- the corrective action undertaken by the case<br>assignee<br>- information on the return where applicable<br>RsltnOfInvstgtn<br>|
||||**Type**|ResolutionOfInvestigationV09|
|1.0|1..1|Resolution Of Investigation V09<br>+Assignment|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The Assigner must be the sender of this<br>confirmation and the Assignee must be the<br>receiver.<br>Assgnmt|
||||**Type**|CaseAssignment5|
|1.1|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructing Party._<br>**_e(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>Assgnr<br>Party40Choice|
|1.3|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructed Party._<br>**_e(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>Assgne<br>Party40Choice|
|1.4|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm|
||||**Type**|ISODateTime|
|2.0|1..1|Resolution Of Investigation V09<br>+Resolved Case|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Resolved Case<br>Identifies a resolved case.<br>RslvdCase<br>Case5|

<!-- page 178 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-Q002 The specific SCT inquiry reference of_<br>_the Participant initiating the SCT inquiry._<br>Identification<br>Uniquely identifies the case.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Creator|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'Agent' is allowed._<br>_Limited to 'BICFI' to identify the Originator PSP_<br>_of the original credit transfer._<br>Creator<br>Party that created the investigation case.<br>Cretr<br>Party40Choice|
|2.3|0..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Reopen Case Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Reopen Case Indication<br>Indicates whether or not the case was previously<br>closed and is now re-opened.<br>ReopCaseIndctn|
||||**Type**|YesNoIndicator|
|3.0|1..1|Resolution Of Investigation V09<br>+Status|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Ta**|**_e(s)_** _Only 'Confirmation' is allowed._<br>Status<br>Indicates the status of the investigation.<br>St|
||||**g**<br>|s<br>|
||||**Type**<br>|InvestigationStatus5Choice<br>|
||1..1||**XML Tag**|xs:choice|
|3.1|1..1|Resolution Of Investigation V09<br>+Status<br>++Confirmation|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Only "ACNR" is allowed._<br>Confirmation<br>Specifies the status of the investigation, in a<br>coded form.<br>Conf<br>ExternalInvestigationExecutionConfirmation1Co<br>de<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**<br>**_ACNR_**|**_ictions_**<br>_AcceptedClaimNonReceipt_<br>_The claim for non-receipt of a payment_<br>_instruction is accepted._|
|3.2|1..n|Resolution Of Investigation V09<br>+Status<br>++Rejected Modification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Rejected Modification<br>Reason for the rejection of a modification<br>request, in a coded form.<br>RjctdMod<br>MdifiiSR1Chi|
|3.3|1..1|Resolution Of Investigation V09<br>+Status<br>++Duplicate Of|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|ocatontatuseasonoce<br>Duplicate Of<br>Indicates a duplicated case.<br>Usage: When present, the case identified in the<br>message must be closed. The case identified as<br>duplicated (in this component) will be pursued.<br>DplctOf|
|3.4|1..1|Resolution Of Investigation V09<br>+Status<br>++Assignment Cancellation Confirmation|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Case5<br>Assignment Cancellation Confirmation<br>Indicates whether the cancellation of the<br>assignment is confirmed or rejected.<br>Usage: If yes, the cancellation of the assignment<br>is confirmed.<br>If no, the cancellation of the assignment is<br>rejected and the investigation process will<br>continue.<br>AssgnmtCxlConf<br>YesNoIndicator|

<!-- page 179 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.0|0..n|Resolution Of Investigation V09<br>+Cancellation Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Cancellation Details<br>Specifies the details of the underlying<br>transactions being cancelled.<br>CxlDtls|
|5.0|1..1|Resolution Of Investigation V09<br>+Modification Details|<br>**Type**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|UnderlyingTransaction22<br>**_(s)_** _Mandatory._<br>Modification Details<br>Specifies the details of the underlying transaction<br>being modified.<br>ModDtls<br>PaymentTransaction107|
|5.1|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Modification Status Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-Q009 Reference of the Beneficiary PSP for_<br>_inter-PSP fee and/or compensation payment_<br>**_(s)_** _Mandatory._<br>Modification Status Identification<br>Unique and unambiguous identifier of a<br>modification request status, as assigned by the<br>assigner.<br>Usage: The modification status identification can<br>be used for reconciliation or to link tasks relating<br>to the modification request.<br>ModStsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.2|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies the resolved case.<br>RslvdCase<br>Case5|
|5.3|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|5.4|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.5|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|5.6|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Creation Date Time|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 180 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.7|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Payment Information<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Original Payment Information Identification<br>Unique identification, as assigned by the original<br>sending party, to unambiguously identify the<br>original payment information group.<br>OrgnlPmtInfId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.8|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|5.9|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.10|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.11|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.12|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|5.13|0..n|Resolution Of Investigation V09<br>+Modification Details<br>++Modification Status Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Modification Status Reason Information<br>Provides detailed information on the modification<br>status reason.<br>ModStsRsnInf<br>ModificationStatusReason2|

<!-- page 181 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.14|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Resolution Related Information<br>Reference of a return or a reversal transaction that<br>is initiated to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>|
||||**Type**|ResolutionData1|
|5.15|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|5.16|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|5.17|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr<br>|
||||**Type**|Party40Choice|
|5.18|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne|
||||**Type**|Party40Choice|
|5.19|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of DS-02 of the_<br>_initially sent pacs.008 to which the claim refers._<br>**_(s)_** _Mandatory_<br>_The yellow shaded message elements under_<br>_‘Original Transaction Reference’ must be_<br>_populated with the same value as the message_<br>_elements of the original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|5.20|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 182 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.21|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|5.22|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the Credit Transfer_<br>_in Euro._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|5.23|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>|
|5.24|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>|
|5.25|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|5.26|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|5.27|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category Purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then ‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|5.28|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|

<!-- page 183 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.29|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|5.30|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|5.31|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_le(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Pt40Chi|
|5.32|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor|**ype**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|aryoce<br>_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator’s Identification Code._<br>**_le(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|5.33|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|_AT-D001 The IBAN of the acount of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|5.34|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Agent|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|5.35|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|

<!-- page 184 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.36|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|5.37|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|5.38|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||<br>**Type**|Party40Choice|
|5.39|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|5.40|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|5.41|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|6.0|1..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Claim Non Receipt Details<br>Specifies the details of the underlying transaction<br>for which a claim non receipt has been initiated.<br>ClmNonRctDtls<br>ClaimNonReceipt2Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 185 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|6.1|1..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details<br>++Accepted|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Accepted<br>Claim non-receipt is accepted and processed by<br>the agent.<br>Accptd<br>ClaimNonReceipt2|
|6.2|1..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details<br>++Accepted<br>+++Date Processed|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Date Processed<br>Specifies the date the original payment<br>instruction was processed.<br>DtPrcd<br>ISODate|
|6.3|0..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details<br>++Accepted<br>+++Original Next Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Next Agent<br>Specifies the next party the original payment<br>instruction was sent to.<br>OrgnlNxtAgt<br>BranchAndFinancialInstitutionIdentification6|
|6.4|1..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details<br>++Rejected|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Rejected<br>Specifies that the claim non receipt has been<br>rejected and provides the reason for the rejection.<br>Rjctd<br>|
|7.0|0..1|Resolution Of Investigation V09<br>+Statement Details|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|ClaimNonReceiptRejectReason1Choice<br>Statement Details<br>Details on the underlying statement entry.<br>StmtDtls|
|8.0|0..1|Resolution Of Investigation V09<br>+Correction Transaction|**Type**<br>**ISO Name**<br>**ISO Definition**<br>|StatementResolutionEntry4<br>Correction Transaction<br>References a transaction initiated to fix the case<br>under investigation.<br>|
|9.0|0..1|Resolution Of Investigation V09<br>+Resolution Related Information|**XML Tag**<br>**Type**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|CrrctnTx<br>CorrectiveTransaction4Choice<br>_AT-Q007 Fee for handling the SCT inquiry._<br>**_(s)_** _Only 'Charges' is allowed._<br>Resolution Related Information<br>Reference to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|
|9.1|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++End To End Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35|
|9.2|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Transaction Identification|<br>**_SEPA Length_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|_1_<br>_.._ _35_<br>Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>TxId<br>Max35Text<br><br>|
|9.3|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++UETR|**ISO Length**<br>**_SEPA Length_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|1<br>**..** 35<br>_1_<br>_.._ _35_<br>UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|

<!-- page 186 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|9.4|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>**_ts_**<br>_5_<br>|
|9.5<br>9.6|0..1<br>0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Interbank Settlement Date<br>Resolution Of Investigation V09<br>+Resolution Related Information<br>++Clearing Channel|**TotalDigits**<br>**_SEPA Inclusive_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|18<br>_0_<br>**..**<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate<br>Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl<br>|
|9.7|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML T**|ClearingChannel2Code<br>Compensation<br>Provides the details of the compensation made<br>due to the modification or cancellation of a<br>previous payment.<br>C|
|9.8|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges|**ag**<br>**Type**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ompstn<br>Compensation2<br>**_le(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>_It is the decision of the Beneficiary PSP if it_<br>_wants to charge a fee to the Originator PSP for_<br>_handling the SCT inquiry._<br>Charges<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the payment<br>transaction.<br>Chrgs<br>Charges7|
|9.9|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Amount|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_le(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Amount<br>Transaction charges to be paid by the charge<br>bearer.<br>Amt<br>ActiveOrHistoricCurrencyAndAmount<br>**_ts_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|9.10|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Agent<br>Agent that takes the transaction charges or to<br>which the transaction charges are due.<br>Agt<br>BranchAndFinancialInstitutionIdentification6|
|9.11|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId<br>FinancialInstitutionIdentification18|

<!-- page 187 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positive Response to Claim Non-Receipt**<br>**SEPA Core Requirements**|
|---|---|---|---|
|9.12|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++BICFI|**_SEPA Rulebook_**<br>_AT-C002 The BIC code of the Beneficiary PSP._<br>**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>BICFI<br>**ISO Definition**<br>Code allocated to a financial institution by the<br>ISO 9362 Registration Authority as described in<br>ISO 9362 "Banking - Banking<br>telecommunication messages - Business identifier<br>code (BIC)".<br>**XML Tag**<br>BICFI<br>**Type**<br>BICFIDec2014Identifier<br>**Pattern**<br>[A-Z0-9]{4,4}[A-Z]{2,2}[A-Z0-9]{2,2}([A-<br>Z0-9]{3,3}){0,1}|
|9.13|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Clearing System Member<br>Identification|**ISO Name**<br>Clearing System Member Identification<br>**ISO Definition**<br>Information used to identify a member within a<br>clearing system.<br>**XML Tag**<br>ClrSysMmbId<br>**Type**<br>ClearingSystemMemberIdentification2|
|9.14|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++LEI|**ISO Name**<br>LEI<br>**ISO Definition**<br>Legal entity identifier of the financial institution.<br>**XML Tag**<br>LEI<br>**Type**<br>LEIIdentifier<br>**Pattern**<br>[A-Z0-9]{18,18}[0-9]{2,2}|
|9.15|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Name|**ISO Name**<br>Name<br>**ISO Definition**<br>Name by which an agent is known and which is<br>usually used to identify that agent.<br>**XML Tag**<br>Nm<br>**Type**<br>Max140Text<br>**ISO Length**<br>1<br>**..** 140<br>**_SEPA Length_**<br>_1_<br>_.._ _140_|
|9.16|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Postal Address|**ISO Name**<br>Postal Address<br>**ISO Definition**<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>**XML Tag**<br>PstlAdr<br>**Type**<br>PostalAddress24|
|9.17|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Other|**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Other<br>**ISO Definition**<br>Unique identification of an agent, as assigned by<br>an institution, using an identification scheme.<br>**XML Tag**<br>Othr<br>**Type**<br>GenericFinancialIdentification1|
|9.18|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Identification|**_SEPA Usage Rule(s)_** _Only IBAN is allowed._<br>**ISO Name**<br>Identification<br>**ISO Definition**<br>Unique and unambiguous identification of a<br>person.<br>**XML Tag**<br>Id<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
|9.19|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Scheme Name|**ISO Name**<br>Scheme Name<br>**ISO Definition**<br>Name of the identification scheme.<br>**XML Tag**<br>SchmeNm<br>**Type**<br>FinancialIdentificationSchemeName1Choice|

<!-- page 188 -->

<!-- Start of picture text -->
# SEPA Message Element Inter-PSP Positive Response to Claim Non-Receipt<br>Mult SEPA Core Requirements<br>9.20 0..1 Resolution Of Investigation V09 ISO Name Issuer<br>+Resolution Related Information ISO Definition Entity that assigns the identification.<br>++Charges XML Tag Issr<br>+++Agent Type Max35Text<br>++++Financial Institution Identification ISO Length 1 .. 35<br>+++++Other SEPA Length 1 .. 35<br>++++++Issuer<br>9.21 0..1 Resolution Of Investigation V09 ISO Name Branch Identification<br>+Resolution Related Information ISO Definition Identifies a specific branch of a financial<br>++Charges institution.<br>+++Agent<br>++++Branch Identification Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>XML Tag BrnchId<br>Type BranchData3<br>10.0 0..n Resolution Of Investigation V09 ISO Name Supplementary Data<br>+Supplementary Data ISO Definition Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>XML Tag SplmtryData<br>Type SupplementaryData1<br><!-- End of picture text -->

<!-- page 189 -->

- **2.15 Inter-PSP SCT Inquiry Dataset (DS-09) for Claim for Value Date Correction**

- **2.15.1 Use of Request to Modify Payment (camt.087.001.06)**

This message is used to transport the Claim for Value Date Correction from the Originator PSP to the Beneficiary PSP, directly or through intermediaries.

The message caters for a single claim.

**Note** : Attribute AT-Q001 ‘SCT inquiry reason code’ is implied by the ‘Message Name’, ‘camt.087.001.06’ and the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional).

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

<!-- page 190 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP In**|**quiry for Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
|0|1..1|Request To Modify Payment V06|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Request To Modify Payment V06<br>Scope<br>The RequestToModifyPayment message is sent<br>by a case creator/case assigner to a case assignee.<br>This message is used to request the modification<br>of characteristics of an original payment<br>instruction.<br>ReqToModfyPmt<br>|
||||**Type**|RequestToModifyPaymentV06|
|1.0|1..1|Request To Modify Payment V06<br>+Assignment|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.<br>Assgnmt<br>|
||||**Type**|CaseAssignment5|
|1.1|1..1|Request To Modify Payment V06<br>+Assignment<br>++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Request To Modify Payment V06<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>|_Instructing Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>|
||||**XML Tag**|Assgnr|
||||**Type**|Party40Choice|
|1.3|1..1|Request To Modify Payment V06<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructed Party._<br>**_(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>Assgne<br>Party40Choice|
|1.4|1..1|Request To Modify Payment V06<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm<br>|
||||**Type**|ISODateTime|
|2.0|1..1|Request To Modify Payment V06<br>+Case|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>Case<br>Identifies the investigation case.<br>Case|
||||<br>**T**|C5|
|2.1|1..1|Request To Modify Payment V06<br>+Case<br>++Identification|**ype**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|ase<br>_AT-Q002 The specific SCT inquiry reference of_<br>_the Participant initiating the SCT inquiry._<br>Identification<br>Uniquely identifies the case.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 191 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP I**|**nquiry for Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.2|1..1|Request To Modify Payment V06<br>+Case<br>++Creator|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'Agent' is allowed._<br>_Limited to 'BICFI' to identify the Originator PSP_<br>_of the original credit transfer._<br>Creator<br>Party that created the investigation case.<br>Cretr<br>Party40Choice|
|2.3|0..1|Request To Modify Payment V06<br>+Case<br>++Reopen Case Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Reopen Case Indication<br>Indicates whether or not the case was previously<br>closed and is now re-opened.<br>ReopCaseIndctn<br>YesNoIndicator|
|3.0|1..1<br>|Request To Modify Payment V06<br>+Underlying|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Underlying<br>Identifies the payment transaction to be modified.<br>Undrlyg<br>UnderlyingTransaction5Choice<br>|
||1..1||**XML Tag**|xs:choice|
|3.1|1..1|Request To Modify Payment V06<br>+Underlying<br>++Initiation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Initiation<br>Set of elements used to reference the details of<br>the original payment initiation.<br>Initn|
|3.2|1..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|UnderlyingPaymentInstruction5<br>Interbank<br>Set of elements used to reference the details of<br>the original interbank payment transaction.<br>IntrBk|
||||**Type**|UnderlyingPaymentTransaction4|
|3.3|1..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Original Group Information<br>Set of elements used to provide information on<br>the original message.<br>OrgnlGrpInf<br>UnderlyingGroupInformation1|
|3.4|1..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Group Information<br>++++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.5|1..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Group Information<br>++++Original Message Name Identification|<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.6|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Group Information<br>++++OriginalCreation DateTime|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Date and time at which the original message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|3.7|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Group Information<br>++++Original Message Delivery Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Delivery Channel<br>Original channel used for the delivery of the<br>message, to allow the receiver of the request to<br>locate the payment with greater ease.<br>OrgnlMsgDlvryChanl<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 192 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP I**|**nquiry for Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.8|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.9|1..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_le(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.10|1..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_le(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|3.11|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original UETR|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_.._ <br>Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.12|1..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>**_le(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>**_ts_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 193 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Inq**|**uiry for Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.13|1..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the Credit Transfer._<br>Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|3.14|1..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_An exact copy of all attributes of DS-02 of the_<br>_initially sent pacs.008 to which the claim refers._<br>**_s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>|
||||**Type**|OriginalTransactionReference28|
|3.15|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|3.16|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|3.17|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.18|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>ISODate|
|3.19|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Requested Execution Date|**yp**<br>**ISO Name**<br>**ISO Definition**<br>|Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>|
||||**XML Tag**|ReqdExctnDt|
|3.20|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++CreditorSchemeIdentification|<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|

<!-- page 194 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP In**|**quiry for Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.21|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|3.22|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category Purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then ‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation27|
|3.23|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++PaymentMethod|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.24|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++MandateRelatedInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.25|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI)option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|3.26|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|

<!-- page 195 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP I**|**nquiry for Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.27|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator’s Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.28|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||**Type**|CashAccount38|
|3.29|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.30|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>|
||||**Type**|CashAccount38|
|3.31|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.32|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|3.33|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr|
||||**Te**|Part40Choice|
|3.34|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Creditor Account|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|y<br>_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 196 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP In**|**quiry for Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.35|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>|
||||**Type**|Party40Choice|
|3.36|0..1|Request To Modify Payment V06<br>+Underlying<br>++Interbank<br>+++Original Transaction Reference<br>++++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.37|1..1|Request To Modify Payment V06<br>+Underlying<br>++Statement Entry|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Statement Entry<br>Reference details on the underlying statement<br>cash entry.<br>StmtNtry|
||||**Type**|UnderlyingStatementEntry3|
|4.0|1..1|Request To Modify Payment V06<br>+Modification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'Inter-PSP Settlement Date' is allowed._<br>Modification<br>Identifies the list of modifications requested.<br>Mod<br>RequestedModification8|
|4.1|1..1|Request To Modify Payment V06<br>+Modification<br>++Interbank Settlement Date|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>_Contains the inter-PSP settlement date to be_<br>_applied by the Beneficiary PSP, as a_<br>_consequence:_<br>_- If the 'Interbank Settlement Date' of the initial_<br>_pacs.008 was correct: AT-T051 'Settlement Date_<br>_of the Credit Transfer in Euro' must be provided_<br>_(as part of AT-Q003 'Additional Information to_<br>_AT-Q001 SCT Inquiry reason code' i.e. the_<br>_initially expected settlement date)._<br>_- If the 'Interbank Settlement' Date of the initial_<br>_pacs.008 was incorrect: the new requested_<br>_'Interbank Settlement' Date must be provided._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|

<!-- page 197 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP In**|**quiry for Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.0|0..1|Request To Modify Payment V06<br>+Instruction For Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-Q003 Additional Information to AT-Q001_<br>_SCT inquiry reason code_<br>**_(s)_** _If used to accommodate AT-Q003, the first 20_<br>_characters must refer to the date and time at_<br>_which the Originator PSP received the credit_<br>_transfer instruction from the Originator. Such_<br>_date and time must be expressed in the ISO_<br>_format YYYY-MM-DDThh:mm:ssZ._<br>Instruction For Assignee<br>Further information related to the processing of<br>the investigation that may need to be acted upon<br>by the assignee.<br>InstrForAssgne<br>|
||||**Type**|InstructionForAssignee1|
|5.1|1..1|Request To Modify Payment V06<br>+Instruction For Assignee<br>++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory._<br>_Only "INQR" is allowed._<br>Code<br>Coded information related to the processing of<br>the investigation instruction, provided by the<br>assigner, and intended for the assignee.<br>Cd<br>ExternalAgentInstruction1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_INQR_**|_InquiryReason_<br>_Additional Information to an inquiry reason must_<br>|
|||||_be provided._|
|5.2|1..1|Request To Modify Payment V06<br>+Instruction For Assignee<br>++Instruction Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory._<br>_The text shall be in a comprehensible language_<br>_to the Scheme Participant receiving the SCT_<br>_inquiry who is obliged to act upon this._<br>Instruction Information<br>Further information complementing the coded<br>instruction or instruction to the assignee.<br>InstrInf<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|
|6.0|0..n|Request To Modify Payment V06<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 198 -->

- **2.16 Inter-PSP Negative Response to Claim for Value Date Correction (DS10)**

- **2.16.1 Use of Resolution of Investigation (camt.029.001.09)**

This message is used to transmit a negative response to a:

- Claim for Value Date Correction message (Request To Modify Payment, camt.087.001.06);

- Request for Status Update on a Claim for Value Date Correction message (FIto-FI Payment Status Request, pacs.028.001.03, refer to section ‘Request for Status Update on a SCT Inquiry’ below);

where the following applies:

- Index 3.0 ‘Status’: only sub-element ‘Confirmation’ is allowed, populated with “RJVA” (Rejected Value date Adjustment) or “CVAA” (Correct Value date Already Applied).

In the context of a Claim for Value Date Correction, the message caters for a single response only.

**Note:** The use case of the message is implied by the ‘Message Name’, ‘camt.029.001.09’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional) and ‘Status’ set to either “RJVA” or “CVAA”.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

**Note:** A negative response implies that a Claim for Value Date Correction is rejected by the receiving party.

<!-- page 199 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Negative Response to Claim for Value Date**<br>**Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Resolution Of Investigation V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Of Investigation V09<br>The ResolutionOfInvestigation message is sent by<br>a case assignee to a case creator/case assigner.<br>This message is used to inform of the resolution<br>of a case, and optionally provides details about.<br>- the corrective action undertaken by the case<br>assignee<br>- information on the return where applicable<br>RsltnOfInvstgtn<br>ResolutionOfInvestigationV09|
|1.0|1..1|Resolution Of Investigation V09<br>+Assignment|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.<br>Assgnmt|
||||**Type**|CaseAssignment5|
|1.1|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_Instructing Party._<br>**_e(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>Assgnr|
||||**Type**|Party40Choice|
|1.3|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_Instructed Party._<br>**_e(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>Assgne<br>|
||||**Type**|Party40Choice|
|1.4|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm|
||||**Type**|ISODateTime|
|2.0|1..1|Resolution Of Investigation V09<br>+Resolved Case|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Resolved Case<br>Identifies a resolved case.<br>RslvdCase<br>Case5|

<!-- page 200 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to Claim for Value Date**<br>**Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-Q002 The specific SCT inquiry reference of_<br>_the Participant initiating the SCT inquiry._<br>Identification<br>Uniquely identifies the case.<br>Id<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.2|1..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Creator|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_e(s)_** _Only 'Agent' is allowed._<br>_Limited to 'BICFI' to identify the Originator PSP_<br>_of the original credit transfer._<br>Creator<br>Party that created the investigation case.<br>Cretr<br>|
||||**Type**|Party40Choice|
|2.3|0..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Reopen Case Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Reopen Case Indication<br>Indicates whether or not the case was previously<br>closed and is now re-opened.<br>ReopCaseIndctn<br>|
||||**Type**|YesNoIndicator|
|3.0|1..1|Resolution Of Investigation V09<br>+Status|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only 'Confirmation' is allowed._<br>Status<br>Indicates the status of the investigation.<br>Sts<br>InvestigationStatus5Choice|
||1..1||**XML Tag**|xs:choice|
|3.1|1..1|Resolution Of Investigation V09<br>+Status<br>++Confirmation|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Only "CVAA" or "RJVA" are allowed._<br>Confirmation<br>Specifies the status of the investigation, in a<br>coded form.<br>Conf<br>ExternalInvestigationExecutionConfirmation1Co<br>|
||||**ISO Length**<br>**_SEPA Length_**|de<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_CVAA_**|_CorrectValueDateAlreadyApplied_<br>_The original value date was correct._|
||||**_RJVA_**|_RejectedValueDateAdjustment_<br>_The claim for value date correction is rejected._|
|3.2|1..n|Resolution Of Investigation V09<br>+Status<br>++Rejected Modification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Rejected Modification<br>Reason for the rejection of a modification<br>request, in a coded form.<br>RjctdMod|
|3.3|1..1|Resolution Of Investigation V09<br>+Status<br>++Duplicate Of|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ModificationStatusReason1Choice<br>Duplicate Of<br>Indicates a duplicated case.<br>Usage: When present, the case identified in the<br>message must be closed. The case identified as<br>duplicated (in this component) will be pursued.<br>DplctOf<br>Case5|

<!-- page 201 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to Claim for Value Date**<br>**Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.4|1..1|Resolution Of Investigation V09<br>+Status<br>++Assignment Cancellation Confirmation|**ISO Name**<br>**ISO Definition**|Assignment Cancellation Confirmation<br>Indicates whether the cancellation of the<br>assignment is confirmed or rejected.<br>Usage: If yes, the cancellation of the assignment<br>i fid|
|||||s conrme.<br>If no, the cancellation of the assignment is<br>rejected and the investigation process will|
|4.0|0..n|Resolution Of Investigation V09<br>+Cancellation Details|**XML Tag**<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|continue.<br>AssgnmtCxlConf<br>YesNoIndicator<br>Cancellation Details<br>Specifies the details of the underlying<br>transactions being cancelled.<br>CxlDtls<br>UnderlyingTransaction22|
|5.0|1..1|Resolution Of Investigation V09<br>+Modification Details|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Modification Details<br>Specifies the details of the underlying transaction<br>being modified.<br>ModDtls<br>PaymentTransaction107|
|5.1|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Modification Status Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Mandatory._<br>Modification Status Identification<br>Unique and unambiguous identifier of a<br>modification request status, as assigned by the<br>assigner.<br>Usage: The modification status identification can<br>be used for reconciliation or to link tasks relating<br>to the modification request.<br>ModStsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.2|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies the resolved case.<br>RslvdCase<br>Case5|
|5.3|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|5.4|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.5|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 202 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to Claim for Value Date**<br>**Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.6|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|
|5.7|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Payment Information<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Original Payment Information Identification<br>Unique identification, as assigned by the original<br>sending party, to unambiguously identify the<br>original payment information group.<br>OrgnlPmtInfId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|5.8|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.9|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Lenth_**|_1_<br>_35_|
|5.10|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Identification|**_g_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.11|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.12|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|

<!-- page 203 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to Claim for Value Date**<br>**Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.13|0..n|Resolution Of Investigation V09<br>+Modification Details<br>++Modification Status Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Modification Status Reason Information<br>Provides detailed information on the modification<br>status reason.<br>ModStsRsnInf<br>ModificationStatusReason2|
|5.14|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Resolution Related Information<br>Reference of a return or a reversal transaction that<br>is initiated to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf|
||||**Type**|ResolutionData1|
|5.15|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|5.16|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|5.17|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr<br>Party40Choice|
|5.18|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne<br>|
||||**Type**|Party40Choice|
|5.19|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of DS-02 of the_<br>_initially sent pacs.008 to which the claim refers._<br>_The yellow shaded message elements under_<br>_‘Original Transaction Reference’ must be_<br>_populated with the same value as the message_<br>_elements of the original instruction._<br>**_(s)_** _Mandatory._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|

<!-- page 204 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to Claim for Value Date**<br>**Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.20|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|5.21|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|5.22|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the Credit Transfer_<br>_in Euro_<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|5.23|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt<br>|
|5.24|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt|
|5.25|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|5.26|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|

<!-- page 205 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to Claim for Value Date**<br>**Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.27|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category Purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then ‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|5.28|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|5.29|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|5.30|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|
|5.31|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|5.32|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator’s Identification Code._<br>**_(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|

<!-- page 206 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Negative Response to Claim for Value Date**<br>**Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.33|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>|
||||**Type**|CashAccount38|
|5.34|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|5.35|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>|
||||**Type**|CashAccount38|
|5.36|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|5.37|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|5.38|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|5.39|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|

<!-- page 207 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP N**|**egative Response to Claim for Value Date**<br>**Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.40|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|5.41|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>|
||||**Type**|Purpose2Choice|
|6.0|0..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Claim Non Receipt Details<br>Specifies the details of the underlying transaction<br>for which a claim non receipt has been initiated.<br>ClmNonRctDtls<br>ClaimNonReceipt2Choice|
|7.0|0..1|Resolution Of Investigation V09<br>+Statement Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Statement Details<br>Details on the underlying statement entry.<br>StmtDtls<br>|
||||**Type**|StatementResolutionEntry4|
|8.0|0..1|Resolution Of Investigation V09<br>+Correction Transaction|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Correction Transaction<br>References a transaction initiated to fix the case<br>under investigation.<br>CrrctnTx|
||||**Type**|CorrectiveTransaction4Choice|
|9.0|0..1|Resolution Of Investigation V09<br>+Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Related Information<br>Reference to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|
|10.0|0..n|Resolution Of Investigation V09<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 208 -->

- **2.17 Inter-PSP Positive Response to Claim for Value Date Correction (DS10) with request for inter-PSP fee and/or interest compensation**

- **2.17.1 Use of Resolution of Investigation (camt.029.001.09)**

This message is used to transmit a positive response to a:

- Claim for Value Date Correction message (Request To Modify Payment, camt.087.001.06);

- Request for Status Update on a Claim for Value Date Correction message (FIto-FI Payment Status Request, pacs.028.001.03, refer to section ‘Request for Status Update on a SCT Inquiry’  below);

by requesting payment of inter-PSP fee and/or interest compensation before applying the value date correction (as per Rulebook requirement ‘the Beneficiary PSP has the right to receive interest compensation and/or a fee from the Originator PSP’), where the following apply:

- Index 3.0 ‘Status’: only sub-element ‘Confirmation’ is allowed, populated with “ACVA” (Accepted Value Date Adjustment) only.

- Under index 9.0 ‘Resolution Related Information’, only following elements are allowed:

   - Index 9.5 ‘Interbank Settlement Date’ to accomodate AT-Q005 ‘New value date of the credit transfer based on the new settlement date’;

   - Index 9.7 ‘Compensation’ and relevant sub-elements to accomodate ATQ006 ‘The interest compensation recovered by the Beneficiary PSP from the Originator PSP’;

   - Index 9.22 ‘Compensation/Reason’, only “VADA” (Value Date Adjustment) is allowed;

   - Index 9.23 ‘Charges’ and relevant sub-elements to accomodate AT-Q007 ‘Fee for handling the SCT Inquiry’.

In the context of a Claim for Value Date Correction, the message caters for a single response only.

**Note:** The use case of the message is implied by the ‘Message Name’, ‘camt.029.001.09’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional) and ‘Status’ set to “ACVA”.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

**Important note** : When payment of inter-PSP fee and/or interest compensation is requested by the Beneficiary PSP, the value date adjustment will be applied by the Beneficiary PSP only after its payment.

After having taken notice of the payment of the inter-PSP fee and/or interest compensation, **the Beneficiary PSP will send a confirmation message to the Originator PSP** in order to confirm the application of the value date adjustment, please refer to the section ‘Inter-PSP Confirmed Positive Response to Claim for Value Date Correction’ below.

<!-- page 209 -->

If compensation and/or charges are claimed in the present response then no compensation and/or charges can be claimed in the Confirmed Positive Response (see section 2.18.1).

The payment of the inter-PSP fee and/or interest compensation is to be effectuated according to the current inter-PSP practices related to such matters. It is recommended* to use the DS-11 pacs.008 (i.e. at least the DS-11 ‘Credit Transfer Transaction Information’ block in case of a DS-02/DS-11 mix) as described for this specific usage as per below section ‘Inter-PSP Fee and/or Compensation Payment’. When paying the inter-PSP fee and/or interest compensation, the Originator PSP must provide ‘AT-Q002 The specific SCT inquiry reference of the Participant initiating the SCT inquiry’ and ‘AT-Q009 Reference of the Beneficiary PSP for inter-PSP fee and/or compensation payment’ to allocate the payment to the right case. Moreover, the IBAN provided under ‘Resolution Related Information/Compensation’ or ‘Resolution Related Information/Charges’ is the one corresponding to AT-Q008 ‘The IBAN of the account to be credited at the Beneficiary PSP’ in the inter-PSP payment message.

The rulebook stipulates that “The Beneficiary PSP must provide a Response-to-SCTinquiry message about the concerned SCT inquiry within 10 Banking Business Days after it has received the SCT inquiry message” (for further information please see section 4.4.2 of the SCT Rulebook).

In case of a first positive response (camt.029) requesting payment of an inter-PSP fee and/or interest compensation and followed by a second one to confirm, please note that the above timeframe only applies to the first response, which reflects the position of the Beneficiary PSP. This in view of the fact that the aim of the SCT inquiry is to get information about the concrete fate of the original SCT transaction, i.e. has the Beneficiary PSP applied the correct value date.  The payment of the interPSP fee and/or interest compensation and consequently the confirmed positive response are not included in this timeframe. However, these should be done as soon as possible to reduce further friction for the Originator and the Beneficiary.

* Clarification of the word “recommended”:

SCT scheme participants may agree (e.g. on a bilateral or community/country basis) to use another practice outside the SCT scheme to settle such payments. But to ensure a minimal standard at SEPA level, all scheme participants must implement the DS-11 pacs.008 message (i.e. at least the DS-11 ‘Credit Transfer Transaction Information’ block in case of a DS-02/DS-11 mix) as described in section 2.19 of the SCT IGs.

<!-- page 210 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positive Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|
|||Document|**XML Tag**<br>Document<br>**Type**<br>Document|
||1..1|Resolution Of Investigation V09|**ISO Name**<br>Resolution Of Investigation V09<br>**ISO Definition**<br>The ResolutionOfInvestigation message is sent by<br>a case assignee to a case creator/case assigner.<br>This message is used to inform of the resolution<br>of a case, and optionally provides details about.<br>- the corrective action undertaken by the case<br>assignee<br>- information on the return where applicable<br>**XML Tag**<br>RsltnOfInvstgtn<br>**Type**<br>ResolutionOfInvestigationV09|
|1.0|1..1|Resolution Of Investigation V09<br>+Assignment|**ISO Name**<br>Assignment<br>**ISO Definition**<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The Assigner must be the sender of this<br>confirmation and the Assignee must be the<br>receiver.<br>**XML Tag**<br>Assgnmt|
||||**Type**<br>CaseAssignment5|
|1.1|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Identification|**ISO Name**<br>Identification<br>**ISO Definition**<br>Uniquely identifies the case assignment.<br>**XML Tag**<br>Id<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35|
||||<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
|1.2|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>_Instructing Party._<br>**_SEPA Usage Rule(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Assigner<br>**ISO Definition**<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>**XML Tag**<br>Assgnr<br><br>|
||||**Type**<br>Party40Choice|
|1.3|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>_Instructed Party._<br>**_SEPA Usage Rule(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Assignee<br>**ISO Definition**<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>**XML Tag**<br>Assgne<br>**Type**<br>Party40Choice|
|1.4|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>Creation Date Time<br>**ISO Definition**<br>Date and time at which the assignment was<br>created.<br>**XML Tag**<br>CreDtTm|
||||**Type**<br>ISODateTime|
|2.0|1..1|Resolution Of Investigation V09<br>+Resolved Case|**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Resolved Case<br>**ISO Definition**<br>Identifies a resolved case.<br>**XML Tag**<br>RslvdCase<br>**Type**<br>Case5|

<!-- page 211 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positiv**|**e Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-Q002 The specific SCT inquiry reference of_<br>_the Participant initiating the SCT inquiry._<br>Identification<br>Uniquely identifies the case.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.2|1..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Creator|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Only 'Agent' is allowed._<br>_Limited to 'BICFI' to identify the Originator PSP_<br>_of the original credit transfer._<br>Creator<br>Party that created the investigation case.<br>Cretr<br>|
||||**Type**|Party40Choice|
|2.3|0..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Reopen Case Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Reopen Case Indication<br>Indicates whether or not the case was previously<br>closed and is now re-opened.<br>ReopCaseIndctn<br>YesNoIndicator|
|3.0|1..1|Resolution Of Investigation V09<br>+Status|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only 'Confirmation' is allowed._<br>Status<br>Indicates the status of the investigation.<br>Sts|
||||<br>**Type**|InvestigationStatus5Choice|
||1..1||**XML Tag**|xs:choice|
|3.1|1..1|Resolution Of Investigation V09<br>+Status<br>++Confirmation|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only "ACVA" is allowed._<br>Confirmation<br>Specifies the status of the investigation, in a<br>coded form.<br>Conf<br>ExternalInvestigationExecutionConfirmation1Co<br>de<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_ACVA_**|_AcceptedValueDateAdjustment_<br>|
|||||_The claim for value date correction is accepted._|
|3.2|1..n|Resolution Of Investigation V09<br>+Status<br>++Rejected Modification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Rejected Modification<br>Reason for the rejection of a modification<br>request, in a coded form.<br>RjctdMod<br>|
|3.3<br>3.4|1..1<br>1..1|Resolution Of Investigation V09<br>+Status<br>++Duplicate Of<br>Resolution Of Investigation V09<br>+Status<br>++Assignment Cancellation Confirmation|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ModificationStatusReason1Choice<br>Duplicate Of<br>Indicates a duplicated case.<br>Usage: When present, the case identified in the<br>message must be closed. The case identified as<br>duplicated (in this component) will be pursued.<br>DplctOf<br>Case5<br>Assignment Cancellation Confirmation<br>Indicates whether the cancellation of the<br>assignment is confirmed or rejected.<br>Usage: If yes, the cancellation of the assignment<br>is confirmed.<br>If no, the cancellation of the assignment is<br>rejected and the investigation process will<br>continue.<br>AssgnmtCxlConf<br>YesNoIndicator|

<!-- page 212 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positiv**|**e Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.0|0..n|Resolution Of Investigation V09<br>+Cancellation Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Cancellation Details<br>Specifies the details of the underlying<br>transactions being cancelled.<br>CxlDtls<br>UnderlyingTransaction22|
|5.0|1..1|Resolution Of Investigation V09<br>+Modification Details|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Modification Details<br>Specifies the details of the underlying transaction<br>being modified.<br>ModDtls<br>PaymentTransaction107|
|5.1|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Modification Status Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-Q009 Reference of the Beneficiary PSP for_<br>_inter-PSP fee and/or compensation payment_<br>**_(s)_** _Mandatory._<br>Modification Status Identification<br>Unique and unambiguous identifier of a<br>modification request status, as assigned by the<br>assigner.<br>Usage: The modification status identification can<br>be used for reconciliation or to link tasks relating<br>to the modification request.<br>ModStsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.2|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies the resolved case.<br>RslvdCase<br>Case5|
|5.3|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|5.4|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|5.5|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Lenth_**|_1_<br>_35_|
|5.6|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Creation Date Time|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 213 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positiv**|**e Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.7|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Payment Information<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Original Payment Information Identification<br>Unique identification, as assigned by the original<br>sending party, to unambiguously identify the<br>original payment information group.<br>OrgnlPmtInfId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.8|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|5.9|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.10|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|5.11|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.12|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|5.13|0..n|Resolution Of Investigation V09<br>+Modification Details<br>++Modification Status Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Modification Status Reason Information<br>Provides detailed information on the modification<br>status reason.<br>ModStsRsnInf<br>ModificationStatusReason2|

<!-- page 214 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positive**|**Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.14|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Resolution Related Information<br>Reference of a return or a reversal transaction that<br>is initiated to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|
|5.15|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18|
||||**_SEPA Inclusive_**|_0_<br>**..**|
|5.16|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>|
||||**Type**|ISODate|
|5.17|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr<br>|
||||**Type**|Party40Choice|
|5.18|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne<br>Party40Choice|
|5.19|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_s)_** _Mandatory._<br>_The yellow shaded message elements under_<br>_‘Original Transaction Reference’ must be_<br>_populated with the same value as the message_<br>_elements of the original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef|
||||**Type**|OriginalTransactionReference28|
|5.20|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 215 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positiv**|**e Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.21|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|5.22|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the Credit Transfer_<br>_in Euro._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|5.23|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt|
|5.24|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>|
|5.25|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|5.26|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|5.27|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category Purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then ‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|5.28|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|

<!-- page 216 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positi**|**ve Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.29|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|<br>Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|5.30|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Remittance Information|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf|
||||**Type**|RemittanceInformation16|
|5.31|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_le(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|5.32|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator’s Identification Code._<br>**_le(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||**Type**|Party40Choice|
|5.33|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||<br>**Te**|CashAccount38|
|5.34|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Agent|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt|
||||<br>**T**|BhAdFiilIiiIdifii6|
|5.35|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|rancnnancansttutonentcaton<br>Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|

<!-- page 217 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positi**|**ve Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.36|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|5.37|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|5.38|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|5.39|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|5.40|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|5.41|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|6.0|0..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Claim Non Receipt Details<br>Specifies the details of the underlying transaction<br>for which a claim non receipt has been initiated.<br>ClmNonRctDtls<br>ClaimNonReceipt2Choice|

<!-- page 218 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Posit**|**ive Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|7.0|0..1|Resolution Of Investigation V09<br>+Statement Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Statement Details<br>Details on the underlying statement entry.<br>StmtDtls|
|8.0|0..1|Resolution Of Investigation V09<br>+Correction Transaction|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|StatementResolutionEntry4<br>Correction Transaction<br>References a transaction initiated to fix the case<br>under investigation.<br>CrrctnTx|
|9.0|1..1|Resolution Of Investigation V09<br>+Resolution Related Information|<br>**Type**<br>**_SEPA Usage R_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|CorrectiveTransaction4Choice<br>**_ule(s)_** _Mandatory_<br>Resolution Related Information<br>Reference to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|
|9.1<br>9.2<br>9.3|0..1<br>0..1<br>0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++End To End Identification<br>Resolution Of Investigation V09<br>+Resolution Related Information<br>++Transaction Identification<br>Resolution Of Investigation V09<br>+Resolution Related Information<br>++UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_<br>Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>TxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_<br>UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-|
|9.4|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDi_**|f0-9]{3}-[a-f0-9]{12}<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>**_its_**<br>_5_|
|9.5|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Interbank Settlement Date|<br>**TotalDigits**<br>**_SEPA Inclusive_**<br>**_SEPA Ruleboo_**<br>**_SEPA Usage R_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br><br>18<br><br>_0_<br>**..**<br>**_k_**<br>_AT-Q005 New value date of the credit transfer_<br>_based on the new settlement date._<br>**_ule(s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|9.6|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl<br>ClearingChannel2Code|

<!-- page 219 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positi**|**ve Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|9.7|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>_AT-Q006 The interest compensation recovered by_<br>_the Beneficiary PSP from the Originator PSP._<br>Compensation<br>Provides the details of the compensation made<br>due to the modification or cancellation of a<br>previous payment.<br>Compstn<br>Compensation2|
|9.8|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Amount|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**<br>|**_le(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Amount<br>Amount of money to be paid in compensation.<br>Amt<br>ActiveCurrencyAndAmount<br>**_ts_**<br>_2_<br>18<br><br>|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|9.9|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Debtor Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**|**_le(s)_** _AT-D002 The BIC code of the Originator PSP._<br>_Only 'BICFI' is allowed._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.|
||||**XML Tag**|Usage: The debtor agent is the payer of the<br>compensation amount.<br>DbtrAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|9.10|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>Usage: The creditor agent is the payee of the<br>compensation amount.<br>CdtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|9.11|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId|
||||<br>**Type**|FinancialInstitutionIdentification18|
|9.12|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++BICFI|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_le(s)_** _Mandatory._<br>BICFI<br>Code allocated to a financial institution by the<br>ISO 9362 Registration Authority as described in<br>ISO 9362 "Banking - Banking<br>telecommunication messages - Business identifier<br>code (BIC)".<br>BICFI<br>BICFIDec2014Identifier<br>[A-Z0-9]{4,4}[A-Z]{2,2}[A-Z0-9]{2,2}([A-<br>Z0-9]{3,3}){0,1}|

<!-- page 220 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Posit**|**ive Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|9.13|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Clearing System Member<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System Member Identification<br>Information used to identify a member within a<br>clearing system.<br>ClrSysMmbId<br>ClearingSystemMemberIdentification2|
|9.14|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++LEI|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|LEI<br>Legal entity identifier of the financial institution.<br>LEI<br>LEIIdentifier<br>[A-Z0-9]{18,18}[0-9]{2,2}|
|9.15|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name by which an agent is known and which is<br>usually used to identify that agent.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_140_|
|9.16|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Postal Address|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|9.17|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Mandatory._<br>Other<br>Unique identification of an agent, as assigned by<br>an institution, using an identification scheme.<br>Othr|
|||+++++Other|**Type**|GenericFinancialIdentification1|
|9.18|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification of a<br>person.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|9.19|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Scheme Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Scheme Name<br>Name of the identification scheme.<br>SchmeNm<br>FinancialIdentificationSchemeName1Choice|
|9.20|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Issuer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Issuer<br>Entity that assigns the identification.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 221 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Positi**|**ve Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|9.21|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Branch Identification|**ISO Name**<br>**ISO Definition**|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>idtifiti  t bh ll|
|||||encaon up o ranc eve.<br>|
|9.22|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Reason|**XML Tag**<br>**Type**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|BrnchId<br>BranchData3<br>**_e(s)_** _Only 'Code' is allowed._<br>_Only "VADA" (Compensation requested for value_<br>_date correction) is allowed._<br>Reason<br>Reason for the payment compensation.<br>Rsn<br>CompensationReason1Choice|
|9.23|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-Q007 Fee for handling the SCT inquiry._<br>**_e(s)_** _Only one occurence is allowed._<br>Charges<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the payment<br>transaction.<br>Chrgs<br>Charges7|
|9.24|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Amount|**_SEPA Usage Rul_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**|**_e(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Amount<br>Transaction charges to be paid by the charge<br>bearer.<br>Amt<br>ActiveOrHistoricCurrencyAndAmount<br>**_ts_**<br>_2_<br>18|
||||**_SEPA Inclusive_**|_0.01_<br>**..** _999999999.99_|
|9.25|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Agent<br>Agent that takes the transaction charges or to<br>which the transaction charges are due.<br>Agt<br>BranchAndFinancialInstitutionIdentification6|
|9.26|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification|**yp**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Tpe**|Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId<br>FinancialInstitutionIdentification18|
|9.27|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++BICFI|**y**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_e(s)_** _Mandatory._<br>BICFI<br>Code allocated to a financial institution by the<br>ISO 9362 Registration Authority as described in<br>ISO 9362 "Banking - Banking<br>telecommunication messages - Business identifier<br>code (BIC)".<br>BICFI<br>BICFIDec2014Identifier<br>[A-Z0-9]{4,4}[A-Z]{2,2}[A-Z0-9]{2,2}([A-<br>Z0-9]{3,3}){0,1}|

<!-- page 222 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Posit**|**ive Response to Claim for Value Date Correction**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|9.28|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Clearing System Member<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System Member Identification<br>Information used to identify a member within a<br>clearing system.<br>ClrSysMmbId<br>ClearingSystemMemberIdentification2|
|9.29|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++LEI|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|LEI<br>Legal entity identifier of the financial institution.<br>LEI<br>LEIIdentifier<br>[A-Z0-9]{18,18}[0-9]{2,2}|
|9.30|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name by which an agent is known and which is<br>usually used to identify that agent.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_..140_|
|9.31|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Postal Address|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|9.32|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Mandatory._<br>Other<br>Unique identification of an agent, as assigned by<br>an institution, using an identification scheme.<br>Othr|
|||+++++Other|**Type**|GenericFinancialIdentification1|
|9.33|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification of a<br>person.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|9.34|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Scheme Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Scheme Name<br>Name of the identification scheme.<br>SchmeNm<br>FinancialIdentificationSchemeName1Choice|
|9.35|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Issuer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Issuer<br>Entity that assigns the identification.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 223 -->

<!-- Start of picture text -->
# SEPA Message Element Inter-PSP Positive Response to Claim for Value Date Correction<br>Mult SEPA Core Requirements<br>9.36 0..1 Resolution Of Investigation V09 ISO Name Branch Identification<br>+Resolution Related Information ISO Definition Identifies a specific branch of a financial<br>++Charges institution.<br>+++Agent<br>++++Branch Identification Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>XML Tag BrnchId<br>Type BranchData3<br>10.0 0..n Resolution Of Investigation V09 ISO Name Supplementary Data<br>+Supplementary Data ISO Definition Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>XML Tag SplmtryData<br>Type SupplementaryData1<br><!-- End of picture text -->

<!-- page 224 -->

- **2.18 Inter-PSP Confirmed Positive Response to Claim for Value Date Correction (DS-10)**

- **2.18.1 Use of Resolution of Investigation (camt.029.001.09)**

This message is used to send a confirmed positive response to a:

- Claim for Value Date Correction message (Request To Modify Payment, camt.087.001.06);

- Request for Status Update on a Claim for Value Date Correction message (FIto-FI Payment Status Request, pacs.028.001.03, refer to section ‘Request for Status Update on a SCT Inquiry’ below);

### for which either

- Neither an inter-PSP fee nor interest compensation is requested by the Beneficiary PSP, or

- An inter-PSP fee and/or interest compensation has already been received by the Beneficiary PSP following an “ACVA” (Accepted Value Date Adjustment) positive response (refer to former section ‘Inter-PSP Positive Response to Claim for Value Date Correction (DS-10) with request for interest compensation’), or

- Interest compensation cannot be requested because the calculation results in a negative amount but the Beneficiary PSP asks for charges to be paid after the already applied value date correction, or

- The Beneficiary PSP asks for inter-PSP fee and/or interest compensation to be paid after the already applied value date correction,

### where the following apply:

- Index 3.0 ‘Status’: only sub-element ‘Confirmation’ is allowed, populated with “MODI” (Modified As Per Request) only.

- Under index 9.0 ‘Resolution Related Information’, only following elements are allowed:

   - Index 9.5 ‘Interbank Settlement Date’ to accomodate AT-Q005 ‘New value date of the credit transfer based on the new settlement date’;

   - If inter-PSP fee and/or interest compensation is to be paid **after application of the value date correction** , then the following must be used:

      - Index 9.7 ‘Compensation’ and relevant sub-elements to accommodate AT-Q006 ‘The interest compensation recovered by the Beneficiary PSP from the Originator PSP’

      - Index 9.22 ‘Compensation/Reason’, only “VADA” (Value Date Adjustment)

      - Index 9.25 ‘Charges’ and relevant sub-elements to accomodate AT-Q007 ‘Fee for handling the SCT Inquiry’

In the context of a Claim for Value Date Correction, the message caters for a single response only.

<!-- page 225 -->

**Note:** The use case of the message is implied by the ‘Message Name’, ‘camt.029.001.09’, the ‘Original Message Name Identification’ must begin with pacs.008 (the addition of a variant number and version number is optional) and ‘Status’ set to “MODI”.

**Note** : Message elements under ‘Original Transaction Reference’ sequence are based on DS-02 attributes.

### **Important Note:**

If compensation and/or charges are claimed in the Positive Response (see section 2.17) then no compensation and/or charges can be claimed in the present response message.

The payment of the inter-PSP fee and/or interest compensation is to be effectuated according to the current inter-PSP practices related to such matters. It is recommended* to use the DS-11 pacs.008 (i.e. at least the DS-11 ‘Credit Transfer Transaction Information’ block in case of a DS-02/DS-11 mix) as described for this specific usage as per below section ‘Inter-PSP Fee and/or Compensation Payment’. When paying the interest compensation and, if applicable charges, the Originator PSP must provide AT-Q002 ‘The specific SCT inquiry reference of the Participant initiating the SCT inquiry’ and AT-Q009 ‘Reference of the Beneficiary PSP for inter-PSP fee and/or compensation payment’ in order to allow the Beneficiary PSP to allocate the payment to the right case. Moreover, the IBAN provided under ‘Resolution Related Information/Compensation’ or ‘Resolution Related Information/Charges’ is the one corresponding to AT-Q008 ‘The IBAN of the account to be credited at the Beneficiary PSP’ in the inter-PSP payment message.

The rulebook stipulates that “The Beneficiary PSP must provide a response-to-SCTinquiry message about the concerned SCT inquiry within 10 Banking Business Days after it has received the SCT inquiry message” (for further information please see section 4.4.2 of the SCT Rulebook).

In case of a first positive response (camt.029) requesting payment of an inter-PSP fee and/or interest compensation and followed by a second one to confirm, please note that the above timeframe only applies to the first response, which reflects the position of the Beneficiary PSP. This in view of the fact that the aim of the SCT inquiry is to get information about the concrete fate of the original SCT transaction, i.e. has the Beneficiary PSP applied the correct value date.  The payment of the interPSP fee and/or interest compensation and consequently the confirmed positive response are not included in this timeframe. However, these should be done as soon as possible to reduce further friction for the Originator and the Beneficiary.

* Clarification of the word “recommended”:

SCT scheme participants may agree (e.g., on a bilateral or community/country basis) to use another practice outside the SCT scheme to settle such payments. But to ensure a minimal standard at SEPA level, all scheme participants must implement the DS-11 pacs.008 message (i.e. at least the DS-11 ‘Credit Transfer Transaction Information’ block in case of a DS-02/DS-11 mix) as described in section 2.19 of the SCT IGs.

<!-- page 226 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|Resolution Of Investigation V09|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolution Of Investigation V09<br>The ResolutionOfInvestigation message is sent by<br>a case assignee to a case creator/case assigner.<br>This message is used to inform of the resolution<br>of a case, and optionally provides details about.<br>- the corrective action undertaken by the case<br>assignee<br>- information on the return where applicable<br>RsltnOfInvstgtn<br>ResolutionOfInvestigationV09|
|1.0|1..1|Resolution Of Investigation V09<br>+Assignment|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Assignment<br>Identifies the assignment of an investigation case<br>from an assigner to an assignee.<br>Usage: The assigner must be the sender of this<br>confirmation and the assignee must be the<br>receiver.<br>Assgnmt|
||||**Type**|CaseAssignment5|
|1.1|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Identification<br>Uniquely identifies the case assignment.<br>Id<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assigner|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_Instructing Party._<br>**_e(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assigner<br>Party who assigns the case.<br>Usage: This is also the sender of the message.<br>Assgnr<br>|
||||**Type**|Party40Choice|
|1.3|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Assignee|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_Instructed Party._<br>**_e(s)_** _Limited to 'BICFI' to identify a PSP, 'AnyBIC' to_<br>_identify a CSM or 'LEI' or ‘Name’ to indicate a_<br>_CSM when it has no BIC._<br>_‘Name’ is limited to 70 characters in length._<br>Assignee<br>Party to which the case is assigned.<br>Usage: This is also the receiver of the message.<br>Assgne<br>Party40Choice|
|1.4|1..1|Resolution Of Investigation V09<br>+Assignment<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creation Date Time<br>Date and time at which the assignment was<br>created.<br>CreDtTm|
||||**Type**|ISODateTime|
|2.0|1..1|Resolution Of Investigation V09<br>+Resolved Case|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Resolved Case<br>Identifies a resolved case.<br>RslvdCase<br>Case5|

<!-- page 227 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.1|1..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-Q002 The specific SCT inquiry reference of_<br>_the Scheme Participant initiating the SCT_<br>_inquiry._<br>Identification<br>Uniquely identifies the case.<br>Id<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.2|1..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Creator|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Limited to 'BICFI' to identify the Originator PSP_<br>_of the original credit transfer._<br>Creator<br>Party that created the investigation case.<br>Cretr<br>Party40Choice|
|2.3|0..1|Resolution Of Investigation V09<br>+Resolved Case<br>++Reopen Case Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Reopen Case Indication<br>Indicates whether or not the case was previously<br>closed and is now re-opened.<br>ReopCaseIndctn<br>YesNoIndicator|
|3.0|1..1|Resolution Of Investigation V09<br>+Status|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML T**|**_(s)_** _Only 'Confirmation' is allowed._<br>Status<br>Indicates the status of the investigation.<br>St|
||||**ag**|s<br>|
||||**Type**|InvestigationStatus5Choice|
||1..1||**XML Tag**|xs:choice|
|3.1|1..1|Resolution Of Investigation V09<br>+Status<br>++Confirmation|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only "MODI" is allowed._<br>Confirmation<br>Specifies the status of the investigation, in a<br>coded form.<br>Conf<br>ExternalInvestigationExecutionConfirmation1Co<br>de<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_MODI_**|_ModifiedAsPerRequest_<br>_Used when a requested modification is_<br>_successful._|
|3.2|1..n|Resolution Of Investigation V09<br>+Status<br>++Rejected Modification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Rejected Modification<br>Reason for the rejection of a modification<br>request, in a coded form.<br>RjctdMod<br>MdifiiSR1Chi|
|3.3|1..1|Resolution Of Investigation V09<br>+Status<br>++Duplicate Of|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|ocatontatuseasonoce<br>Duplicate Of<br>Indicates a duplicated case.<br>Usage: When present, the case identified in the<br>message must be closed. The case identified as<br>duplicated (in this component) will be pursued.<br>DplctOf|
|3.4|1..1|Resolution Of Investigation V09<br>+Status<br>++Assignment Cancellation Confirmation|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Case5<br>Assignment Cancellation Confirmation<br>Indicates whether the cancellation of the<br>assignment is confirmed or rejected.<br>Usage: If yes, the cancellation of the assignment<br>is confirmed.<br>If no, the cancellation of the assignment is<br>rejected and the investigation process will<br>continue.<br>AssgnmtCxlConf<br>YesNoIndicator|

<!-- page 228 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|4.0|0..n|Resolution Of Investigation V09<br>+Cancellation Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Cancellation Details<br>Specifies the details of the underlying<br>transactions being cancelled.<br>CxlDtls<br>UnderlyingTransaction22|
|5.0|1..1|Resolution Of Investigation V09<br>+Modification Details|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Modification Details<br>Specifies the details of the underlying transaction<br>being modified.<br>ModDtls<br>PaymentTransaction107|
|5.1|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Modification Status Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-Q009 Reference of the Beneficiary PSP for_<br>_inter-PSP fee and/or compensation payment._<br>**_e(s)_** _Mandatory._<br>Modification Status Identification<br>Unique and unambiguous identifier of a<br>modification request status, as assigned by the<br>assigner.<br>Usage: The modification status identification can<br>be used for reconciliation or to link tasks relating<br>to the modification request.<br>ModStsId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.2|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Resolved Case|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Resolved Case<br>Identifies the resolved case.<br>RslvdCase<br>Case5|
|5.3|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information<br>Provides information on the original message.<br>OrgnlGrpInf<br>OriginalGroupInformation29|
|5.4|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|5.5|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|**_e(s)_** _Must begin with ‘pacs.008’. The addition of a_<br>_variant number and version number is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Lenth_**|_1_<br>_35_|
|5.6|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Group Information<br>+++Original Creation Date Time|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 229 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.7|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Payment Information<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Original Payment Information Identification<br>Unique identification, as assigned by the original<br>sending party, to unambiguously identify the<br>original payment information group.<br>OrgnlPmtInfId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.8|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|5.9|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_e(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.10|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_e(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|5.11|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Original Clearing System Reference<br>Unique reference, as assigned by the original<br>clearing system, to unambiguously identify the<br>original instruction.<br>OrgnlClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|5.12|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|5.13|0..n|Resolution Of Investigation V09<br>+Modification Details<br>++Modification Status Reason Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Modification Status Reason Information<br>Provides detailed information on the modification<br>status reason.<br>ModStsRsnInf<br>ModificationStatusReason2|

<!-- page 230 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Co**|**nfirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.14|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Resolution Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Resolution Related Information<br>Reference of a return or a reversal transaction that<br>is initiated to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>|
||||**Type**|ResolutionData1|
|5.15|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Original Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent, as provided in the<br>original instruction.<br>OrgnlIntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_|
|5.16|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Interbank Settlement Date|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**..**<br>Original Interbank Settlement Date<br>Date, as provided in the original transaction, on<br>which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>OrgnlIntrBkSttlmDt<br>ISODate|
|5.17|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Assigner|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Assigner<br>Party who assigns the case.<br>Usage: This is also the agent that instructs the<br>next party in the chain to carry out the (set of)<br>cancellation request(s).<br>Assgnr<br>|
||||**Type**|Party40Choice|
|5.18|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Assignee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Assignee<br>Party to which the case is assigned.<br>Usage: This is also the agent that is instructed by<br>the previous party in the chain to carry out the<br>(set of) cancellation request(s).<br>Assgne|
||||**Type**|Party40Choice|
|5.19|1..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule(s_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_An exact copy of all attributes of DS-02 of the_<br>_initially sent pacs.008 to which the claim refers._<br>_The yellow shaded message elements under_<br>_‘Original Transaction Reference’ must be_<br>_populated with the same value as the message_<br>_elements of the original instruction._<br>**_)_** _Mandatory._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriginalTransactionReference28|
|5.20|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|

<!-- page 231 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.21|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt<br>AmountType4Choice|
|5.22|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 Settlement Date of the Credit Transfer_<br>_in Euro._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|5.23|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt|
|5.24|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>|
|5.25|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|DateAndDateTime2Choice<br>Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|5.26|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>SettlementInstruction7|
|5.27|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T001 Identification code of the Scheme._<br>_AT-T008 Category Purpose of the Credit_<br>_Transfer._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then ‘Local Instrument/Code’ must be populated_<br>_with ‘PERI’ (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|5.28|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|

<!-- page 232 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.29|0..1|Resolution Of Investigation V09<br>|**ISO Name**|Mandate Related Information<br>|
|||+Modification Details<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Definition**<br>**XML Tag**<br>**Te**|Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|5.30|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Remittance Information|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-T009 Remittance information or AT-T010_<br>_The unstructured Remittance Information sent by_<br>_the Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here)._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf|
||||**Type**|RemittanceInformation16|
|5.31|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_le(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>Party40Choice|
|5.32|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P001 Name of the Originator._<br>_AT-P005 Address of the Originator._<br>_AT-P004 Originator’s Identification Code._<br>**_le(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||**Type**|Party40Choice|
|5.33|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct|
||||<br>**Te**|CashAccount38|
|5.34|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Agent|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>BhAdFiilIiiIdifii6|
|5.35|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ype**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|rancnnancansttutonentcaton<br>Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|

<!-- page 233 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|5.36|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-C002 The BIC code of the Beneficiary PSP._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|5.37|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>|
||||**Type**|CashAccount38|
|5.38|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 Name of the Beneficiary._<br>_AT-E004 Address of the Beneficiary._<br>_AT-E005 Beneficiary Identification Code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|
|5.39|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|5.40|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>Party40Choice|
|5.41|0..1|Resolution Of Investigation V09<br>+Modification Details<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|6.0|0..1|Resolution Of Investigation V09<br>+Claim Non Receipt Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Claim Non Receipt Details<br>Specifies the details of the underlying transaction<br>for which a claim non receipt has been initiated.<br>ClmNonRctDtls<br>ClaimNonReceipt2Choice|

<!-- page 234 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|7.0|0..1|Resolution Of Investigation V09<br>+Statement Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Statement Details<br>Details on the underlying statement entry.<br>StmtDtls|
|8.0|0..1|Resolution Of Investigation V09<br>+Correction Transaction|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|StatementResolutionEntry4<br>Correction Transaction<br>References a transaction initiated to fix the case<br>under investigation.<br>CrrctnTx|
|9.0|1..1|Resolution Of Investigation V09<br>+Resolution Related Information|<br>**Type**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|CorrectiveTransaction4Choice<br>**_le(s)_** _Mandatory._<br>Resolution Related Information<br>Reference to fix the case under investigation as<br>part of the resolution.<br>RsltnRltdInf<br>ResolutionData1|
|9.1<br>9.2<br>9.3|0..1<br>0..1<br>0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++End To End Identification<br>Resolution Of Investigation V09<br>+Resolution Related Information<br>++Transaction Identification<br>Resolution Of Investigation V09<br>+Resolution Related Information<br>++UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_<br>Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>TxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_<br>UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-|
|9.4|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Interbank Settlement Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**|f0-9]{3}-[a-f0-9]{12}<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br>**_ts_**<br>_5_|
|9.5|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Interbank Settlement Date|<br>**TotalDigits**<br>**_SEPA Inclusive_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br><br>18<br>_0_<br>**..**<br>_AT-Q005 New value date of the credit transfer_<br>_based on the new settlement date._<br>**_le(s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|9.6|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl<br>ClearingChannel2Code|

<!-- page 235 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|9.7|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-Q006 The interest compensation recovered by_<br>_the Beneficiary PSP from the Originator PSP._<br>**_le(s)_** _Only allowed if compensation is to be received a_<br>_posteriori, i.e. after application of the value date_<br>_correction._<br>Compensation<br>Provides the details of the compensation made<br>due to the modification or cancellation of a<br>previous payment.<br>Compstn<br>Compensation2|
|9.8|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Amount|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_le(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Amount<br>Amount of money to be paid in compensation.<br>Amt<br>ActiveCurrencyAndAmount<br>**_ts_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|9.9|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Debtor Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _AT-D002 The BIC code of the Originator PSP._<br>_Only 'BICFI' is allowed._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>Usage: The debtor agent is the payer of the<br>compensation amount.<br>DbtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|9.10|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>Usage: The creditor agent is the payee of the<br>compensation amount.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|9.11|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId<br>FinancialInstitutionIdentification18|
|9.12|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++BICFI|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_le(s)_** _Mandatory._<br>BICFI<br>Code allocated to a financial institution by the<br>ISO 9362 Registration Authority as described in<br>ISO 9362 "Banking - Banking<br>telecommunication messages - Business identifier<br>code (BIC)".<br>BICFI<br>BICFIDec2014Identifier<br>[A-Z0-9]{4,4}[A-Z]{2,2}[A-Z0-9]{2,2}([A-<br>Z0-9]{3,3}){0,1}|

<!-- page 236 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|9.13|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Clearing System Member<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System Member Identification<br>Information used to identify a member within a<br>clearing system.<br>ClrSysMmbId<br>ClearingSystemMemberIdentification2|
|9.14|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++LEI|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|LEI<br>Legal entity identifier of the financial institution.<br>LEI<br>LEIIdentifier<br>[A-Z0-9]{18,18}[0-9]{2,2}|
|9.15|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Name<br>Name by which an agent is known and which is<br>usually used to identify that agent.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_140_|
|9.16|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Postal Address|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|9.17|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Other|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Mandatory._<br>Other<br>Unique identification of an agent, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>GenericFinancialIdentification1|
|9.18|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification of a<br>person.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|9.19|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Scheme Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Scheme Name<br>Name of the identification scheme.<br>SchmeNm<br>FinancialIdentificationSchemeName1Choice|
|9.20|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Compensation<br>+++Creditor Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Issuer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Issuer<br>Entity that assigns the identification.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 237 -->

<!-- Start of picture text -->
# SEPA Message Element Inter-PSP Confirmed Positive Response to camt.087<br>Mult SEPA Core Requirements<br>9.21 0..1 Resolution Of Investigation V09 ISO Name Branch Identification<br>+Resolution Related Information ISO Definition Identifies a specific branch of a financial<br>++Compensation institution.<br>+++Creditor Agent<br>++++Branch Identification Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>XML Tag BrnchId<br>Type BranchData3<br>9.22 1..1 Resolution Of Investigation V09 SEPA Usage Rule(s) Only "VADA" is allowed.<br>+Resolution Related Information ISO Name Reason<br>++Compensation ISO Definition Reason for the payment compensation.<br>+++Reason XML Tag Rsn<br>Type CompensationReason1Choice<br>1..1 XML Tag xs:choice<br>9.23 1..1 Resolution Of Investigation V09 ISO Name Code<br>+Resolution Related Information ISO Definition Reason for the payment compensation, in a coded<br>++Compensation form.<br>+++Reason XML Tag Cd<br>++++Code Type ExternalPaymentCompensationReason1Code<br>ISO Length 1 .. 4<br>SEPA Length 1 .. 4<br>SEPA Code Restrictions<br>VADA ValueDateAdjustment<br>Compensation requested for value date<br>correction.<br>9.24 1..1 Resolution Of Investigation V09 ISO Name Proprietary<br>+Resolution Related Information ISO Definition Reason for the payment compensation, in a<br>++Compensation proprietary form.<br>+++Reason XML Tag Prtry<br>++++Proprietary Type Max35Text<br>ISO Length 1 .. 35<br>SEPA Length 1 .. 35<br>9.25 0..1 Resolution Of Investigation V09 SEPA Rulebook AT-Q007 Fee for handling the SCT inquiry.<br>+Resolution Related Information SEPA Usage Rule(s) Only one occurrence is allowed.<br>++Charges Only allowed if charges are to be received a<br>posteriori, i.e. after application of the value date<br>correction.<br>ISO Name Charges<br>ISO Definition Provides information on the charges to be paid by<br>the charge bearer(s) related to the payment<br>transaction.<br>XML Tag Chrgs<br>Type Charges7<br>9.26 1..1 Resolution Of Investigation V09 SEPA Usage Rule(s) Only ‘EUR’ is allowed.<br>+Resolution Related Information Amount must be 0.01 or more and 999999999.99<br>++Charges or less.<br>+++Amount SEPA Format The fractional part has a maximum of two digits.<br>Rule(s)<br>ISO Name Amount<br>ISO Definition Transaction charges to be paid by the charge<br>bearer.<br>XML Tag Amt<br>Type ActiveOrHistoricCurrencyAndAmount<br>SEPA FractDigits 2<br>TotalDigits 18<br>SEPA Inclusive 0.01 .. 999999999.99<br><!-- End of picture text -->

<!-- page 238 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|9.27|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Agent<br>Agent that takes the transaction charges or to<br>which the transaction charges are due.<br>Agt<br>BranchAndFinancialInstitutionIdentification6|
|9.28|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Financial Institution Identification<br>Unique and unambiguous identification of a<br>financial institution, as assigned under an<br>internationally recognised or proprietary<br>identification scheme.<br>FinInstnId<br>|
||||**Type**|FinancialInstitutionIdentification18|
|9.29|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++BICFI|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_e(s)_** _Mandatory._<br>BICFI<br>Code allocated to a financial institution by the<br>ISO 9362 Registration Authority as described in<br>ISO 9362 "Banking - Banking<br>telecommunication messages - Business identifier<br>code (BIC)".<br>BICFI<br>BICFIDec2014Identifier<br>[A-Z0-9]{4,4}[A-Z]{2,2}[A-Z0-9]{2,2}([A-<br>Z0-9]{3,3}){0,1}|
|9.30|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Clearing System Member<br>Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System Member Identification<br>Information used to identify a member within a<br>clearing system.<br>ClrSysMmbId<br>ClearingSystemMemberIdentification2|
|9.31|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++LEI|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|LEI<br>Legal entity identifier of the financial institution.<br>LEI<br>LEIIdentifier<br>[A-Z0-9]{18,18}[0-9]{2,2}|
|9.32|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|Name<br>Name by which an agent is known and which is<br>usually used to identify that agent.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_140_|
|9.33|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Postal Address|**_g_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|9.34|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Other|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Mandatory._<br>Other<br>Unique identification of an agent, as assigned by<br>an institution, using an identification scheme.<br>Othr<br>GenericFinancialIdentification1|

<!-- page 239 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Confirmed Positive Response to camt.087**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|9.35|1..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification of a<br>person.<br>Id<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|9.36|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Scheme Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Scheme Name<br>Name of the identification scheme.<br>SchmeNm<br>FinancialIdentificationSchemeName1Choice|
|9.37|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Financial Institution Identification<br>+++++Other<br>++++++Issuer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Issuer<br>Entity that assigns the identification.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|9.38|0..1|Resolution Of Investigation V09<br>+Resolution Related Information<br>++Charges<br>+++Agent<br>++++Branch Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Branch Identification<br>Identifies a specific branch of a financial<br>institution.<br>Usage: This component should be used in case<br>the identification information in the financial<br>institution component does not provide<br>identification up to branch level.<br>BrnchId<br>|
|10.0|0..n|Resolution Of Investigation V09<br>+Supplementary Data|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|BranchData3<br>Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 240 -->

### **2.19 Inter-PSP Fee and/or Compensation Payment Dataset (DS-11)**

### **2.19.1 Use of FI to FI Customer Credit Transfer (pacs.008.001.08)**

The message is used to transport the instruction related to the payment of:

- An inter-PSP fee for handling the SCT inquiry in case of a positive response to an SCT inquiry for the reasons ‘Claim of Non-Receipt’ and ‘Claim for Value Date Correction’, and/or

- Interest compensation resulting from a positive response to an SCT inquiry for the reason ‘Claim for Value Date Correction’.

The message caters for the settlement of SCT inquiry fees and/or interest compensation payments for a single SCT inquiry case or multiple SCT inquiry cases.

**Note:** The use case of the message is implied by the ‘Name’,‘pacs.008.001.08’, with ‘Category Purpose’ set to “FCOL” (Fee Collection), “INTE” (Interest) or “FCIN” (Fee Collection and Interest).

**Note:** The Beneficiary PSP may wish that the SCT inquiry fee and interest compensation relating to the same inquiry are paid in two separate payments or together in one payment.

**Note:** It is allowed to send a mix of DS-02 and DS-11 transactions, i.e. one pacs.008.001.08 message can contain ‘Credit Transfer Transaction Information’ blocks as per DS-02 (Inter-PSP Payment Dataset, refer to section 2.1) and DS-11 (the present section). In such case:

- ‘Group Header’ must be formatted in accordance with DS-02 requirements (refer to section 2.1),

- ‘Payment Type Information’ must be present only in ‘Credit Transfer Transaction Information’ in order to allow mentioning under ‘Category Purpose’ the codes necessary under the present section,

- ‘Credit Transfer Transaction Information’ block(s) relating to DS-11 must be formatted as per this section 2.19.

**Note** : The present section only describes the transactions as per DS-11, i.e. the Inter-PSP Fee and/or Compensation Payment Dataset.

<!-- page 241 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**<br>|**Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FICustomer Credit Transfer V08|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FICustomer Credit Transfer V08<br>Scope<br>The<br>FinancialInstitutionToFinancialInstitutionCustom<br>erCreditTransfer message is sent by the debtor<br>agent to the creditor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system. It is used to move funds from a<br>debtor account to a creditor.<br>FIToFICstmrCdtTrf<br>FIToFICustomerCreditTransferV08|
|1.0|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader93|
|1.1|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg<br>BatchBookingIndicator|
|1.4|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|1.5|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>18|

<!-- page 242 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.6|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Total Interbank Settlement Amount|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_le(s)_** _Mandatory._<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>_The fractional part has a maximum of two digits._<br>Total Interbank Settlement Amount<br>Total amount of money moved between the<br>instructing agent and the instructed agent.<br>TtlIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>**_ts_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999999999.99_|
|1.7|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-Q010 Settlement date of the inter-PSP fee/or_<br>_compensation amount._<br>**_le(s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>|
||||**Type**|ISODate|
|1.8|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Information<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>SttlmInf|
||||**Type**|SettlementInstruction7|
|1.9|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Settlement Method|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**|**_le(s)_** _Only "CLRG", "INGA" and "INDA" are allowed._<br>Settlement Method<br>Method used to settle the (batch of) payment<br>instructions.|
||||**XML Tag**<br>|SttlmMtd<br>|
||||**Type**|SettlementMethod1Code|
||||**_SEPA Code Res_**<br>|**_trictions_**<br>|
||||**_CLRG_**|_ClearingSystem_|
|||||_Settlement is done through a payment clearing_<br>_system._|
||||**_INDA_**|_InstructedAgent_<br>_Settlement is done by the agent instructed to_<br>_execute a payment instruction._|
||||**_INGA_**|_InstructingAgent_<br>_Settlement is done by the agent instructing and_<br>_forwarding the payment to the next party in the_|
|||||_payment chain._|
|1.10|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct<br>CashAccount38|
|1.11|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys<br>ClearingSystemIdentification3Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 243 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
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

<!-- page 244 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.19|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct<br>|
||||**Type**|CashAccount38|
|1.20|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _'Payment Type Information' must be provided_<br>_either here or under 'Credit Transfer Transaction_<br>_Information'._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation28|
|1.21|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty|
||||**Type**|Priority2Code|
|1.22|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl|
||||**Type**|ClearingChannel2Code|
|1.23|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||||**Type**|ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|1.24|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-T001 The identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_|
|||||_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|1.25|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 245 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.26|0..1<br>|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|**_le(s)_** _Only used if bilaterally agreed between the_<br>_Debtor PSP and the Creditor PSP._<br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm<br>LocalInstrument2Choice<br>|
||1..1||**XML Tag**|xs:choice|
|1.27|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.28|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_..35_|
|1.29|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>|<br>_AT-Q011 Category purpose of the inter-PSP fee_<br>_and/or compensation payment._<br>**_le(s)_** _Mandatory._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>|
||||**XML Tag**|CtgyPurp|
||||**Type**|CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|
|1.30|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|**_le(s)_** _Only "FCOL", "INTE" or "FCIN" are allowed._<br>Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _4_|
||||**_SEPA Code Res_**|**_trictions_**|
||||**_FCIN_**|_FeeCollectionAndInterest_<br>_Transaction is related to the payment of a fee and_<br>_interest._|
||||**_FCOL_**|_FeeCollection_<br>_A service that is settling card transaction related_<br>_fees between two parties._|
||||**_INTE_**|_Interest_<br>_Transaction is the payment of interest._|
|1.31|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 246 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.32|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|1.33|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.0|1..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Credit Transfer Transaction Information<br>Set of elements providing information specific to<br>the individual credit transfer(s).<br>CdtTrfTxInf<br>CreditTransferTransaction39|
|2.1|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Identification<br>Set of elements used to reference a payment<br>instruction.<br>PmtId|
||||**Type**|PaymentIdentification7|
|2.2|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Instruction Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the instruction.<br>Usage: The instruction identification is a point to<br>point reference that can be used between the<br>instructing party and the instructed party to refer<br>to the individual instruction. It can be included in<br>several messages related to the instruction.<br>InstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.3|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++End To End Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-Q002 The specific SCT Inquiry reference of_<br>_the Participant initiating the SCT inquiry._<br>End To End Identification<br>Unique identification, as assigned by the<br>initiating party, to unambiguously identify the<br>transaction. This identification is passed on,<br>unchanged, throughout the entire end-to-end<br>chain.<br>Usage: The end-to-end identification can be used<br>for reconciliation or to link tasks relating to the<br>transaction. It can be included in several<br>messages related to the transaction.<br>Usage: In case there are technical limitations to<br>pass on multiple references, the end-to-end<br>identification must be passed on throughout the<br>entire end-to-end chain.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 247 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.4|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Transaction Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Mandatory._<br>_The Originator PSP's reference of the SEPA_<br>_Credit Transfer Transaction._<br>_Must contain a reference that is meaningful to_<br>_the Originator’s PSP and is unique over time._<br>Transaction Identification<br>Unique identification, as assigned by the first<br>instructing agent, to unambiguously identify the<br>transaction that is passed on, unchanged,<br>throughout the entire interbank chain.<br>Usage: The transaction identification can be used<br>for reconciliation, tracking or to link tasks<br>relating to the transaction on the interbank level.<br>Usage: The instructing agent has to make sure<br>that the transaction identification is unique for a<br>pre-agreed period.<br>TxId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.5|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|2.6|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.7|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _'Payment Type Information' must be provided_<br>_either here or under 'Group Header'._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf|
||||<br>**Type**|PaymentTypeInformation28|
|2.8|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty|
||||**Type**|Priority2Code|
|2.9|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl|
||||**Type**|ClearingChannel2Code|
|2.10|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||1..1||**Type**<br>**XML Tag**|ServiceLevel8Choice<br>xs:choice|

<!-- page 248 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.11|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T001 The identification code of the SEPA_<br>_electronic credit transfer Scheme._<br>**_le(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Res_**<br>|**_trictions_**<br>|
||||**_SEPA_**|_SingleEuroPaymentsArea_<br>_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|2.12|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br><br>|
|2.13|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Length_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_1_<br>_.._ _35_<br>**_le(s)_** _Only used if bilaterally agreed between the_<br>_Debtor PSP and the Creditor PSP._<br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm|
||||<br>**Type**|LocalInstrument2Choice|
||1..1<br>||**XML Tag**<br>|xs:choice<br>|
|2.14|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>Cd<br>ExternalLocalInstrument1Code<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.15|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies the local instrument, as a proprietary<br>code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.16|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-Q011 Category Purpose of the inter-PSP fee_<br>_and/or compensation payment_<br>**_le(s)_** _Mandatory._<br>Category Purpose<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>CtgyPurp<br>CategoryPurpose1Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 249 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.17|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Only "FCOL", "INTE" or "FCIN" are allowed._<br>Code<br>Category purpose, as published in an external<br>category purpose code list.<br>Cd<br>ExternalCategoryPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_FCIN_**|_FeeCollectionAndInterest_<br>_Transaction is related to the payment of a fee and_<br>_interest._|
||||**_FCOL_**|_FeeCollection_<br>_A service that is settling card transaction related_<br>_fees between two parties._|
||||**_INTE_**|_Interest_<br>_Transaction is the payment of interest._|
|2.18|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lth_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.19|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Interbank Settlement Amount|**_eng_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_.._ <br>_AT-Q007 Fee for handling the SCT inquiry /_<br>_AT-Q006 The interest compensation recovered by_<br>_the Beneficiary PSP from the Originator PSP._<br>**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|2.20|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt|
||||**Type**|ISODate|
|2.21|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.<br>SttlmPrty<br>Priority3Code|
|2.22|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn<br>SettlementDateTimeIndication1|

<!-- page 250 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP**|**Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.23|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Time Request|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Settlement Time Request<br>Provides information on the requested settlement<br>time(s) of the payment instruction.<br>SttlmTmReq<br>SettlementTimeRequest2|
|2.24|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Acceptance Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime|
|2.25|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Pooling Adjustment Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Pooling Adjustment Date<br>Date used for the correction of the value date of a<br>cash pool movement that has been posted with a<br>different value date.<br>PoolgAdjstmntDt<br>ISODate|
|2.26|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructed Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>|Instructed Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>InstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>|
||||**_SEPA Inclusive_**|_0_<br>**..**|
|2.27|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Exchange Rate|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_<br>11|
|2.28|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Charge Bearer|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_s)_** _Only "SLEV" is allowed._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.<br>ChrgBr|
||||<br>**Type**|ChargeBearerType1Code|
||||**_SEPA Code Restric_**|**_tions_**|
||||**_SLEV_**|_FollowingServiceLevel_<br>|
|||||_Charges are to be applied following the rules_<br>_agreedintheserviceleveland/or scheme._|
|2.29|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Charges Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|<br>Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the payment<br>transaction.<br>ChrgsInf<br>Charges7|
|2.30|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 1|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 1<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt1<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 251 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.31|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 1Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt1Acct<br>CashAccount38|
|2.32|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 2|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 2<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt2<br>BranchAndFinancialInstitutionIdentification6|
|2.33|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 2Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt2Acct<br>CashAccount38|
|2.34|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Previous Instructing Agent 3<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt3<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.35|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Previous Instructing Agent 3Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt3Acct|
||||**Type**|CashAccount38|
|2.36|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructing Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.37|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.38|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 1|**ISO Name**<br>**ISO Definition**|Intermediary Agent 1<br>Agent between the debtor's agent and the<br>creditor's agent.|
||||**XML Tag**|Usage: If more than one intermediary agent is<br>present, then IntermediaryAgent1 identifies the<br>agent between the DebtorAgent and the<br>IntermediaryAgent2.<br>IntrmyAgt1|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|2.39|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 1Account<br>Unambiguous identification of the account of the<br>intermediary agent 1 at its servicing agent in the<br>payment chain.<br>IntrmyAgt1Acct<br>CashAccount38|

<!-- page 252 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.40|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 2|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 2<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If more than two intermediary agents are<br>present, then IntermediaryAgent2 identifies the<br>agent between the IntermediaryAgent1 and the<br>IntermediaryAgent3.<br>IntrmyAgt2<br>BranchAndFinancialInstitutionIdentification6|
|2.41|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 2Account<br>Unambiguous identification of the account of the<br>intermediary agent 2 at its servicing agent in the<br>payment chain.<br>IntrmyAgt2Acct<br>CashAccount38|
|2.42|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 3<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If IntermediaryAgent3 is present, then it<br>identifies the agent between the<br>IntermediaryAgent 2 and the CreditorAgent.<br>IntrmyAgt3<br>BranchAndFinancialInstitutionIdentification6|
|2.43|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Intermediary Agent 3Account<br>Unambiguous identification of the account of the<br>intermediary agent 3 at its servicing agent in the<br>payment chain.<br>IntrmyAgt3Acct<br>|
||||**Type**|CashAccount38|
|2.44|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>PartyIdentification135|
|2.45|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Initiating Party<br>Party that initiates the payment.<br>Usage: This can be either the debtor or a party<br>that initiates the credit transfer on behalf of the<br>debtor.<br>InitgPty|
||||<br>**Te**|PartIdentification135|
|2.46|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|y<br>_AT-D002 BIC code of the Originator PSP._<br>**_e(s)_** _Only BIC code of the Originator PSP under_<br>_'Name' and 'Identification/Organisation_<br>_Identification/AnyBIC' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr|
||||**Type**|PartIdentification135|
|2.47|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Name|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|y<br>**_e(s)_** _Mandatory._<br>_Only to be populated with AT-D002 BIC code of_<br>_the Originator PSP._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|

<!-- page 253 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.48|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.49|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>_Originator’s Identification Code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.50|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only ‘AnyBIC’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|2.51|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
|||++++PrivateIdentification|**Type**|PersonIdentification13|
|2.52|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode|
||||**Pattern**|[A-Z]{2,2}|
|2.53|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
||||**Type**|Contact4|
|2.54|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-Q012 The IBAN of the account to be debited_<br>_at the Originator PSP._<br>**_(s)_** _Mandatory._<br>_Only IBAN is allowed._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>|
||||**Type**|CashAccount38|
|2.55|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D002 The BIC code of the Originator PSP._<br>**_(s)_** _Only 'BICFI' is allowed._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.56|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|

<!-- page 254 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.57|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Agent|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C002 The BIC code of the Beneficiary PSP._<br>**_e(s)_** _Only 'BICFI' is allowed._<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.58|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct|
||||**Type**|CashAccount38|
|2.59|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>|_AT-C002 BIC code of the Beneficiary PSP._<br>**_e(s)_** _Only BIC code of the Beneficiary PSP under_<br>_'Name' and 'Identification/Organisation_<br>_Identification/AnyBIC' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>|
||||**XML Tag**|Cdtr|
||||<br>**Type**|PartyIdentification135|
|2.60|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Name|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Mandatory._<br>_Only to be populated with AT-C002 BIC code of_<br>_the Beneficiary PSP._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.61|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr|
||||**Type**|PostalAddress24|
|2.62|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor|**_SEPA Usage Rul_**<br>**ISO Name**|**_e(s)_** _Mandatory._<br>_Beneficiary Identification Code._<br>Identification|
|||+++Identification|**ISO Definition**<br>**XML Ta**|Unique and unambiguous identification of a<br>party.<br>Id|
||||**g**<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.63|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Only ‘AnyBIC’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|2.64|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
|||++++Private Identification|<br>**Type**|PersonIdentification13|

<!-- page 255 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.65|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>|
||||**Pattern**|[A-Z]{2,2}|
|2.66|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.67|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-Q008 The IBAN of the account to be credited_<br>_at the Beneficiary PSP._<br>**_(s)_** _Mandatory._<br>_Only IBAN is allowed_<br>_This is the IBAN provided under ‘Resolution_<br>_Related Information/Compensation’ or_<br>_‘Resolution Related Information/Charges’ in the_<br>_positive response to a Claim for Value Date_<br>_Correction (camt.087) or the IBAN provided_<br>_under ‘Resolution Related Information/Charges’_<br>_in the positive response to a Claim Non Receipt_<br>_(camt.027)._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>|
||||**Type**|CashAccount38|
|2.68|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>|
||||**Type**|PartyIdentification135|
|2.69|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instruction For Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instruction For Creditor Agent<br>Further information related to the processing of<br>the payment instruction, provided by the<br>initiating party, and intended for the creditor<br>agent.<br>InstrForCdtrAgt|
||||**Type**|InstructionForCreditorAgent1|
|2.70|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instruction For Next Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction For Next Agent<br>Further information related to the processing of<br>the payment instruction that may need to be acted<br>upon by the next agent.<br>Usage: The next agent may not be the creditor<br>agent.<br>The instruction can relate to a level of service,<br>can be an instruction that has to be executed by<br>the agent, or can be information required by the<br>next agent.<br>InstrForNxtAgt<br>InstructionForNextAgent1|

<!-- page 256 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.71|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Purpose|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Purpose<br>Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers,<br>that is initiating party, (ultimate) debtor,<br>(ultimate) creditor to provide information<br>concerning the nature of the payment. Purpose is<br>a content element, which is not used for<br>processing by any of the agents involved in the<br>payment chain.<br>Purp|
||||<br>**Type**|Purpose2Choice|
|2.72|0..<br>10|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Regulatory Reporting|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Regulatory Reporting<br>Information needed due to regulatory and<br>statutory requirements.<br>RgltryRptg<br>RegulatoryReporting3|
|2.73|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Tax|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax<br>Provides details on the tax.<br>Tax<br>TaxInformation8|
|2.74|0..<br>10|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Related Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Related Remittance Information<br>Provides information related to the handling of<br>the remittance information by any of the agents in<br>the transaction processing chain.<br>RltdRmtInf<br>RiLi7|
|2.75|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information|**ype**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|emttanceocaton<br>**_(s)_** _Mandatory._<br>_The 'Structured' element below is used to_<br>_transport AT-Q009 Reference of the Beneficiary_<br>_PSP for Inter-PSP fee and/or compensation_<br>_payment._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>|
||||**Type**|RemittanceInformation16|
|2.76|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Unstructured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Lenth**|Unstructured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in an<br>unstructured form.<br>Ustrd<br>Max140Text<br>1<br>140|
||||**g**<br>**_SEPA Length_**|**..** <br>_1_<br>_.._ _140_|
|2.77|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory._<br>_Only one occurrence of ‘Structured’ is allowed._<br>Structured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in a<br>structured form.<br>Strd|
||||**Type**|StructuredRemittanceInformation16|
|2.78|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++ReferredDocumentInformation|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Information<br>Provides the identification and the content of the<br>referred document.<br>RfrdDocInf<br>ReferredDocumentInformation7|

<!-- page 257 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.79|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++ReferredDocumentAmount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Amount<br>Provides details on the amounts of the referred<br>document.<br>RfrdDocAmt<br>RemittanceAmount2|
|2.80|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _Mandatory._<br>Creditor Reference Information<br>Reference information provided by the creditor to<br>allow the identification of the underlying<br>documents.<br>CdtrRefInf<br>|
||||**Type**|CreditorReferenceInformation2|
|2.81|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Type<br>Specifies the type of creditor reference.<br>Tp<br>CreditorReferenceType2|
|2.82|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Code Or Proprietary<br>Coded or proprietary format creditor reference<br>type.<br>CdOrPrtry<br>CreditorReferenceType1Choice|
|||++++++Code Or Proprietary|||
||1..1||**XML Tag**|xs:choice|
|2.83|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary<br>+++++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only "SCOR" is allowed._<br>Code<br>Type of creditor reference, in a coded form.<br>Cd<br>DocumentType3Code|
||||**_SEPA Code Restr_**|**_ictions_**<br>|
||||**_SCOR_**|_StructuredCommunicationReference_<br>_Document is a structured communication_<br>_reference provided by the creditor to identify the_<br>|
|||||_referred transaction._|
|2.84|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary<br>+++++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Creditor reference type, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.85|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Issuer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if ‘Reference’ is populated with an_<br>_identifier issued or governed by a known_<br>_institution. E.g. “ISO” should be mentioned here_<br>_if ‘Reference’ is populated with a RF Creditor_<br>_Reference (ISO 11649)._<br>Issuer<br>Entity that assigns the credit reference type.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 258 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PS**|**P Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.86|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Reference|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-Q009 Reference of the Beneficiary PSP for_<br>_inter-PSP fee and/or compensation payment._<br>**_(s)_** _Mandatory._<br>_RF Creditor Reference must be used (ISO 11649)_<br>_in case “ISO” is mentioned under 'Issuer'._<br>Reference<br>Unique reference, as assigned by the creditor, to<br>unambiguously refer to the payment transaction.<br>Usage: If available, the initiating party should<br>provide this reference in the structured remittance<br>information, to enable reconciliation by the<br>creditor upon receipt of the amount of money.<br>If the business context requires the use of a<br>creditor reference or a payment remit<br>identification, and only one identifier can be<br>passed through the end-to-end chain, the<br>creditor's reference or payment remittance<br>identification should be quoted in the end-to-end<br>transaction identification.<br>Ref<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.87|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Invoicer|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Invoicer<br>Identification of the organisation issuing the<br>invoice, when it is different from the creditor or<br>ultimate creditor.<br>Invcr<br>PartyIdentification135|
|2.88|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Invoicee|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Invoicee<br>Identification of the party to whom an invoice is<br>issued, when it is different from the debtor or<br>ultimate debtor.<br>Invcee<br>|
||||**Type**|PartyIdentification135|
|2.89|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Tax Remittance<br>Provides remittance information about a payment<br>made for tax-related purposes.<br>TaxRmt<br>|
|||++++Tax Remittance|**Type**|TaxInformation7|
|2.90|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Garnishment Remittance<br>Provides remittance information about a payment<br>for garnishment-related purposes.<br>GrnshmtRmt<br>|
|||++++GarnishmentRemittance|**Type**|Garnishment3|
|2.91|0..3|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Additional Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Additional Remittance Information<br>Additional information, in free text form, to<br>complement the structured remittance<br>information.<br>AddtlRmtInf<br>Max140Text<br>1<br>**..** 140|
||||**_SEPA Length_**|_1_<br>_140_|
|2.92|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Supplementary Data|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_.._ <br>Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 259 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-P**|**SP Fee and/or Compensation Payment**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.0|0..n|FITo FICustomer Credit Transfer V08<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 260 -->

### **2.20 Request for Status Update on a SCT Inquiry**

### **2.20.1 Use of FI To FI Payment Status Request (pacs.028.001.03)**

A pacs.028.001.03 message can be sent to the Beneficiary PSP in case the Originator PSP did not receive a response to an SCT Inquiry (i.e. Claim Non-Receipt or Claim for Value Date Correction). In this context, the following applies:

- Index 3.6 ‘Original Instruction Identification’ must be populated with the case ID (AT-Q002) of the related camt.027/camt.087.

In an SCT context, the message is used for a single or group status request.

**Note:** Attribute AT-Q001 ‘SCT inquiry reason code’ is implied by the ‘Message Name’ set to ‘pacs.028.001.03’ and the ‘Original Message Name Identification’ must begin with ‘camt.027’ or ‘camt.087’ (the addition of a variant number and version number is optional).

**Note:** Message elements under ‘Original Transaction Reference’ are based on DS-02 attributes _._

<!-- page 261 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Reque**|**st for Status Update on a SCT Inquiry**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FIPayment Status Request V03|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|FITo FIPayment Status Request V03<br>The<br>FinancialInstitutionToFinancialInstitutionPayme<br>ntStatusRequest message is sent by the debtor<br>agent to the creditor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system.  It is used to request a<br>FIToFIPaymentStatusReport message containing<br>information on the status of a previously sent<br>instruction.<br>FIToFIPmtStsReq<br>|
||||**Type**|FIToFIPaymentStatusRequestV03|
|1.0|1..1|FITo FIPayment Status Request V03<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the status request<br>message.<br>GrpHdr<br>GroupHeader91|
|1.1|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35|
||||<br>**_SEPA Length_**|_1_<br>_.._ _35_|
|1.2|1..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>|
||||**Type**|ISODateTime|
|1.3|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only BICFI is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>Usage: The instructing agent is the party sending<br>the status message and not the party that sent the<br>original instruction that is being reported on.<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.4|0..1|FITo FIPayment Status Request V03<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only BICFI is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>Usage: The instructed agent is the party receiving<br>the status message and not the party that received<br>the original instruction that is being reported on.<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|0..n|FITo FIPayment Status Request V03<br>+Original Group Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Group Information<br>Original group information concerning the group<br>of transactions, to which the status request<br>message refers to.<br>OrgnlGrpInf<br>OriginalGroupInformation27|

<!-- page 262 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Reques**|**t for Status Update on a SCT Inquiry**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.0|1..n|FITo FIPayment Status Request V03<br>+Transaction Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|**_e(s)_** _Mandatory._<br>Transaction Information<br>Information concerning the original transaction,<br>to which the status request message refers.<br>TxInf<br>PtTti113|
||||**ype**|aymenransacon|
|3.1|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Status Request Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|**_e(s)_** _Mandatory._<br>_This ID must be forwarded to the Beneficiary_<br>_PSP (and therefore it is not a point-to-point_<br>_reference)._<br>Status Request Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the status request.<br>Usage: The instructing party is the party sending<br>the request message and not the party that sent<br>the original instruction that is being reported on.<br>StsReqId<br>Max35Text<br>1<br>**..** 35<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.2|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Group Information|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_e(s)_** _Mandatory._<br>Original Group Information<br>Point to point reference, as assigned by the<br>original instructing party, to unambiguously<br>identify the original message.<br>OrgnlGrpInf<br>|
||||**Type**|OriginalGroupInformation29|
|3.3|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|Original Message Identification<br>Point to point reference assigned by the original<br>instructing party to unambiguously identify the<br>original message.<br>OrgnlMsgId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.4|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Group Information<br>+++Original Message Name Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Must begin with 'camt.027’ or ‘camt.087’. The_<br>_addition of a variant number and version number_<br>_is optional._<br>Original Message Name Identification<br>Specifies the original message name identifier to<br>which the message refers, for example, pacs.<br>003.001.01 or MT103.<br>OrgnlMsgNmId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|3.5|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Group Information<br>+++Original Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Original Creation Date Time<br>Original date and time at which the message was<br>created.<br>OrgnlCreDtTm<br>ISODateTime|

<!-- page 263 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Reque**|**st for Status Update on a SCT Inquiry**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.6|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Instruction Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Lenth_**|**_e(s)_** _Mandatory._<br>_Must be populated with the case ID (AT-Q002) of_<br>_the related camt.027/camt.087 Case._<br>Original Instruction Identification<br>Unique identification, as assigned by the original<br>instructing party for the original instructed party,<br>to unambiguously identify the original<br>instruction.<br>OrgnlInstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|3.7|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original End To End Identification|**_g_**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_.._ <br>_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_e(s)_** _Mandatory._<br>Original End To End Identification<br>Unique identification, as assigned by the original<br>initiating party, to unambiguously identify the<br>original transaction.<br>OrgnlEndToEndId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_35_|
|3.8|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Identification|<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_.._ <br>_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_e(s)_** _Mandatory._<br>Original Transaction Identification<br>Unique identification, as assigned by the original<br>first instructing agent, to unambiguously identify<br>the transaction.<br>OrgnlTxId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|3.9|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Original UETR<br>Universally unique identifier to provide the<br>original end-to-end reference of a payment<br>transaction.<br>OrgnlUETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|3.10|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Acceptance Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime|
|3.11|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 264 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Reques**|**t for Status Update on a SCT Inquiry**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.12|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructing Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.13|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Instructed Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|3.14|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|**_(s)_** _Mandatory._<br>_The message elements under ‘Original_<br>_Transaction Reference’ must be populated with_<br>_the same value as the message elements of the_<br>_original instruction._<br>Original Transaction Reference<br>Key elements used to identify the original<br>transaction that is being referred to.<br>OrgnlTxRef<br>OriinalTransactionReference28|
|3.15|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Amount|**yp**<br>**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|g<br>_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveOrHistoricCurrencyAndAmount<br> <br>_2_|
||||<br>**TotalDigits**<br>**_SEPA Inclusive_**|<br>18<br>_0.01_<br>**..** _999999999.9_|
|3.16|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Amt|
||||**Type**|AmountType4Choice|
|3.17|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Interbank Settlement Date|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T051 The Settlement Date of the credit_<br>_transfer._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|3.18|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Collection Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Requested Collection Date<br>Date and time at which the creditor requests that<br>the amount of money is to be collected from the<br>debtor.<br>ReqdColltnDt|
|3.19|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Requested Execution Date|**Type**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|ISODate<br>Requested Execution Date<br>Date at which the initiating party requests the<br>clearing agent to process the payment.<br>Usage: This is the date on which the debtor's<br>account is to be debited. If payment by cheque,<br>the date when the cheque must be generated by<br>the bank.<br>ReqdExctnDt<br>DateAndDateTime2Choice|

<!-- page 265 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Request**|**for Status Update on a SCT Inquiry**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.20|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++CreditorSchemeIdentification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Scheme Identification<br>Credit party that signs the mandate.<br>CdtrSchmeId<br>PartyIdentification135|
|3.21|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Settlement Information<br>Specifies the details on how the settlement of the<br>original transaction(s) between the instructing<br>agent and the instructed agent was completed.<br>SttlmInf<br>|
||||**Type**|SettlementInstruction7|
|3.22|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Type Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T008 The category purpose of the credit_<br>_transfer._<br>_AT-T001 The identification code of the Scheme._<br>_If the original transaction was sent according to_<br>_Annex V (Use of Extended Remittance_<br>_Information) of the SCT Rulebook (refer to_<br>_section ‘Inter-PSP payment with use of the_<br>_Extended Remittance Information option’ below),_<br>_then‘Local Instrument/Code’ must be populated_<br>_with "PERI" (Payment with Extended Remittance_<br>_Information)._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>PaymentTypeInformation27|
|3.23|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Payment Method|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Payment Method<br>Specifies the means of payment that will be used<br>to move the amount of money.<br>PmtMtd<br>PaymentMethod4Code|
|3.24|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Mandate Related Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Mandate Related Information<br>Provides further details of the mandate signed<br>between the creditor and the debtor.<br>MndtRltdInf<br>MandateRelatedInformation14|
|3.25|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Remittance Information|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T009 The Remittance Information sent by the_<br>_Originator to the Beneficiary in the Credit_<br>_Transfer Instruction or AT-T010 The_<br>_unstructured Remittance Information sent by the_<br>_Originator to the Beneficiary in the Credit_<br>_Transfer Instruction (in case of use of the_<br>_Extended Remittance Information (ERI) option in_<br>_the original SEPA Credit Transfer, AT-T011 The_<br>_structured Remittance Information sent by the_<br>_Originator to the Beneficiary in the SEPA Credit_<br>_Transfer Instruction, will NOT be transported_<br>_here._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|

<!-- page 266 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Reques**|**t for Status Update on a SCT Inquiry**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.26|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P006 The name of the Originator Reference_<br>_Party._<br>_AT-P007 The identification code of the_<br>_Originator Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr|
||||**Type**|Party40Choice|
|3.27|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P001 The name of the Originator._<br>_AT-P005 The address of the Originator._<br>_AT-P004 The Originator identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>Party40Choice|
|3.28|1..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>_AT-P003 The Proxy/Alias of the account of the_<br>_Originator._<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|3.29|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-D002 The BIC code of the Originator PSP._<br>Debtor Agent<br>Financial institution servicing an account for the<br>debtor.<br>DbtrAgt<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|3.30|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Debtor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Debtor Agent Account<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>DbtrAgtAcct<br>CashAccount38|
|3.31|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C002 The BIC code of the Beneficiary PSP_<br>Creditor Agent<br>Financial institution servicing an account for the<br>creditor.<br>CdtrAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|3.32|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Te**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>CashAccount38|
|3.33|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor|**yp**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E001 The name of the Beneficiary._<br>_AT-E004 The address of the Beneficiary._<br>_AT-E005 The Beneficiary identification code._<br>**_e(s)_** _Only 'Party' is allowed._<br>Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>Party40Choice|

<!-- page 267 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Reque**|**st for Status Update on a SCT Inquiry**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|3.34|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Creditor Account|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>_AT-E003 The Proxy/Alias of the account of the_<br>_Beneficiary._<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct|
||||**Type**|CashAccount38|
|3.35|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Ultimate Creditor|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-E007 The name of the Beneficiary Reference_<br>_Party._<br>_AT-E010 The identification code of the_<br>_Beneficiary Reference Party._<br>**_e(s)_** _Only 'Party' is allowed._<br>Ultimate Creditor<br>Ultimate party to which an amount of money is<br>due.<br>UltmtCdtr<br>|
||||**Type**|Party40Choice|
|3.36|0..1|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Original Transaction Reference<br>+++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 The purpose of the SEPA Credit_<br>_Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage:<br>Purpose is used by the end customers, that is<br>initiating party, (ultimate) debtor, (ultimate)<br>creditor to provide information concerning the<br>nature of the payment. Purpose is a content<br>element, which is not used for processing by any<br>of the agents involved in the payment chain.<br>Purp<br>Purpose2Choice|
|3.37|0..n|FITo FIPayment Status Request V03<br>+Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData|
||||**Type**|SupplementaryData1|
|4.0|0..n|FITo FIPayment Status Request V03<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 268 -->

- **2.21 Inter-PSP payment with use of the Extended Remittance Information option**

Annex V ‘Extended Remittance Information’ (ERI) to the SCT Rulebook (document EPC 152-18) describes this optional feature of the SCT scheme that can only be used between PSPs which have adhered to the option.

The ERI Option supports the transmission of one occurrence of 140 characters of Unstructured Remittance Information (AT-T010) and up to 999 occurrences of Structured Remittance Information (AT-T011) within a single SEPA Credit Transfer Instruction to allow the swift settlement of several payment obligations for the Originator.

### **2.21.1 Use of FI to FI Customer Credit Transfer (pacs.008.001.08)**

For making use of the ERI option, AT-T010 ‘The unstructured Remittance Information sent by the Originator to the Beneficiary in the Credit Transfer Instruction’ and ATT011 ‘The structured Remittance Information sent by the Originator to the Beneficiary in the Credit Transfer Instruction’ of the Annex V have to be used under index 2.137 ‘Remittance Information’ of the FI to FI Customer Credit Transfer (pacs.008.001.08) and the transactions have to be tagged “PERI” (Payment with Extended Remittance Information) in the ‘Local Instrument’ data element.

The message caters for bulk and single payment instructions.

**Important note:** Each of the structured occurrences must be limited to 280 characters between (and excluding) the <Strd> and </Strd> tags but including the opening and closing tags of the sub-elements. It is the duty of the system producing the Extended Remittance Information to manage and check the compliance of each occurrence with the 280 characters rule. If the description of one given document (e.g. an invoice) requires more than 280 characters, a second occurrence (or more) can be used, bearing the same invoice number as the first one.

**Note:** The Originator PSP must verify upfront if the Beneficiary PSP is an ERI Option Participant or not. The Originator PSP sends SEPA Credit Transfer Transactions containing ERI only to those Beneficiary PSPs that are ERI Option Participants.

**Note:** In case there is no arrangement for the concrete delivery and presentation of ERI between the Beneficiary PSP and the Beneficiary, the Beneficiary PSP must deliver only the received occurrence of 140 characters of unstructured Remittance Information in full and without alteration to the Beneficiary.

**Note:** The combination of ERI and non-ERI transactions in the same message is not allowed. It should be left to the Originator PSP to agree with the CSM, that the Originator PSP may send ERI and non-ERI transactions in the same message, even though the CSM would separate the ERI and non-ERI transactions to the Beneficiary PSP via different messages. This combination of ERI and non-ERI transactions is not reflected in the message description below.

<!-- page 269 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter**<br>|**-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|||Document|**XML Tag**<br>**Type**|Document<br>Document|
||1..1|FITo FICustomer Credit Transfer V08|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|FITo FICustomer Credit Transfer V08<br>Scope<br>The<br>FinancialInstitutionToFinancialInstitutionCustom<br>erCreditTransfer message is sent by the debtor<br>agent to the creditor agent, directly or through<br>other agents and/or a payment clearing and<br>settlement system. It is used to move funds from a<br>debtor account to a creditor.<br>FIToFICstmrCdtTrf<br>FIToFICustomerCreditTransferV08|
|1.0|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Group Header<br>Set of characteristics shared by all individual<br>transactions included in the message.<br>GrpHdr<br>GroupHeader93|
|1.1|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Message Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Message Identification<br>Point to point reference, as assigned by the<br>instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure<br>that MessageIdentification is unique per<br>instructed party for a pre-agreed period.<br>MsgId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.2|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Creation Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creation Date Time<br>Date and time at which the message was created.<br>CreDtTm<br>ISODateTime|
|1.3|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Batch Booking|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Batch Booking<br>Identifies whether a single entry per individual<br>transaction or a batch entry for the sum of the<br>amounts of all transactions within the group of a<br>message is requested.<br>Usage: Batch booking is used to request and not<br>order a possible batch booking.<br>BtchBookg<br>BatchBookingIndicator|
|1.4|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Number Of Transactions|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Number Of Transactions<br>Number of individual transactions contained in<br>the message.<br>NbOfTxs<br>Max15NumericText<br>[0-9]{1,15}|
|1.5|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Control Sum|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**|Control Sum<br>Total of all individual amounts included in the<br>message, irrespective of currencies.<br>CtrlSum<br>DecimalNumber<br>_17_<br>18|

<!-- page 270 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.6|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Total Interbank Settlement Amount|**_SEPA Usage Ru_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigi_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|**_le(s)_** _Mandatory_<br>_Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and_<br>_999999999999999.99 or less._<br>_The fractional part has a maximum of two digits._<br>Total Interbank Settlement Amount<br>Total amount of money moved between the<br>instructing agent and the instructed agent.<br>TtlIntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br>**_ts_**<br>_2_<br>18<br>_0.01_<br>**..** _999999999999999.99_|
|1.7|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Interbank Settlement Date|**_SEPA Rulebook_**<br>**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|_AT-T051 Settlement Date of the Credit Transfer._<br>**_le(s)_** _Mandatory._<br>Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>|
||||**Type**|ISODate|
|1.8|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Information<br>Specifies the details on how the settlement of the<br>transaction(s) between the instructing agent and<br>the instructed agent is completed.<br>SttlmInf|
||||<br>**Type**|SettlementInstruction7|
|1.9|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Settlement Method|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**|**_le(s)_** _Only "CLRG", "INGA" and "INDA" are allowed._<br>Settlement Method<br>Method used to settle the (batch of) payment<br>instructions.|
||||**XML Tag**|SttlmMtd|
||||**Type**|SettlementMethod1Code|
||||**_SEPA Code Res_**|**_trictions_**|
||||**_CLRG_**|_ClearingSystem_|
|||||_Settlement is done through a payment clearing_<br>_system._|
||||**_INDA_**|_InstructedAgent_<br>_Settlement is done by the agent instructed to_<br>_execute a payment instruction._|
||||**_INGA_**|_InstructingAgent_<br>_Settlement is done by the agent instructing and_<br>_forwarding the payment to the next party in the_<br>_payment chain._|
|1.10|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Settlement Account|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Only ‘Identification’ is allowed._<br>Settlement Account<br>A specific purpose account used to post debit and<br>credit entries as a result of the transaction.<br>SttlmAcct|
||||**Type**|CashAccount38|
|1.11|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Clearing System|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing System<br>Specification of a pre-agreed offering between<br>clearing agents or the channel through which the<br>payment instruction is processed.<br>ClrSys<br>|
||||**Type**|ClearingSystemIdentification3Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 271 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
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

<!-- page 272 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.19|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Settlement Information<br>+++Third Reimbursement Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Third Reimbursement Agent Account<br>Unambiguous identification of the account of the<br>third reimbursement agent account at its servicing<br>agent in the payment chain.<br>ThrdRmbrsmntAgtAcct<br>|
||||**Type**|CashAccount38|
|1.20|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _‘Payment Type Information’ must be present in_<br>_either ‘Group Header’ or ‘Credit Transfer_<br>_Transaction Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation28|
|1.21|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty|
||||**Type**|Priority2Code|
|1.22|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl|
||||**Type**|ClearingChannel2Code|
|1.23|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Mandatory_<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl|
||||**Type**|ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|1.24|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level<br>++++Code|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|_AT-T001 The identification code of the Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code<br>Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br><br>|
||||**_SEPA Length_**|_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_|
|||||_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|1.25|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 273 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|
|1.26|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Usage Rule(s)_** _Mandatory._<br>**ISO Name**<br>Local Instrument<br>**ISO Definition**<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>**XML Tag**<br>LclInstrm<br>**Type**<br>LocalInstrument2Choice|
||1..1||**XML Tag**<br>xs:choice|
|1.27|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**_SEPA Usage Rule(s)_** _Only "PERI" is allowed._<br>_The mixing of "PERI" with other 'Local_<br>_Instrument' values is not allowed in the same_<br>_message, unless bilaterally agreed between_<br>_Originator PSP and CSM._<br>**ISO Name**<br>Code<br>**ISO Definition**<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalLocalInstrument1Code<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
||||**_SEPA Code Restrictions_**|
||||**_PERI_**<br>_PaymentWithERI_<br>_Credit transfer contains Extended Remittance_<br>_Information (ERI) as defined within the_<br>_applicable scheme._|
|1.28|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>Proprietary<br>**ISO Definition**<br>Specifies the local instrument, as a proprietary<br>code.<br>**XML Tag**<br>Prtry<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35|
|1.29|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Length_**<br>_1_<br>_.._ _35_<br>**_SEPA Rulebook_**<br>_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>**_SEPA Usage Rule(s)_** _Depending on the agreement between the_<br>_Originator and the Originator PSP, ‘Category_<br>_Purpose’ may be forwarded to the Beneficiary_<br>_PSP._<br>**ISO Name**<br>Category Purpose<br>**ISO Definition**<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>**XML Tag**<br>CtgyPurp<br>**Type**<br>CategoryPurpose1Choice|
||1..1||**XML Tag**<br>xs:choice|
|1.30|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|<br><br>**ISO Name**<br>Code<br>**ISO Definition**<br>Category purpose, as published in an external<br>category purpose code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalCategoryPurpose1Code<br>**ISO Length**<br>1<br>**..** 4<br>**_SEPA Length_**<br>_1_<br>_.._ _4_|

<!-- page 274 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|1.31|1..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Category purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|1.32|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Instructing Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed_<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt<br>BranchAndFinancialInstitutionIdentification6|
|1.33|0..1|FITo FICustomer Credit Transfer V08<br>+Group Header<br>++Instructed Agent|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_le(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt<br>BranchAndFinancialInstitutionIdentification6|
|2.0|1..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Credit Transfer Transaction Information<br>Set of elements providing information specific to<br>the individual credit transfer(s).<br>CdtTrfTxInf<br>CreditTransferTransaction39|
|2.1|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Payment Identification<br>Set of elements used to reference a payment<br>instruction.<br>PmtId|
||||**Type**|PaymentIdentification7|
|2.2|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Instruction Identification|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Instruction Identification<br>Unique identification, as assigned by an<br>instructing party for an instructed party, to<br>unambiguously identify the instruction.<br>Usage: The instruction identification is a point to<br>point reference that can be used between the<br>instructing party and the instructed party to refer<br>to the individual instruction. It can be included in<br>several messages related to the instruction.<br>InstrId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 275 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.3|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++End To End Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|_AT-T014 The Originator’s reference of the SEPA_<br>_Credit Transfer Transaction._<br>**_(s)_** _A customer reference that must be passed on in_<br>_the end-to-end chain. In the event that no_<br>_reference was given, "NOTPROVIDED" must be_<br>_used._<br>End To End Identification<br>Unique identification, as assigned by the<br>initiating party, to unambiguously identify the<br>transaction. This identification is passed on,<br>unchanged, throughout the entire end-to-end<br>chain.<br>Usage: The end-to-end identification can be used<br>for reconciliation or to link tasks relating to the<br>transaction. It can be included in several<br>messages related to the transaction.|
||||**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Usage: In case there are technical limitations to<br>pass on multiple references, the end-to-end<br>identification must be passed on throughout the<br>entire end-to-end chain.<br>EndToEndId<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.4|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Transaction Identification|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**|_AT-T054 The Originator PSP’s reference of the_<br>_SEPA Credit Transfer Transaction._<br>**_(s)_** _Mandatory._<br>_Must contain a reference that is meaningful to_<br>_the Originator’s PSP and is unique over time._<br>Transaction Identification<br>Unique identification, as assigned by the first<br>instructing agent, to unambiguously identify the<br>transaction that is passed on, unchanged,<br>throughout the entire interbank chain.<br>Usage: The transaction identification can be used<br>for reconciliation, tracking or to link tasks<br>relating to the transaction on the interbank level.<br>Usage: The instructing agent has to make sure<br>that the transaction identification is unique for a<br>pre-agreed period.<br>TxId<br>Max35Text<br>1<br>**..** 35|
||||**_SEPA Length_**|_1_<br>_.._ _35_|
|2.5|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++UETR|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|UETR<br>Universally unique identifier to provide an end-<br>to-end reference of a payment transaction.<br>UETR<br>UUIDv4Identifier<br>[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-<br>f0-9]{3}-[a-f0-9]{12}|
|2.6|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Identification<br>+++Clearing System Reference|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Clearing System Reference<br>Unique reference, as assigned by a clearing<br>system, to unambiguously identify the<br>instruction.<br>ClrSysRef<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 276 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.7|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|**_(s)_** _‘Payment Type Information’ must be present in_<br>_either ‘Group Header’ or ‘Credit Transfer_<br>_Transaction Information’._<br>Payment Type Information<br>Set of elements used to further specify the type of<br>transaction.<br>PmtTpInf<br>|
||||**Type**|PaymentTypeInformation28|
|2.8|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Instruction Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the instruction.<br>InstrPrty<br>Priority2Code|
|2.9|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Clearing Channel|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Clearing Channel<br>Specifies the clearing channel to be used to<br>process the payment instruction.<br>ClrChanl<br>ClearingChannel2Code|
|2.10|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Service Level|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>_Only one occurrence is allowed._<br>Service Level<br>Agreement under which or rules under which the<br>transaction should be processed.<br>SvcLvl<br>ServiceLevel8Choice|
||1..1||**XML Tag**|xs:choice|
|2.11|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Service Level|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**|_AT-T001 The identification code of the SEPA_<br>_electronic credit transfer Scheme._<br>**_(s)_** _Only "SEPA" is allowed._<br>Code|
|||++++Code|**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Specifies a pre-agreed service or level of service<br>between the parties, as published in an external<br>service level code list.<br>Cd<br>ExternalServiceLevel1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SEPA_**|_SingleEuroPaymentsArea_|
|||||_Payment must be executed following the Single_<br>_Euro Payments Area scheme._|
|2.12|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Service Level<br>++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>|Proprietary<br>Specifies a pre-agreed service or level of service<br>between the parties, as a proprietary code.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br><br>|
|2.13|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Local Instrument|**_SEPA Length_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_1_<br>_.._ _35_<br>**_(s)_** _Mandatory._<br>Local Instrument<br>User community specific instrument.<br>Usage: This element is used to specify a local<br>instrument, local clearing option and/or further<br>qualify the service or service level.<br>LclInstrm|
||||**Type**|LocalInstrument2Choice|
||1..1||**XML Tag**|xs:choice|

<!-- page 277 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|
|2.14|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Code|**_SEPA Usage Rule(s)_** _Only "PERI" is allowed._<br>_The mixing of "PERI" with other 'Local_<br>_Instrument' values is not allowed in the same_<br>_message, unless bilaterally agreed between_<br>_Originator PSP and CSM._<br>**ISO Name**<br>Code<br>**ISO Definition**<br>Specifies the local instrument, as published in an<br>external local instrument code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalLocalInstrument1Code<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|
||||**_SEPA Code Restrictions_**<br><br>|
||||**_PERI_**<br>_PaymentWithERI_<br>_Credit transfer contains Extended Remittance_<br>_Information (ERI) as defined within the_<br>_applicable scheme._|
|2.15|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Local Instrument<br>++++Proprietary|**ISO Name**<br>Proprietary<br>**ISO Definition**<br>Specifies the local instrument, as a proprietary<br>code.<br>**XML Tag**<br>Prtry<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br> <br><br>|
|2.16|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Category Purpose|**_SEPA Length_**<br>_1_<br>_.._ _35_<br>**_SEPA Rulebook_**<br>_AT-T008 Category purpose of the Credit_<br>_Transfer._<br>**_SEPA Usage Rule(s)_** _Depending on the agreement between the_<br>_Originator and the Originator PSP, ‘Category_<br>_Purpose’ may be forwarded to the Beneficiary_<br>_PSP._<br>**ISO Name**<br>Category Purpose<br>**ISO Definition**<br>Specifies the high level purpose of the instruction<br>based on a set of pre-defined categories.<br>Usage: This is used by the initiating party to<br>provide information concerning the processing of<br>the payment. It is likely to trigger special<br>processing by any of the agents involved in the<br>payment chain.<br>**XML Tag**<br>CtgyPurp<br>**Type**<br>CategoryPurpose1Choice|
||1..1||**XML Tag**<br>xs:choice|
|2.17|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Code|**ISO Name**<br>Code<br>**ISO Definition**<br>Category purpose, as published in an external<br>category purpose code list.<br>**XML Tag**<br>Cd<br>**Type**<br>ExternalCategoryPurpose1Code<br>**ISO Length**<br>1<br>**..** 4<br>**_SEPA Length_**<br>_1_<br>_.._ _4_|
|2.18|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Payment Type Information<br>+++Category Purpose<br>++++Proprietary|**ISO Name**<br>Proprietary<br>**ISO Definition**<br>Category purpose, in a proprietary form.<br>**XML Tag**<br>Prtry<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br>**_SEPA Length_**<br>_1_<br>_.._ _35_|

<!-- page 278 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.19|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Interbank Settlement Amount|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|_AT-T002 Amount of the SEPA Credit Transfer in_<br>_Euro._<br>**_(s)_** _Only ‘EUR’ is allowed._<br>_Amount must be 0.01 or more and 999999999.99_<br>_or less._<br>_The fractional part has a maximum of two digits._<br>Interbank Settlement Amount<br>Amount of money moved between the instructing<br>agent and the instructed agent.<br>IntrBkSttlmAmt<br>ActiveCurrencyAndAmount<br> <br>_2_<br>18<br>_0.01_<br>**..** _999999999.99_|
|2.20|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Interbank Settlement Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Interbank Settlement Date<br>Date on which the amount of money ceases to be<br>available to the agent that owes it and when the<br>amount of money becomes available to the agent<br>to which it is due.<br>IntrBkSttlmDt<br>ISODate|
|2.21|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Priority|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Priority<br>Indicator of the urgency or order of importance<br>that the instructing party would like the instructed<br>party to apply to the processing of the settlement<br>instruction.<br>SttlmPrty|
||||**Type**|Priority3Code|
|2.22|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Time Indication|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Time Indication<br>Provides information on the occurred settlement<br>time(s) of the payment transaction.<br>SttlmTmIndctn|
||||**Type**|SettlementDateTimeIndication1|
|2.23|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Settlement Time Request|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Settlement Time Request<br>Provides information on the requested settlement<br>time(s) of the payment instruction.<br>SttlmTmReq|
||||**Type**|SettlementTimeRequest2|
|2.24|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Acceptance Date Time|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Acceptance Date Time<br>Point in time when the payment order from the<br>initiating party meets the processing conditions of<br>the account servicing agent. This means that the<br>account servicing agent has received the payment<br>order and has applied checks such as<br>authorisation, availability of funds.<br>AccptncDtTm<br>ISODateTime|
|2.25|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Pooling Adjustment Date|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Pooling Adjustment Date<br>Date used for the correction of the value date of a<br>cash pool movement that has been posted with a<br>different value date.<br>PoolgAdjstmntDt<br>ISODate|

<!-- page 279 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inte**|**r-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.26|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructed Amount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**<br>**TotalDigits**<br>**_SEPA Inclusive_**|Instructed Amount<br>Amount of money to be moved between the<br>debtor and creditor, before deduction of charges,<br>expressed in the currency as ordered by the<br>initiating party.<br>Usage: This amount has to be transported<br>unchanged through the transaction chain.<br>InstdAmt<br>ActiveOrHistoricCurrencyAndAmount<br>_5_<br>18<br>_0_<br>**..**|
|2.27|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Exchange Rate|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**_SEPA FractDigits_**|Exchange Rate<br>Factor used to convert an amount from one<br>currency into another. This reflects the price at<br>which one currency was bought with another<br>currency.<br>XchgRate<br>BaseOneRate<br>_10_|
||||**TotalDigits**|11|
|2.28|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Charge Bearer|**_SEPA Usage Rule(_**<br>**ISO Name**<br>**ISO Definition**|**_s)_** _Only "SLEV" is allowed._<br>Charge Bearer<br>Specifies which party/parties will bear the<br>charges associated with the processing of the<br>payment transaction.|
||||**XML Tag**<br>**Type**<br>**_SEPA Code Restric_**<br>**_SLEV_**|ChrgBr<br>ChargeBearerType1Code<br>**_tions_**<br>_FollowingServiceLevel_|
|||||_Charges are to be applied following the rules_<br>_agreed in the service level and/or scheme._|
|2.29|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Charges Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Charges Information<br>Provides information on the charges to be paid by<br>the charge bearer(s) related to the payment<br>transaction.<br>ChrgsInf<br>|
||||**Type**|Charges7|
|2.30|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 1|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Previous Instructing Agent 1<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt1<br>|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.31|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Previous Instructing Agent 1Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt1Acct|
||||**Type**|CashAccount38|
|2.32|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 2|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 2<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt2<br>BranchAndFinancialInstitutionIdentification6|
|2.33|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 2Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt2Acct<br>CashAccount38|
|2.34|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Previous Instructing Agent 3<br>Agent immediately prior to the instructing agent.<br>PrvsInstgAgt3<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 280 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.35|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Previous Instructing Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|<br>Previous Instructing Agent 3Account<br>Unambiguous identification of the account of the<br>previous instructing agent at its servicing agent in<br>the payment chain.<br>PrvsInstgAgt3Acct<br>|
||||**Type**|CashAccount38|
|2.36|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructing Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructing Agent<br>Agent that instructs the next party in the chain to<br>carry out the (set of) instruction(s).<br>InstgAgt|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|2.37|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instructed Agent|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only 'BICFI' is allowed._<br>Instructed Agent<br>Agent that is instructed by the previous party in<br>the chain to carry out the (set of) instruction(s).<br>InstdAgt|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.38|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 1|**ISO Name**<br>**ISO Definition**|Intermediary Agent 1<br>Agent between the debtor's agent and the<br>creditor's agent.|
|||||Usage: If more than one intermediary agent is<br>present, then IntermediaryAgent1 identifies the<br>agent between the DebtorAgent and the<br>IntermediaryAgent2.<br>|
||||**XML Tag**|IntrmyAgt1|
||||<br>**Type**|BranchAndFinancialInstitutionIdentification6|
|2.39|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 1Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 1Account<br>Unambiguous identification of the account of the<br>intermediary agent 1 at its servicing agent in the<br>payment chain.<br>IntrmyAgt1Acct|
||||**Type**|CashAccount38|
|2.40|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 2|**ISO Name**<br>**ISO Definition**|Intermediary Agent 2<br>Agent between the debtor's agent and the<br>creditor's agent.|
|||||Usage: If more than two intermediary agents are<br>present, then IntermediaryAgent2 identifies the<br>agent between the IntermediaryAgent1 and the<br>IntermediaryAgent3.<br>|
||||**XML Tag**|IntrmyAgt2|
||||**Type**|BranchAndFinancialInstitutionIdentification6|
|2.41|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 2Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Intermediary Agent 2Account<br>Unambiguous identification of the account of the<br>intermediary agent 2 at its servicing agent in the<br>payment chain.<br>IntrmyAgt2Acct|
||||**Type**|CashAccount38|
|2.42|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 3|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 3<br>Agent between the debtor's agent and the<br>creditor's agent.<br>Usage: If IntermediaryAgent3 is present, then it<br>identifies the agent between the<br>IntermediaryAgent 2 and the CreditorAgent.<br>IntrmyAgt3<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 281 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.43|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Intermediary Agent 3Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Intermediary Agent 3Account<br>Unambiguous identification of the account of the<br>intermediary agent 3 at its servicing agent in the<br>payment chain.<br>IntrmyAgt3Acct<br>CashAccount38|
|2.44|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Ultimate Debtor<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>UltmtDbtr<br>PartyIdentification135|
|2.45|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-P006 Name of the Originator Reference_<br>_Party._<br>**_e(s)_** _‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.46|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Postal Address|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.47|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P007 Identification code of the Originator_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.48|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘AnyBIC', 'LEI’ and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId|
||||**Type**|OrganisationIdentification29|
|2.49|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|
|2.50|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.51|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|

<!-- page 282 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.52|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Initiating Party|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Initiating Party<br>Party that initiates the payment.<br>Usage: This can be either the debtor or a party<br>that initiates the credit transfer on behalf of the<br>debtor.<br>InitgPty<br>PartyIdentification135|
|2.53|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**T**|Debtor<br>Party that owes an amount of money to the<br>(ultimate) creditor.<br>Dbtr<br>PtIdtifiti135|
|2.54|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Name|**ype**<br>**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|aryencaon<br>_AT-P001 Name of the Originator._<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.55|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-P005 Address of the Originator (only_<br>_mandatory when the Originator PSP or the_<br>_Beneficiary PSP is located in a non-EEA SEPA_<br>_country or territory)._<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden. The use of ‘Country’ is_<br>_mandatory when either the Debtor Agent or_<br>_Creditor Agent is located in a non-EEA SEPA_<br>_country or territory._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.56|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.57|0..1|<br>FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 283 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.58|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.59|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.60|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_16_|
|2.61|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Building Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.62|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_..70_|
|2.63|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Post Box|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|<br>Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.64|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Room|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.65|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.66|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 284 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.67|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Town Location Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.68|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.69|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_..35_|
|2.70|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>|<br>Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>|
|||++++Country|**Pattern**|[A-Z]{2,2}|
|2.71|0..2|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_le(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.72|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-P004 The Originator Identification Code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.73|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML T**|**_le(s)_** _Either ‘AnyBIC’, 'LEI' and/or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OId|
||||**ag**<br>**Type**|rg<br>OrganisationIdentification29|
|2.74|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Ru_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_le(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||<br>**Type**|PersonIdentification13|
|2.75|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|

<!-- page 285 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.76|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|
|2.77|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory_<br>Debtor Account<br>Unambiguous identification of the account of the<br>debtor to which a debit entry will be made as a<br>result of the transaction.<br>DbtrAcct<br>CashAccount38|
|2.78|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id<br>|
||||**Type**|AccountIdentification4Choice|
||1..1||**XML Tag**|xs:choice|
|2.79|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Identification<br>++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|_AT-D001 The IBAN of the account of the_<br>_Originator._<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier<br>[A-Z]{2,2}[0-9]{2,2}[a-zA-Z0-9]{1,30}|
|2.80|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr|
||||**Type**|GenericAccountIdentification1|
|2.81|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Type<br>Specifies the nature, or use of the account.<br>Tp<br>|
|||+++Type|**Type**|CashAccountType2Choice|
|2.82|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|

<!-- page 286 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|
|2.83|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Name|**ISO Name**<br>Name<br>**ISO Definition**<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>**XML Tag**<br>Nm<br>**Type**<br>Max70Text<br>**ISO Length**<br>1<br>**..** 70<br> <br><br>|
||||**_SEPA Length_**<br>_1_<br>_.._ _70_|
|2.84|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Account<br>+++Proxy|**_SEPA Rulebook_**<br>_AT-P003 The Proxy/alias of the account of the_<br>_Originator._<br>**_SEPA Usage Rule(s)_** _AT-P003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned._<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>**ISO Name**<br>Proxy<br>**ISO Definition**<br>Specifies an alternate assumed name for the<br>identification of the account.|
||||**XML Tag**<br>Prxy<br>**Type**<br>ProxyAccountIdentification1|
|2.85|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Agent|**_SEPA Rulebook_**<br>_AT-D002 The BIC code of the Originator PSP._<br>**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Debtor Agent<br>**ISO Definition**<br>Financial institution servicing an account for the<br>debtor.<br>**XML Tag**<br>DbtrAgt<br><br>|
||||**Type**<br>BranchAndFinancialInstitutionIdentification6|
|2.86|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Debtor Agent Account|**ISO Name**<br>Debtor Agent Account<br>**ISO Definition**<br>Unambiguous identification of the account of the<br>debtor agent at its servicing agent in the payment<br>chain.<br>**XML Tag**<br>DbtrAgtAcct|
||||<br><br>**Te**<br>CashAccount38|
|2.87|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Agent|**yp**<br><br>**_SEPA Rulebook_**<br>_AT-C002 The BIC code of the Beneficiary PSP._<br>**_SEPA Usage Rule(s)_** _Only 'BICFI' is allowed._<br>**ISO Name**<br>Creditor Agent<br>**ISO Definition**<br>Financial institution servicing an account for the<br>creditor.<br>**XML Tag**<br>CdtrAgt<br>**Type**<br>BranchAndFinancialInstitutionIdentification6|

<!-- page 287 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.88|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Agent Account|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor Agent Account<br>Unambiguous identification of the account of the<br>creditor agent at its servicing agent to which a<br>credit entry will be made as a result of the<br>payment transaction.<br>CdtrAgtAcct<br>CashAccount38|
|2.89|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Creditor<br>Party to which an amount of money is due.<br>Cdtr<br>PartyIdentification135|
|2.90|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Name|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-E001 Name of the Beneficiary._<br>**_(s)_** _Mandatory._<br>_‘Name’ is limited to 70 characters in length._<br>Name<br>Name by which a party is known and which is<br>usually used to identify that party.<br>Nm<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _70_|
|2.91|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E004 The address of the Beneficiary._<br>**_(s)_** _STRUCTURED ADDRESS: Usage is_<br>_recommended. 'Town Name’ and ‘Country’ are_<br>_mandatory. ‘Address Line’ is not allowed. It is_<br>_recommended to provide as many structured_<br>_elements as possible._<br>_HYBRID ADDRESS: 'Town Name’ and_<br>_‘Country’ are mandatory. At least one_<br>_occurrence of ‘Address line’ is mandatory._<br>_UNSTRUCTURED ADDRESS (As of 22_<br>_November 2026, only the use of structured and_<br>_hybrid addresses will be allowed - based on_<br>_available information at the moment of_<br>_publication): At least one occurrence of ‘Address_<br>_line’ is mandatory. ‘Postal Address’ sub-_<br>_elements other than ‘Address Line’ and_<br>_‘Country’ are forbidden._<br>Postal Address<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>PstlAdr<br>PostalAddress24|
|2.92|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++AddressType|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Address Type<br>Identifies the nature of the postal address.<br>AdrTp<br>AddressType3Choice|
|2.93|0..1|<br>FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Department<br>Identification of a division of a large organisation<br>or building.<br>Dept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.94|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Sub Department|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Sub Department<br>Identification of a sub-division of a large<br>organisation or building.<br>SubDept<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|

<!-- page 288 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.95|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Street Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Street Name<br>Name of a street or thoroughfare.<br>StrtNm<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.96|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Building Number|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Number<br>Number that identifies the position of a building<br>on a street.<br>BldgNb<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.97|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Building Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Building Name<br>Name of the building or house.<br>BldgNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.98|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Floor|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Floor<br>Floor or storey within a building.<br>Flr<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.99|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Post Box|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Box<br>Numbered box in a post office, assigned to a<br>person or organisation, where letters are kept<br>until called for.<br>PstBx<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.100|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Room|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Room<br>Building room number.<br>Room<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.101|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Post Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Post Code<br>Identifier consisting of a group of letters and/or<br>numbers that is added to a postal address to assist<br>the sorting of mail.<br>PstCd<br>Max16Text<br>1<br>**..** 16<br>_1_<br>_.._ _16_|
|2.102|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Town Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Town Name<br>Name of a built-up area, with defined boundaries,<br>and a local government.<br>TwnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_35_|
|2.103|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Town Location Name|<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_.._ <br>Town Location Name<br>Specific location name within the town.<br>TwnLctnNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 289 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.104|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++District Name|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|District Name<br>Identifies a subdivision within a country sub-<br>division.<br>DstrctNm<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.105|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Country Sub Division|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Country Sub Division<br>Identifies a subdivision of a country such as state,<br>region, county.<br>CtrySubDvsn<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.106|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Country|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country<br>Nation with its own government.<br>Ctry<br>CountryCode<br>[A-Z]{2,2}|
|2.107|0..2|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Postal Address<br>++++Address Line|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_e(s)_** _Up to two occurrences are allowed._<br>Address Line<br>Information that locates and identifies a specific<br>address, as defined by postal services, presented<br>in free format text.<br>AdrLine<br>Max70Text<br>1<br>**..** 70<br>_1_<br>_.._ _70_|
|2.108|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|_AT-E005 Beneficiary Identification Code._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id|
||||<br>**Type**|Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.109|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_e(s)_** _Either ‘AnyBIC’, 'LEI' or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|2.110|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rul_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_e(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId|
||||<br>**Type**|PersonIdentification13|
|2.111|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.112|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls<br>Contact4|

<!-- page 290 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.113|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory_<br>Creditor Account<br>Unambiguous identification of the account of the<br>creditor to which a credit entry will be posted as a<br>result of the payment transaction.<br>CdtrAcct<br>CashAccount38|
|2.114|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _Only IBAN is allowed._<br>Identification<br>Unique and unambiguous identification for the<br>account between the account owner and the<br>account servicer.<br>Id|
||||**Type**|AccountIdentification4Choice|
||1..1||**XML Tag**|xs:choice|
|2.115|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Identification<br>++++IBAN|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-C001 The IBAN of the account of the_<br>_Beneficiary._<br>IBAN<br>International Bank Account Number (IBAN) -<br>identifier used internationally by financial<br>institutions to uniquely identify the account of a<br>customer. Further specifications of the format and<br>content of the IBAN can be found in the standard<br>ISO 13616 "Banking and related financial<br>services - International Bank Account Number<br>(IBAN)" version 1997-10-01, or later revisions.<br>IBAN<br>IBAN2007Identifier|
||||**Pattern**|[A-Z]{2,2}[0-9]{2,2}[a-zA-Z0-9]{1,30}|
|2.116|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Identification<br>++++Other|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Other<br>Unique identification of an account, as assigned<br>by the account servicer, using an identification<br>scheme.<br>Othr|
||||**Type**|GenericAccountIdentification1|
|2.117|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>|Type<br>Specifies the nature, or use of the account.<br>Tp<br>|
|||+++Type|**Type**|CashAccountType2Choice|
|2.118|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Currency|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Currency<br>Identification of the currency in which the<br>account is held.<br>Usage: Currency should only be used in case one<br>and the same account number covers several<br>currencies<br>and the initiating party needs to identify which<br>currency needs to be used for settlement on the<br>account.<br>Ccy<br>ActiveOrHistoricCurrencyCode<br>[A-Z]{3,3}|

<!-- page 291 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|
|2.119|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Name|**ISO Name**<br>Name<br>**ISO Definition**<br>Name of the account, as assigned by the account<br>servicing institution, in agreement with the<br>account owner in order to provide an additional<br>means of identification of the account.<br>Usage: The account name is different from the<br>account owner name. The account name is used<br>in certain user communities to provide a means of<br>identifying the account, in addition to the account<br>owner's identity and the account number.<br>**XML Tag**<br>Nm<br>**Type**<br>Max70Text<br>**ISO Length**<br>1<br>**..** 70<br>**_SEPA Length_**<br>_1_<br>_.._ _70_|
|2.120|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Creditor Account<br>+++Proxy|**_SEPA Rulebook_**<br>_AT-E003 The Proxy/alias of the account of the_<br>_Beneficiary._<br>**_SEPA Usage Rule(s)_** _AT-E003 can only be provided here under the_<br>_condition that the Originator is given the_<br>_possibility to validate the IBAN linked to that_<br>_Alias/Proxy, prior to the authentication of the_<br>_instruction unless the Originator and the_<br>_Originator PSP agreed upfront on another_<br>_arrangement (e.g., through an amendment of the_<br>_general terms and conditions)._<br>_Furthermore, the Originator PSP must have an_<br>_agreement with the Originator and the_<br>_Beneficiary PSP with the Beneficiary in relation_<br>_to the treatment and the use of the data provided_<br>_under such Alias/Proxy i.e. whether it is to be_<br>_used for the purpose to initiate the transaction_<br>_and/or to forward it to the Beneficiary PSP and/_<br>_or the Beneficiary concerned._<br>_Sub-element ’Identification’ is limited to 320_<br>_characters in length._<br>**ISO Name**<br>Proxy<br>**ISO Definition**<br>Specifies an alternate assumed name for the<br>identification of the account.|
||||**XML Tag**<br>Prxy<br>**Type**<br>ProxyAccountIdentification1|
|2.121|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor|**ISO Name**<br>Ultimate Creditor<br>**ISO Definition**<br>Ultimate party to which an amount of money is<br>due.<br>**XML Tag**<br>UltmtCdtr<br>**Type**<br>PartyIdentification135|
|2.122|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Name|**_SEPA Rulebook_**<br>_AT-E007 Name of the Beneficiary Reference_<br>_Party._<br>**_SEPA Usage Rule(s)_** _‘Name’ is limited to 70 characters in length._<br>**ISO Name**<br>Name<br>**ISO Definition**<br>Name by which a party is known and which is<br>usually used to identify that party.<br>**XML Tag**<br>Nm<br>**Type**<br>Max140Text<br>**ISO Length**<br>1<br>**..** 140<br>**_SEPA Lh_**<br>_1_<br>_70_|
|2.123|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Postal Address|**_engt_**<br><br>_.._ <br>**ISO Name**<br>Postal Address<br>**ISO Definition**<br>Information that locates and identifies a specific<br>address, as defined by postal services.<br>**XML Tag**<br>PstlAdr<br>**Type**<br>PostalAddress24|

<!-- page 292 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.124|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Identification|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-E010 Identification code of the Beneficiary_<br>_Reference Party._<br>Identification<br>Unique and unambiguous identification of a<br>party.<br>Id<br>Party38Choice|
||1..1||**XML Tag**|xs:choice|
|2.125|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Identification<br>++++Organisation Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Either ‘AnyBIC', 'LEI’ or one occurrence of_<br>_‘Other’ is allowed._<br>Organisation Identification<br>Unique and unambiguous way to identify an<br>organisation.<br>OrgId<br>OrganisationIdentification29|
|2.126|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Identification<br>++++Private Identification|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Either ‘Date and Place of Birth’ or one_<br>_occurrence of ‘Other’ is allowed._<br>Private Identification<br>Unique and unambiguous identification of a<br>person, for example a passport.<br>PrvtId<br>PersonIdentification13|
|2.127|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Country Of Residence|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**Pattern**|Country Of Residence<br>Country in which a person resides (the place of a<br>person's home). In the case of a company, it is the<br>country from which the affairs of that company<br>are directed.<br>CtryOfRes<br>CountryCode<br>[A-Z]{2,2}|
|2.128|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Ultimate Creditor<br>+++Contact Details|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Contact Details<br>Set of elements used to indicate how to contact<br>the party.<br>CtctDtls|
||||**Type**|Contact4|
|2.129|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instruction For Creditor Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Instruction For Creditor Agent<br>Further information related to the processing of<br>the payment instruction, provided by the<br>initiating party, and intended for the creditor<br>agent.<br>InstrForCdtrAgt|
||||**Type**|InstructionForCreditorAgent1|
|2.130|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Instruction For Next Agent|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Instruction For Next Agent<br>Further information related to the processing of<br>the payment instruction that may need to be acted<br>upon by the next agent.<br>Usage: The next agent may not be the creditor<br>agent.<br>The instruction can relate to a level of service,<br>can be an instruction that has to be executed by<br>the agent, or can be information required by the<br>next agent.<br>InstrForNxtAgt<br>InstructionForNextAgent1|

<!-- page 293 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.131|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Purpose|**_SEPA Rulebook_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T007 Purpose of the Credit Transfer._<br>Purpose<br>Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers,<br>that is initiating party, (ultimate) debtor,<br>(ultimate) creditor to provide information<br>concerning the nature of the payment. Purpose is<br>a content element, which is not used for<br>processing by any of the agents involved in the<br>payment chain.<br>Purp<br>Purpose2Choice|
||1..1||**XML Tag**|xs:choice|
|2.132|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Purpose<br>+++Code|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Code<br>Underlying reason for the payment transaction, as<br>published in an external purpose code list.<br>Cd<br>ExternalPurpose1Code<br>1<br>**..** 4<br>_1_<br>_.._ _4_|
|2.133|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Purpose<br>+++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Purpose, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.134|0..<br>10|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Regulatory Reporting|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Regulatory Reporting<br>Information needed due to regulatory and<br>statutory requirements.<br>RgltryRptg<br>RegulatoryReporting3|
|2.135|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Tax|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Tax<br>Provides details on the tax.<br>Tax<br>TaxInformation8|
|2.136|0..<br>10|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Related Remittance Information|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Related Remittance Information<br>Provides information related to the handling of<br>the remittance information by any of the agents in<br>the transaction processing chain.<br>RltdRmtInf|
||||**Type**|RemittanceLocation7|
|2.137|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Mandatory._<br>Remittance Information<br>Information supplied to enable the matching of<br>an entry with the items that the transfer is<br>intended to settle, such as commercial invoices in<br>an accounts' receivable system.<br>RmtInf<br>RemittanceInformation16|

<!-- page 294 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.138|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Unstructured|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|_AT-T010 The unstructured Remittance_<br>_Information sent by the Originator to the_<br>_Beneficiary in the Credit Transfer Instruction._<br>**_(s)_** _If the commercial trade name of the payee is_<br>_different from its legal name (AT-E001 The name_<br>_of the Beneficiary), then the commercial trade_<br>_name must be provided here. The location of_<br>_where the transaction took place (if different_<br>_from AT-E004 The address of the Beneficiary) as_<br>_well as the transaction date and time can also be_<br>_provided here. Each piece of information must be_<br>_followed by a slash to clearly differentiate from_<br>_the other information included under this data_<br>_element (a special character other than a slash_<br>_can be used instead (e.g., “+”) in case the slash_<br>_is used for other purposes). [Example: The_<br>_Shopping Paradise/Boulevard des Marchands_<br>_123/2020-12-24T11:37/Purchase Nr_<br>_1234567890AZ - Merry Christmas.] For further_<br>_information, please refer to “EPC088-22 EPC_<br>_Guidance Document – Improve Transparency for_<br>_Retail Payment End-Users”._<br>Unstructured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in an<br>unstructured form.<br>Ustrd<br>Max140Text<br>1<br>**..** 140<br>_1_<br>_.._ _140_|
|2.139|1..<br>999|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**_SEPA Rulebook_**<br>**_SEPA Usage Rule_**<br>**_SEPA Format_**<br>**_Rule(s)_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|_AT-T011 The structured Remittance Information_<br>_sent by the Originator to the Beneficiary in the_<br>_Credit Transfer Instruction._<br>**_(s)_** _Mandatory._<br>_Up to 999 occurrences of ‘Structured’ are_<br>_allowed._<br>_All information provided under ‘Structured’ in_<br>_the pain.001 (with ERI) message must also be_<br>_reflected here._<br>_In each occurence of ‘Structured’ the tags and_<br>_the data within the ‘Structured’ element (i.e._<br>_excluding <Strd> and </Strd>) must not exceed_<br>_280 characters in length._<br>Structured<br>Information supplied to enable the matching/<br>reconciliation of an entry with the items that the<br>payment is intended to settle, such as commercial<br>invoices in an accounts' receivable system, in a<br>structured form.<br>Strd<br>StructuredRemittanceInformation16|
|2.140|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**ISO Name**<br>**ISO Definition**<br>**XML Tag**|Referred Document Information<br>Provides the identification and the content of the<br>referred document.<br>RfrdDocInf|
|||++++ReferredDocumentInformation|**Type**|ReferredDocumentInformation7|
|2.141|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++ReferredDocumentAmount|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Referred Document Amount<br>Provides details on the amounts of the referred<br>document.<br>RfrdDocAmt<br>RemittanceAmount2|

<!-- page 295 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Int**|**er-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.142|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**|**_(s)_** _When present, the Creditor PSP is not obliged to_<br>_validate the reference information._<br>_When used both ‘Type’ and ‘Reference’ must be_<br>_present._<br>Creditor Reference Information<br>Reference information provided by the creditor to<br>allow the identification of the underlying<br>documents.<br>CdtrRefInf|
||||**Type**|CreditorReferenceInformation2|
|2.143|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**|**_(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>Type<br>Specifies the type of creditor reference.|
|||++++Creditor Reference Information|**XML Tag**|<br>Tp|
|||+++++Type|**Type**|CreditorReferenceType2|
|2.144|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Code Or Proprietary<br>Coded or proprietary format creditor reference<br>type.<br>CdOrPrtry<br>CreditorReferenceType1Choice|
|||++++++Code Or Proprietary|||
||1..1||**XML Tag**|xs:choice|
|2.145|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary<br>+++++++Code|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|**_(s)_** _Only "SCOR" is allowed._<br>Code<br>Type of creditor reference, in a coded form.<br>Cd<br>DocumentType3Code|
||||**_SEPA Code Restr_**|**_ictions_**|
||||**_SCOR_**|_StructuredCommunicationReference_<br>_Document is a structured communication_<br>_reference provided by the creditor to identify the_<br>_referred transaction._|
|2.146|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Code Or Proprietary<br>+++++++Proprietary|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|Proprietary<br>Creditor reference type, in a proprietary form.<br>Prtry<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|
|2.147|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Type<br>++++++Issuer|**_SEPA Usage Rule_**<br>**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**<br>**ISO Length**<br>**_SEPA Length_**|**_(s)_** _Mandatory if ‘Reference’ is populated with an_<br>_identifier issued or governed by a known_<br>_institution. E.g. “ISO” should be mentioned here_<br>_if ‘Reference’ is populated with a RF Creditor_<br>_Reference (ISO 11649 )._<br>Issuer<br>Entity that assigns the credit reference type.<br>Issr<br>Max35Text<br>1<br>**..** 35<br>_1_<br>_.._ _35_|

<!-- page 296 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**Inter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|
|2.148|1..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Creditor Reference Information<br>+++++Reference|**_SEPA Usage Rule(s)_** _Mandatory if 'Creditor Reference Information' is_<br>_used._<br>_If a Creditor Reference contains a check digit,_<br>_the receiving PSP is not required to validate this._<br>_If the receiving PSP validates the check digit and_<br>_if this validation fails, the PSP may continue its_<br>_processing and send the transaction to the next_<br>_party in the chain._<br>_RF Creditor Reference must be used (ISO 11649)_<br>_in case “ISO” is mentionded under ‘Issuer'._<br>**ISO Name**<br>Reference<br>**ISO Definition**<br>Unique reference, as assigned by the creditor, to<br>unambiguously refer to the payment transaction.<br>Usage: If available, the initiating party should<br>provide this reference in the structured remittance<br>information, to enable reconciliation by the<br>creditor upon receipt of the amount of money.<br>If the business context requires the use of a<br>creditor reference or a payment remit<br>identification, and only one identifier can be<br>passed through the end-to-end chain, the<br>creditor's reference or payment remittance<br>identification should be quoted in the end-to-end<br>transaction identification.<br>**XML Tag**<br>Ref<br>**Type**<br>Max35Text<br>**ISO Length**<br>1<br>**..** 35<br> <br><br>|
||||**_SEPA Length_**<br>_1_<br>_.._ _35_|
|2.149|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Invoicer|**ISO Name**<br>Invoicer<br>**ISO Definition**<br>Identification of the organisation issuing the<br>invoice, when it is different from the creditor or<br>ultimate creditor.<br>**XML Tag**<br>Invcr|
||||**Type**<br>PartyIdentification135|
|2.150|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Invoicee|**ISO Name**<br>Invoicee<br>**ISO Definition**<br>Identification of the party to whom an invoice is<br>issued, when it is different from the debtor or<br>ultimate debtor.<br>**XML Tag**<br>Invcee|
||||<br><br>**Type**<br>PartyIdentification135|
|2.151|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>|**ISO Name**<br>Tax Remittance<br>**ISO Definition**<br>Provides remittance information about a payment<br>made for tax-related purposes.<br>**XML Tag**<br>TaxRmt<br><br>|
|||++++Tax Remittance|**Type**<br>TaxInformation7|
|2.152|0..1|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured|**ISO Name**<br>Garnishment Remittance<br>**ISO Definition**<br>Provides remittance information about a payment<br>for garnishment-related purposes.<br>**XML Tag**<br>GrnshmtRmt|
|||++++GarnishmentRemittance|<br>**Type**<br>Garnishment3|
|2153|01|FITo FICustomer Credit Transfer V08|**_SEPA Usage Rule(s)_**_Only one occurence is allowed_|
|.|..|<br>+Credit Transfer Transaction Information<br>++Remittance Information<br>+++Structured<br>++++Additional Remittance Information|_._<br>**ISO Name**<br>Additional Remittance Information<br>**ISO Definition**<br>Additional information, in free text form, to<br>complement the structured remittance<br>information.<br>**XML Tag**<br>AddtlRmtInf<br>**Type**<br>Max140Text<br>**ISO Length**<br>1<br>**..** 140<br>**_SEPA Length_**<br>_1_<br>_.._ _140_|

<!-- page 297 -->

|**#**|**SEPA**<br>**Mult**|**Message Element**|**In**|**ter-PSP Payment with use of ERI**<br>**SEPA Core Requirements**|
|---|---|---|---|---|
|2.154|0..n|FITo FICustomer Credit Transfer V08<br>+Credit Transfer Transaction Information<br>++Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|
|3.0|0..n|FITo FICustomer Credit Transfer V08<br>+Supplementary Data|**ISO Name**<br>**ISO Definition**<br>**XML Tag**<br>**Type**|Supplementary Data<br>Additional information that cannot be captured in<br>the structured elements and/or any other specific<br>block.<br>SplmtryData<br>SupplementaryData1|

<!-- page 298 -->

- **3** **<u>LIST OF CHANGES IN THE CREDIT TRANSFER INTER-PSP IMPLEMENTATION GUIDELINES</u> -** **<u>RELATIVE TO 2023 V1.1</u>**

### **_Note: This list is for informational purposes only. The changes included in the body of the document are the ones in effect and also encompass those resulting from errata document EPC050-23._**

### **SYMBOLS USED**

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
|1.||0.1 References|Inclusion of following references:<br>-<br>EPC153-22 EPC Guidance Document: Provision of<br>Addresses under the EPC Payment Schemes<br>-<br>EPC088-22 EPC Guidance Document – Improve<br>Transparency for Retail Payment End-Users|CHAN|
|2.||1 Introduction|Inclusion of “Request for Status Update on a Request<br>for Recall (step CT-02.07 under 4.3.2.3)” in column<br>Rulebook related to pacs.028 message|CLAR|
|3. <br>**2.1 I**|**nter-PS**|1.7 Change over date<br>**P Payment Dataset (DS-**|Inclusion of note: As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed<br>(i.e. the provision of unstructured addresses is no<br>longer allowed as from this date). For further details,<br>please see EPC Guidance Document “Provision of<br>Addresses under the EPC Payment Schemes” [10].<br>**02 )**|CHAN|
|||FITo FICstomer Credit|||
|4.|2.48|u<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation<br>Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of<br>‘Other’ is allowed.”|CHAN|
|5.|2.55|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Debtor<br>+++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.|CHAN|

<!-- page 299 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
||||HYBRID: ‘Town Name’ and ‘Country’ are mandatory. At<br>least one occurrence of ‘Address line’ is mandatory.<br>UNSTRUCTURED: (As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed<br>- based on available information at the moment of<br>publication): At least one occurrence of ‘Address line’<br>is mandatory. ‘Postal Address ’sub-elements other<br>than ‘Address Line’ and ‘Country’ are forbidden. The<br>use of ‘Country’ is mandatory when either the Debtor<br>Agent or Creditor Agent is located in a non-EEA SEPA<br>country or territory.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed;~~<br>~~it is recommended when either the Debtor Agent or~~<br>~~Creditor Agent is a non-EEA SEPA PSP. If 'Address~~<br>~~Line' is not used, then at least 'Town Name' and~~<br>~~'Country' must be used.~~||
|6.|2.71|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|SEPA Usage Rules updated as follows:<br>~~“~~**~~Only~~Up to**two occurrences are allowed”<br>~~"‘If Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed;~~<br>~~it is recommended when either Debtor Agent or~~<br>~~Creditor Agent is a non-EEA SEPA PSP.~~|CHAN|
|7.|2.73|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Debtor<br>+++Identification<br>++++Organisation<br>Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of<br>‘Other’ is allowed.”|CHAN|
|8.|2.91|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Creditor<br>+++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory. At<br>least one occurrence of ‘Address line’ is mandatory.<br>UNSTRUCTURED: (As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed<br>- based on available information at the moment of<br>publication): At least one occurrence of ‘Address line’<br>is mandatory. ‘Postal Address ’sub-elements other<br>than ‘Address Line’ and ‘Country’ are forbidden.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed.~~<br>~~If 'Address Line' is not used, then at least 'Town Name'~~<br>~~and 'Country' must be used.~~|CHAN|

<!-- page 300 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
|9.|2.107|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Creditor<br>+++Postal Address<br>++++Address Line|SEPA Usage Rules updated as follows:<br>~~“~~**~~Only~~Up to**two occurrences are allowed”<br>~~"‘If Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed.~~|CHAN|
|**2.2 In**|**ter-PS**|**P Return SEPA Credit Tr**<br>|**ansfer Dataset (DS-03)**||
|10.||2.2.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘The type of R-message’ is implied<br>by the ‘Message Name’, ‘pacs.004.001.09’, and the<br>‘Original Message Name Identification’**must begin**<br>**with pacs.008 (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~.~~”|CHAN|
|11.  <br>**2.3 In**<br>|2.2<br>3.4<br>**ter-PS**|Payment Return V09<br>+Original Group Information<br>++Original Message Name<br>Identification<br>Payment Return V09<br>+Transaction Information<br>++Original Group<br>Information<br>+++Original Message Name<br>Identification<br>**P Reject SEPA Credit Tr**|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”<br>**ansfer Dataset (DS-03)**<br>|CHAN<br>|
|12.||2.3.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘The type of R-message’ is implied<br>by the ‘Message Name’, ‘pacs.002.001.10’, the<br>‘Original Message Name Identification’**must begin**<br>**with pacs.008 (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~** and ‘Status’ set to “RJCT”.|CHAN|
|13.|2.2|FITo FIPayment Status<br>Report V10<br>+Original Group Information<br>And Status<br>++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|14.|3.21|FITo FIPayment Status<br>Report V10<br>+Transaction Information<br>And Status<br>++Original Transaction<br>Reference|Correction of a typo (see bold text):<br>“An exact copy of all attributes of the received DS-02<br>which is being **~~returned r~~ejected**”|TYPO|
|**2.4 In**|**ter-PS**|**P Recall of SEPA Credit**|**Transfer Dataset (DS-05)**||
|15.||2.4.1|Note updated as follows (see bold text):<br>“Attribute AT-R001‘The type of R-message’is implied|CHAN|

<!-- page 301 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
||||by the ‘Message Name’, ‘camt.056.001.08’, the<br>‘Original Message Name Identification’**must begin**<br>**with pacs.008 (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~** and ‘Reason’ set to “DUPL”,<br>“TECH” or “FRAD” (under ‘Code’).”<br>Inclusion of additional note:<br>**Note**: Only one Recall can be sent for a given SCT<br>Transaction during the periods mentioned in the SCT<br>Rulebook [1]. The Originator PSP is not allowed to<br>send<br>another<br>Recall<br>for<br>the<br>same<br>initial<br>SCT<br>Transaction.||
|16.  <br>**2.5 In**|4.7<br>**ter-PS**|FITo FIPayment Cancellation<br>Request V08<br>+Underlying<br>++Transaction Information<br>+++Original Group<br>Information<br>++++Original Message Name<br>Identification<br>**P Negative Response to**|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”<br>**a Recall of SEPA Credit Transfer Dataset (DS-06)**|CHAN|
|17.||2.5.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘The type of R-message’ is implied<br>by the ‘Message Name’, ‘camt.029.001.09’, the<br>‘Original Message Name Identification’**must begin**<br>**with pacs.008 (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~** and ‘Status’ set to “RJCR”.”|CHAN|
|18.  <br>**2.6 In**|4.8<br>**ter-PS**|Resolution Of Investigation<br>V09<br>+Cancellation Details<br>++Transaction Information<br>And Status<br>+++Original Group<br>Information<br>++++Original Message Name<br>Identification<br>**P Positive Response to a**|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”<br>**Recall of SEPA Credit Transfer Dataset (DS-06)**|CHAN|
|19.||2.6.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘The type of R-message’ is implied<br>by the ‘Message Name’, ‘pacs.004.001.09’, the<br>‘Original Message Name Identification’**must begin**<br>**with pacs.008 (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~** and ‘Reason’ under ‘Return<br>Reason Information’ set to “FOCR”.”.”|CHAN|
|20.|2.2<br>3.4|Payment Return V09<br>+Original Group Information<br>++Original Message Name<br>Identification<br>Payment Return V09<br>+Transaction Information<br>++Original Group<br>Information|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|

<!-- page 302 -->

<!-- Start of picture text -->
Section / Message<br>N° #  Description  Type<br>Element<br>+++Original Message Name<br>Identification<br>2.7 Request for Status Update on a Recall of SEPA Credit Transfer<br>2.7.1<br>21. Note updated as follows (see bold text):  CHAN<br>“The use case of the message is implied by the<br>‘Message Name’, ‘pacs.028.001.03’, the ‘Original<br>Message Name Identification’  must begin with<br>camt.056 (the addition of a variant number and<br>version number is optional)  set to<br>‘camt.056.001.08’ and the population of index 3.3<br>‘Original Instruction Identification’.”<br>FITo FIPayment Status<br>22.  2.2  SEPA Usage Rule updated as follows:  CHAN<br>Request V03<br>+Original Group Information  “Only camt.056.001.08 is allowed . Must begin with<br>++Original Message Name  ‘camt.056’. The addition of a variant number and<br>Identification  version number is optional.”<br>2.8 Request for Recall by the Originator Dataset (DS-07)<br>23. 2.8.1 Note updated as follows (see bold text):  CHAN<br>“The use case of the message is implied by the<br>‘Message Name’, ‘camt.056.001.08’, the ‘Original<br>Message Name Identification’  must begin with<br>pacs.008 (the addition of a variant number and<br>version number is optional)  set to<br>‘pacs.008.001.08’ ,  ‘Originator’ set to AT-P001 ‘The<br>name of the Originator’ and ‘Reason’ set to “AC03”,<br>“AM09” or ‘CUST’ (under ‘Code’).”<br>Inclusion of additional note:<br>“Note : Only one Request for Recall by the Originator<br>can be sent for a given SCT Transaction. The<br>Originator PSP is not allowed to send another Request<br>for Recall by the Originator for the same initial SCT<br>Transaction.”<br>FITo FIPayment Cancellation<br>24.  4.7  SEPA Usage Rule updated as follows:  CHAN<br>Request V08<br>+Underlying  “Only pacs.008.001.08 is allowed . Must begin with<br>++Transaction Information  ‘pacs.008’. The addition of a variant number and<br>+++Original Group  version number is optional.”<br>Information<br>++++Original Message Name<br>Identification<br>2.9 Inter-PSP Negative Response to the Request for Recall by the Originator Dataset (DS-08)<br>2.9.1<br>25. Note updated as follows (see bold text):  CHAN<br>“The use case of the message is implied by the<br>‘Message Name’, ‘camt.029.001.09’, the ‘Original<br>Message Name Identification’  must begin with<br>pacs.008 (the addition of a variant number and<br>version number is optional)   set to<br>‘pacs.008.001.08’ and ‘Status’ set to “RJCR”.”<br>Resolution Of Investigation<br>26.  4.8  V09 SEPA Usage Rule updated as follows:  CHAN<br>+Cancellation Details<br><!-- End of picture text -->

<!-- page 303 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
|**2.10**|**Inter-P**|++Transaction Information<br>And Status<br>+++Original Group<br>Information<br>++++Original Message Name<br>Identification<br>**SP Positive Response to**<br>|~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”<br>**the Request for Recall by the Originator Dataset (D**|**S-08)**|
|27.||2.10.1|Note updated as follows (see bold text):<br>“Attribute AT-R001 ‘The type of R-message’ is implied<br>by the ‘Message Name’, ‘pacs.004.001.09’, the<br>‘Original Message Name Identification’**must begin**<br>**with pacs.008 (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~,~~‘Reason’ under ‘Return Reason<br>Information’ set to “FOCR” and Originator set to AT-<br>E001 ‘Name of the Beneficiary’.”|CHAN|
|28.  <br>**2.11**|2.2<br>3.4<br>**Reques**|Payment Return V09<br>+Original Group Information<br>++Original Message Name<br>Identification<br>Payment Return V09<br>+Transaction Information<br>++Original Group<br>Information<br>+++Original Message Name<br>Identification<br>**t for Status Update on a**<br>|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”<br>**Request for Recall by the Originator**|CHAN|
|29.||2.11.1|Note updated as follows (see bold text):<br>“The use case of the message is implied by the<br>‘Message Name’, ‘pacs.028.001.03’, the ‘Original<br>Message Name Identification’**must begin with**<br>**camt.056 (the addition of a variant number and**<br>**version number is optional)****~~set to~~**<br>**~~‘camt.056.001.08’~~** and the population of index 3.3<br>‘Original Instruction Identification’.”|CHAN|
|30.|2.2|FITo FIPayment Status<br>Request V03<br>+Original Group Information<br>++Original Message Name<br>Idtifiti|SEPA Usage Rule updated as follows:<br>~~“Only camt.056.001.08 is allowed~~. Must begin with<br>‘camt.056’. The addition of a variant number and<br>”|CHAN|
|||encaon|version number is optional.||
|**2.12**|**Inter-P**|**SP SCT Inquiry Dataset**<br>|**(DS-09) for Claim Non-Receipt**||
|31.||2.12.1|Note updated as follows (see bold text):<br>“Attribute AT-Q001 ‘SCT inquiry reason code’ is implied<br>by the ‘Message Name’, ‘camt.027.001.07’ and the<br>‘Original Message Name Identification’**must begin**<br>**with pacs.008 (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~.~~”|CHAN|
|32.|3.5|Claim Non Receipt V07<br>+Underlying<br>++Interbank<br>+++Original Group|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and|CHAN|

<!-- page 304 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
|||Information<br>++++Original Message Name<br>Identification|version number is optional.”||
|**2.13**|**Inter-P**|**SP Negative Response t**<br>|**o Claim Non-Receipt (DS-10)**||
|33.||2.13.1|Note updated as follows (see bold text):<br>“The use case of the message is implied by the<br>‘Message Name’, ‘camt.029.001.09’, the ‘Original<br>Message Name Identification’**must begin with**<br>**pacs.008 (the addition of a variant number and**<br>**version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~** and ‘Status’ set to “RJNR”<br>(Rejected Claim Non-Receipt).”|CHAN|
|34.  <br>**2.14**|5.5<br>**Inter-P**|Resolution Of Investigation<br>V09<br>+Modification Details<br>++Original Group<br>Information<br>+++Original Message Name<br>Identification<br>**SP Positive Response to**<br>|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”<br>**Claim Non-Receipt (DS-10)**|CHAN|
|35.||2.14.1|Note updated as follows (see bold text):<br>“The use case of the message is implied by the<br>‘Message Name’, ‘camt.029.001.09’, the ‘Original<br>Message Name Identification’**must begin with**<br>**pacs.008 (the addition of a variant number and**<br>**version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~** and ‘Status’ set to “ACNR”.”|CHAN|
|36.|5.5|Resolution Of Investigation<br>V09<br>+Modification Details<br>++Original Group<br>Information<br>+++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.15**|**Inter-P**|**SP SCT Inquiry Dataset**|**(DS-09) for Claim for Value Date Correction**||
|37.||2.15.1|Note updated as follows (see bold text):<br>“Attribute AT-Q001 ‘SCT inquiry reason code’ is implied<br>by the ‘Message Name’, ‘camt.087.001.06’ and the<br>‘Original Message Name Identification’**must begin**<br>**with pacs.008 (the addition of a variant number**<br>**and version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~.~~”|CHAN|
|38.|3.5|Request To Modify Payment<br>V06<br>+Underlying<br>++Interbank<br>+++Original Group<br>Information<br>++++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.16**|**Inter-P**|**SP Negative Response t**|**o Claim for Value Date Correction (DS-10)**||
|39.||2.16.1|Note updated as follows (see bold text):|CHAN|

<!-- page 305 -->

|**N°**|**#**|**Section / Message**<br>**Element**|<br>**Description**|**Type**|
|---|---|---|---|---|
||||“The use case of the message is implied by the<br>‘Message Name’, ‘camt.029.001.09’, the ‘Original<br>Message Name Identification’**must begin with**<br>**pacs.008 (the addition of a variant number and**<br>**version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~a~~nd ‘Status’ set to either “RJVA” or<br>“CVAA”.”||
|40.|5.5|Resolution Of Investigation<br>V09<br>+Modification Details<br>++Original Group<br>Information<br>+++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.17**<br>**inter-**|**Inter-P**<br>**PSP fe**|**SP Positive Response to**<br>**e and/or interest compe**<br>|**Claim for Value Date Correction (DS-10) with requ**<br>**nsation**|**est for**|
|41.||2.17.1|Note updated as follows (see bold text):<br>“The use case of the message is implied by the<br>‘Message Name’, ‘camt.029.001.09’, the ‘Original<br>Message Name Identification’**must begin with**<br>**pacs.008 (the addition of a variant number and**<br>**version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~** and ‘Status’ set to “ACVA”.”|CHAN|
|42.  <br>**2.18**|5.5<br>**Inter-P**|Resolution Of Investigation<br>V09<br>+Modification Details<br>++Original Group<br>Information<br>+++Original Message Name<br>Identification<br>**SP Confirmed Positive R**<br>2181|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”<br>**esponse to Claim for Value Date Correction (DS-10)**|CHAN<br>|
|43.||..|Note updated as follows (see bold text):<br>“The use case of the message is implied by the<br>‘Message Name’, ‘camt.029.001.09’, the ‘Original<br>Message Name Identification’**must begin with**<br>**pacs.008 (the addition of a variant number and**<br>**version number is optional)****~~set to~~**<br>**~~‘pacs.008.001.08’~~**~~a~~nd ‘Status’ set to “MODI”.”|CHAN|
|44.|5.5|Resolution Of Investigation<br>V09<br>+Modification Details<br>++Original Group<br>Information<br>+++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only pacs.008.001.08 is allowed~~. Must begin with<br>‘pacs.008’. The addition of a variant number and<br>version number is optional.”|CHAN|
|**2.20**|**Requ**|**est for Status Update on**|**a SCT Inquiry**||
|45.||2.20.1|Note updated as follows (see bold text):<br>“Attribute AT-Q001 ‘SCT inquiry reason code’ is implied<br>by the ‘Message Name’ set to ‘pacs.028.001.03’ and<br>the ‘Original Message Name Identification’**must begin**<br>**with ‘camt.027’ or ‘camt.087’ (the addition of a**<br>**variant number and version number is optional)**<br>**~~set to ‘camt.027.001.07’ (Claim Non-Receipt) or~~**<br>**~~‘camt.087.001.006’ (Claim for Value Date~~**|CHAN|

<!-- page 306 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
||||**~~Correction)~~”**||
|46.|3.4|FITo FIPayment Status<br>Request V03<br>+Transaction Information<br>++Original Group<br>Information<br>+++Original Message Name<br>Identification|SEPA Usage Rule updated as follows:<br>~~“Only camt.027.001.07 or camt.087.001.06 is allowed~~.<br>Must begin with ‘camt.027’ or ‘camt.087’. The addition<br>of a variant number and version number is optional.”|CHAN|
|**2.21**|**Inter**|**-PSP payment with use**|**of the Extended Remittance Information option**||
|47.|2.48|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Ultimate Debtor<br>+++Identification<br>++++Organisation<br>Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of<br>‘Other’ is allowed.”|CHAN|
|48.|2.55|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Debtor<br>+++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory. At<br>least one occurrence of ‘Address line’ is mandatory.<br>UNSTRUCTURED: (As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed<br>- based on available information at the moment of<br>publication): At least one occurrence of ‘Address line’<br>is mandatory. ‘Postal Address ’sub-elements other<br>than ‘Address Line’ and ‘Country’ are forbidden. The<br>use of ‘Country’ is mandatory when either the Debtor<br>Agent or Creditor Agent is located in a non-EEA SEPA<br>country or territory.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed;~~<br>~~it is recommended when either the Debtor Agent or~~<br>~~Creditor Agent is a non-EEA SEPA PSP. If 'Address~~<br>~~Line' is not used, then at least 'Town Name' and~~<br>~~'Country' must be used.~~|CHAN|
|49.|2.71|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Debtor<br>+++Postal Address<br>++++Address Line|SEPA Usage Rules updated as follows:<br>~~“~~**~~Only~~Up to**two occurrences are allowed”<br>~~"‘If Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed;~~<br>~~it is recommended when either Debtor Agent or~~<br>~~Creditor Agent is a non-EEA SEPA PSP.~~|CHAN|
|50.|2.73|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Debtor<br>+++Identification|SEPA Usage Rule updated as follows to be able to<br>comply with the new Funds Transfer Regulation (FTR)<br>(see bold text):<br>“Either ‘AnyBIC', 'LEI’**and/**or one occurrence of<br>‘Other’ is allowed.”|CHAN|

<!-- page 307 -->

|**N°**|**#**|**Section / Message**<br>**Element**|**Description**|**Type**|
|---|---|---|---|---|
|||++++Organisation<br>Identification<br>|||
|51.|2.91|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Creditor<br>+++Postal Address|SEPA Usage Rules updated as follows:<br>“STRUCTURED: Usage is recommended. ‘Town Name’<br>and ‘Country’ are mandatory. ‘Address Line’ is not<br>allowed. It is recommended to provide as many<br>structured elements as possible.<br>HYBRID: ‘Town Name’ and ‘Country’ are mandatory. At<br>least one occurrence of ‘Address line’ is mandatory.<br>UNSTRUCTURED: (As of 22 November 2026, only the<br>use of structured and hybrid addresses will be allowed<br>- based on available information at the moment of<br>publication): At least one occurrence of ‘Address line’<br>is mandatory. ‘Postal Address ’sub-elements other<br>than ‘Address Line’ and ‘Country’ are forbidden.”<br>~~If ‘Address Line’ is used, then ‘Postal Address’~~<br>~~sub-elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed.~~<br>~~If 'Address Line' is not used, then at least 'Town Name'~~<br>~~and 'Country' must be used.~~|CHAN|
|52.|2.107|FITo FICustomer Credit<br>Transfer V08<br>+Credit Transfer Transaction<br>Information<br>++Creditor<br>+++Postal Address<br>++++Address Line|SEPA Usage Rules updated as follows:<br>~~“~~**~~Only~~Up to**two occurrences are allowed”<br>~~"‘If Address Line’ is used, then ‘Postal Address’ sub-~~<br>~~elements other than ‘Country’ are forbidden. A~~<br>~~combination of ‘Address Line’ and 'Country’ is allowed.~~|CHAN|
