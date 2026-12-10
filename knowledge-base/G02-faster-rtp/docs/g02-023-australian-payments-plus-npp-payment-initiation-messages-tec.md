---
document_id: g02-023
title: 'Australian Payments Plus — NPP Payment Initiation Messages: technical guidance v4.0 (2026)'
group: G02
group_title: Faster & Real-Time Payments
also_in:
- G07
- G09
source: Australian Payments Plus
regulator: APPLUS
jurisdiction: AU
doc_type: guideline
tier: 1B
status: in-force
effective_date: 2026-03
licence: public
source_url: https://www.auspayplus.com.au/wp-content/uploads/2026/03/NPP-payment-initiation-V4.0.pdf
format: pdf
page_count: 28
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 9e2f0045c018b7777021104791e65ed346f8ca1b10653f72051cdb80d441b065
converter: pymupdf4llm/2.0
tags:
- applus
- au
- g02
- guideline
- iso20022
- remittances
---

# Australian Payments Plus — NPP Payment Initiation Messages: technical guidance v4.0 (2026)

> **Publisher:** Australian Payments Plus · **Jurisdiction:** AU · **Type:** guideline · **Tier:** 1B · **Status:** in-force · **Date:** 2026-03  
> **Source:** <https://www.auspayplus.com.au/wp-content/uploads/2026/03/NPP-payment-initiation-V4.0.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 28 · **Original:** [g02-023-australian-payments-plus-npp-payment-initiation-messages-tec.pdf](../originals/g02-023-australian-payments-plus-npp-payment-initiation-messages-tec.pdf)  
> ISO 20022 pain.001/pain.002 initiation into NPP for corporates and third parties — PayID, overlay services, rich remittance

---

<!-- page 1 -->

# **NPP Payment Initiation Messages**

**Technical guidance for corporates, government and third parties**

Version 4.0

<!-- page 2 -->

## Terms of use and disclaimer

Copyright in this document belongs to Australian Payment Plus Limited ABN 19 649 744 203 (AP+).

By accessing, downloading or using this document, you accept the following terms.

1. To the fullest extent permitted by law:

   - this document is provided ‘AS IS’ without warranties of any kind, and NPP Australia Limited (NPPA) neither assumes nor accepts any liability for any errors or omissions contained in this document; and

   - NPPA disclaims all representations and warranties, express or implied, including without limitation, implied warranties of merchantability, fitness for a particular purpose, title and non-infringement, as to the specifications set out in this document.

2. You acknowledge and agree that the information in this document is general only and the suitability and availability of the products or services discussed will vary depending on your financial institution and individual needs. You agree to make and rely solely on your own investigations, and to obtain legal advice, as to the availability, suitability and legal compliance of any implementation of guidance in this document.

3. You must consult your financial institution to ensure that any product or service discussed in this document is supported by that institution prior to taking any steps to implement any guidance in this document.

4. Without limiting the foregoing, this document may provide for the use of technology which may be the subject matter of patents in several countries and/or other intellectual property rights, including copyright, trademark, trade secret and know-how. Any person seeking to implement a solution based on this guidance is solely responsible for determining whether its activities require a license to such technology. NPPA shall not be liable for any person’s infringement of intellectual property rights in connection with the implementation of any guidance in this document.

Third parties wishing to use NPPA registered intellectual property rights including the, Osko, PayTo or PayID trademarks, should visit: www.auspayplus.com.au/brand-portal

NPP Australia reserves the right to modify or amend this document from time to time.

## Document control

|**Version**|**Date**|**Comments**|
|---|---|---|
|**1.0**|22 November 2019|Published|
|**2.0**|20 May 2025|Update to design, NPP logo and content|
|**3.0**|29 Aug 2025|Updated specs and guidance|
|**4.0**|20 Nov 2025|Updated guidance and appendix|

<!-- page 3 -->

## Contents

|**Background**|**3**|
|---|---|
|**Technical Guidance**|**4**|
|NPP ISO 20022 pain.001 Guidance  … | … 6|
|NPP ISO 20022 pain.002 Guidance  … | … 16|
|Excluded Fields in NPP Pain.001  … | … 21|
|Excluded Fields in NPP Pain.002  … | … 22|
|**Appendix**|**23**|
|Appendix A - Types of PayIDs  … | … 23|
|Appendix B - Category Purpose Codes  … | … 24|
|Appendix C - Instruction Priority  … | … 24|
|Appendix D – Purpose Codes  … | … 24|
|Appendix E – Status Code  … | … 25|
|Appendix F – Reason Codes  … | … 25|

<!-- page 4 -->

## Background

The NPP uses ISO 20022, which is a global standard for financial messages communications. It provides consistent language and structure for the exchange of payments as a set of comprehensive xml formatted messages.

Outgoing NPP payments are processed between two connected NPP Financial Institutions ( **NPP FI** ) via the NPP network. This is done via a pacs.008 message (FI-to-FI Customer Credit Transfer – **Clearing Request** ), which is settled in the RBA’s Fast Settlement Service (FSS).

NPP Participants and their sponsored financial institutions ( **FIs** ) may offer payment services that enable corporate and government customers to provide their payment instructions in a **pain.001Customer Credit Transfer Initiation** message format message format. These payment instructions typically specify the information required for a Clearing Request to be constructed and submitted for processing on the NPP platform. The payment instruction can include outgoing NPP payment and PayTo payment instructions, subject to FI-specific implementation and support.

Financial institutions may also respond to a payment instruction using the **pain.002 - Customer Payment Status Report** message format. These responses provide status updates on the processing of submitted pain.001 instructions, including acknowledgements, rejections, and settlement confirmations. The pain.002 messages are essential for tracking and reconciling the payment instructions.

NPP FIs’ acceptance of pain.001 messages and provision of pain.002 messages to corporate and government customers are proprietary and at their discretion. The guidelines provided in this document are based on publicly available ISO message schema guidance and are subject to any additional proprietary requirements FIs may determine necessary or appropriate.

As per the above terms and conditions, nothing in this document should be construed as a representation or warranty by AP+ or any NPP participating FI in relation to corporate or government payment services offered by NPP participating FIs.

<!-- page 5 -->

## Technical Guidance

The **pain.001** message is used to provide details of the debtor, creditor, mandate information, remittance details, and any other instructions required to process a payment.

The debtor (or ‘Payer’) details relate to the customer’s account held with the NPP Financial Institution (FI), which may be identified by a BSB and account number and for PayTo payments it can also be debtor PayID, based on the PayTo agreement (mandate).The creditor (or ‘Payee’) details may also be provided using a BSB and account number or a registered PayID, such as a telephone number, Australian Business Number (ABN), organisation name, or email address.

It highlights fields that:

1. need to be provided by the Payer customer in order to address a payment to a registered PayID.

2. mandatory elements that are required for an NPP payment; and

3. removed elements that are **not** used for an NPP payment.

The following assumptions and conditions should be considered when using this guidance:

- This guidance is based on the NPP pain.001.001.11and pain.002.001.13 messages. It will be updated as necessary to reflect the adoption of newer message versions.

- This guidance is based on data elements required for NPP single credit transfer message and PayTo payments. Any further guidance, including any data elements used specifically by any NPP overlays or additional fields that your financial institution may require, are available from your NPP FI.

- The mandatory or optional status of fields outlined in this document serves as guidance only. Additional requirements or conditions may be imposed by your NPP FI and should be confirmed directly with them.

- For PayTo payments, your NPP Financial Institution (FI) should provide guidance on which fields need to be populated in the payment instructions, and which fields will be extracted directly from the PayTo agreement.

- Some fields in the pain.002 guidance are mapped from the original pain.001 payment instruction, and their presence in pain.002 depends on whether they were included in the pain.001.

Implementation of pain.001 and pain.002 messages may vary across financial institutions, you need to consult your NPP FI for specific requirements, validations, formats and supported features.

<!-- page 6 -->

- Guidelines to assist with implementation (These indicators are provided as general guidance based on ISO 20022 schema and NPP implementation. Final validation rules and field usage must be confirmed with your NPP FI, especially where proprietary overlays or FIspecific configurations apply.)

The optionality and multiplicity mentioned in this document are for customer to the bank payment instructions only and it may differ from the interbank payment initiation messages.

- I. Optionality defines whether a field is required within the message structure **M** = Mandatory: Must be populated in every message instance for successful processing.

**O** = Optional: May be populated depending on business needs or FI requirements. **C** = Conditional: Required only if certain business conditions or usage rules apply (e.g. PayTo payments).

- II. Multiplicity defines the minimum and maximum number of times a field may occur in a message instance. Expressed as [min, max], where min indicates the minimum number of occurrences (0 = optional, 1 = mandatory), and max indicates the maximum number of permitted occurrences (1 = once, N = may repeat N times, * = repeating).

**[1,1]** = Mandatory, must appear exactly once

**[0,1]** = Optional, may appear once or not at all

**[1, *]** = Mandatory, must appear at least once, can repeat **[0, *]** = Optional and repeatable

- III. Data Types: Follow the data types published by ISO 20022 Message Catalogue

<!-- page 7 -->

### **NPP ISO 20022 pain.001 Guidance**

|**Field Names**|**pain.001 Message Element (V11 -**<br>**pain.001.001.11)**|**Optionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Group Header**|/Document/CstmrCdtTrfInitn/GrpHdr|M|[1,1]|Set of characteristics shared by all individual<br>transactions included in the message|
|**Message**<br>**Identification**|/CstmrCdtTrfInitn/GrpHdr/MsgId|M|[1,1]|Guidance to be provided by NPP FI|
|**Creation Date**<br>**Time**|/CstmrCdtTrfInitn/GrpHdr/CreDtTm|M|[1,1]|Time and date of the payment instruction<br>generation.|
|**Number Of**<br>**Transactions**|/CstmrCdtTrfInitn/GrpHdr/NbOfTxs|O|[0,1]|Total number of payments in the instruction.<br>Guidance to be provided by NPP FI|
|**Control Sum**|/CstmrCdtTrfInitn/GrpHdr/CtrlSum|O|[0,1]|Total amount of the payments<br>Guidance to be provided by NPP FI|
|**Initiating Party**<br>**Name**|/CstmrCdtTrfInitn/GrpHdr/InitgPty/Nm|M|[1,1]|Party that initiates the payment instruction<br>Guidance to be provided by NPP FI|
|**Payment**<br>**Information**|/CstmrCdtTrfInitn/PmtInf|M|[1, *]|Set of characteristics that applies to the debit<br>side of the payment transactions included in the<br>credit transfer initiation.|
|**Payment**<br>**Information**<br>**Identification**|/CstmrCdtTrfInitn/PmtInf/PmtInfId|O|[0,1]|An identifier that can be used to organise<br>payments into different groups<br>Guidance to be provided by NPP FI|

<!-- page 8 -->

|**Field Names**|**pain.001 Message Element (V11 -**<br>**pain.001.001.11)**|**Optionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Payment**<br>**Method**|/CstmrCdtTrfInitn/PmtInf/PmtMtd|O|[0,1]|Fixed Value: TRF|
|**Batch Booking**|CstmrCdtTrfInitn/PmtInf/BtchBookg|O|[0,1]|When payment is part of a batch and if a<br>consolidated debit amount is to be seen on the<br>account reporting, set the flag to True.<br>Guidance to be provided by NPP FI|
|**Number Of**<br>**Transactions**|/CstmrCdtTrfInitn/PmtInf/NbOfTxs|O|[0,1]|Total number of transactions in the 'Payment<br>Information'<br>Guidance to be provided by NPP FI|
|**Control Sum**|/CstmrCdtTrfInitn/PmtInf/CtrlSum|O|[0,1]|Total amount of all transactions in the 'Payment<br>Information'.<br>Guidance to be provided by NPP FI|
|**Requested**<br>**Execution Date**|/CstmrCdtTrfInitn/PmtInf/ReqdExctnDt|O|[0,1]|Date at which the initiating party requests the<br>payment to be credited.<br>Guidance to be provided by NPP FI|
|**Requested**<br>**Execution Date**<br>**Time**|/CstmrCdtTrfInitn/PmtInf/ReqdExctnDt/<br>DtTm|O|[0,1]|Date and time at which the initiating party<br>requests the payment to be credited.<br>For NPP messaging versions up to V9, this field<br>will not be available.<br>Further guidance to be provided by NPP FI|
|**Debtor Name**|/CstmrCdtTrfInitn/PmtInf/Dbtr/Nm|M|[1,1]|Payer Name.|

<!-- page 9 -->

|**Field Names**|**pain.001 Message Element (V11 -**<br>**pain.001.001.11)**|**Optionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Debtor Account**<br>**ID**|CstmrCdtTrfInitn/PmtInf/DbtrAcct/Id/O<br>thr/Id|C|[0,1]|Mandatory for non-PayTo payments.<br>Payer account number with BSB prefix<br>Further Guidance to be provided by NPP FI for<br>PayTo payments, where Debtor PayID is being<br>used.|
|**Debtor Account**<br>**Scheme Name**<br>**- Code**|/CstmrCdtTrfInitn/PmtInf/DbtrAcct/Id/<br>Othr/SchmeNm/Cd|C|[0,1]|Mandatory for non-PayTo payments.<br>Name of the bank/brank identification scheme<br>**BBAN**- To represent Australian Bank-State-<br>Branch Code (BSB) identification.<br>Further Guidance to be provided by NPP FI for<br>PayTo payments, where Debtor PayID is being<br>used.|
|**Debtor Account**<br>**- Issuer**|CstmrCdtTrfInitn/PmtInf/DbtrAcct/Id/O<br>thr/Issr|O|[0,1]|6-digit Debtor BSB number<br>Further Guidance to be provided by NPP FI for<br>PayTo payments, where Debtor PayID is being<br>used.|
|**Debtor PayID**<br>**Type/Proxy**<br>**Type**|CstmrCdtTrfInitn/PmtInf/DbtrAcct/Prxy<br>/Tp|C|[0,1]|Mandatory for PayTo payments where Debtor<br>PayID is used.<br>Refer to Appendix A for more information on<br>PayID types and formats|
|**Debtor PayID**<br>**Value/ Proxy ID**|CstmrCdtTrfInitn/PmtInf/DbtrAcct/Prxy<br>/Id|C|[0,1]|Mandatory for PayTo payments where Debtor<br>PayID is used.|

<!-- page 10 -->

|**Field Names**|**pain.001 Message Element (V11 -**<br>**pain.001.001.11)**|**Optionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|||||Refer to Appendix A for more information on<br>PayID types and formats|
|**Debtor Agent**|/CstmrCdtTrfInitn/PmtInf/DbtrAgt|O|[0,1]|Financial Institution servicing an account for the<br>debtor.<br>Usage must be agreed with the NPP FI|
|**Credit Transfer**<br>**Transaction**<br>**Information**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf|M|[1, *]|Provides information on the individual<br>transaction(s) included in the message.|
|**Instruction**<br>**Identification**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/P<br>mtId/InstrId|O|[0,1]|Unique identification of the individual payment<br>instruction between the sender of the payment<br>instruction (e.g. the business) and the FI.<br>Guidance to be provided by NPP FI|
|**End To End**<br>**Identification**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/P<br>mtId/EndToEndId|M|[1,1]|A customer reference that must be passed on in<br>the end-to-end chain. If no reference was given,<br>then populate with ‘NOTPROVIDED’.<br>For additional guidance for super, tax and payroll<br>payments refer to the Message Usage Guidance<br>inNPPA/Resources-guides-papers-Australian<br>Payments Plus.|
|**SVC Level**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/P<br>mtTpInf/SvcLvl|O|[0,2]|Specifies a pre-agreed service or level of service<br>between the parties.|

<!-- page 11 -->

|**Field Names**|**pain.001 Message Element (V11 -**<br>**pain.001.001.11)**<br>**O**|**ptionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|||||Guidance to be provided by NPP FI (note <Cd><br>option is not allowed in <SvcLvl> unless agreed<br>with NPP FI)|
|**Instruction**<br>**Priority**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/P<br>mtTpInf/InstrPrty|O|[0,1]|Indicates the required Priority of the resulting NPP<br>Payment and if the sender of the response is<br>expecting a real-time response or not.<br>Refer to Appendix C for more information on<br>available values for Instruction Priority and their<br>definitions.<br>Further guidance to be provided by NPP FI|
|**Category**<br>**Purpose Code**|CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/P<br>mtTpInf/CtgyPurp/Cd|O|[0,1]|Specifies the high-level purpose of the<br>instruction based on a set of pre-defined<br>categories. Refer to Appendix B, list of codes<br>supported by NPP.|
|**Instructed**<br>**Amount**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/A<br>mt/InstdAmt|M|[1,1]|Amount of money to be moved between the<br>debtor and creditor.<br>Instructed Amount must always be represented<br>as a whole dollar number followed by a decimal<br>point and two decimal digits (e.g. ‘10.20’). The<br>field structure is n.nn. It must also be in AUD.|
|**Mandate**<br>**Identification**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/M<br>ndtRltdInf/MndtId|C|[0,1]|Mandatory for PayTo payments<br>PayTo agreement ID/mandate ID<br>For NPP messaging versions up to V9, follow the<br>guidance provided by the NPP FI.|

<!-- page 12 -->

|**Field Names**|**pain.001 Message Element (V11 -**<br>**pain.001.001.11)**<br>**O**|**ptionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Ultimate**<br>**Debtor Name**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/Ul<br>tmtDbtr|C|[0,1]|Mandatory for PayTo payments<br>Ultimate party that owes an amount of money to<br>the (ultimate) creditor.<br>Guidance to be provided by NPP FI|
|**Creditor Name**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/C<br>dtr/Nm|M|[1,1]|Payee Name|
|**Creditor -**<br>**Organisation ID**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/C<br>dtr/Id/OrgId|O|[0,1]|Unique and unambiguous way to identify an<br>organisation.<br>NPP FI may provide additional guidance for PayTo<br>payments|
|**Creditor**<br>**Organisation ID**<br>**Scheme Name**<br>**- Proprietary**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/C<br>dtr/Id/OrgId/Othr/SchmeNm/Prtry|O|[0,1]|Name of the creditor organisation identification<br>scheme.<br>NPP FI may provide additional guidance|
|**Creditor**<br>**Account ID**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/C<br>dtrAcct/Id/Othr/Id|C|[0,1]|Mandatory unless using creditor PayID<br>Creditor Account ID<br>Account number with BSB prefix|
|**Creditor**<br>**Account -**<br>**Scheme Name**<br>**Code**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/C<br>dtrAcct/Id/Othr/SchmeNm/Cd|O|[0,1]|Name of the bank/branch identification scheme.<br>**BBAN**- To represent Australian Bank-State-<br>Branch Code (BSB) identification.|

<!-- page 13 -->

|**Field Names**|**pain.001 Message Element (V11 -**<br>**pain.001.001.11)**<br>**O**|**ptionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Creditor**<br>**Account -**<br>**Issuer**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/C<br>dtrAcct/Id/Othr/Issr|O|[0,1]|6-digit Creditor BSB number|
|**Creditor PayID**<br>**Type/ Proxy**<br>**Type**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/C<br>dtrAcct/Prxy/Tp/Prtry|C|[0,1]|Mandatory when creditor PayID is used.<br>Refer to the PayID types in Appendix A for more<br>information.<br>For NPP messaging versions up to V9, use:<br>/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/Cdtr/CtctDtl<br>s/Othr|
|**Creditor PayID**<br>**value/ Proxy ID**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/C<br>dtrAcct/Prxy/Id|C|[0,1]|Mandatory when creditor PayID is used.<br>Refer to the PayID value formats in Appendix A for<br>more information.<br>For NPP messaging versions up to V9, use:<br>/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/Cdtr/CtctDtl<br>s/EmailAdr<br>Further guidance to be provided by NPP FI.|
|**Ultimate**<br>**Creditor Name**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/Ul<br>tmtCdtr/Nm|C|[0,1]|Mandatory for PayTo payments<br>Ultimate party to which an amount of money is<br>due.<br>Guidance to be provided by NPP FI|
|**Ultimate**<br>**Creditor -**<br>**Organisation ID**|/CdtTrfTxInf/UltmtCdtr/Id/OrgId/Othr/I<br>d|O|[0,1]|If the Category Purpose assigned to this payment<br>transaction is PENS (Superannuation Payment),<br>Ultimate Creditor Identification may contain the|

<!-- page 14 -->

|**Field Names**|**pain.001 Message Element (V11 -**<br>**pain.001.001.11)**<br>**O**|**ptionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|||||Unique Superannuation Identifier (USI) member<br>number'.<br>For additional guidance for super, tax and payroll<br>payments refer to the Message Usage Guidance<br>inNPPA/Resources-guides-papers-Australian<br>Payments Plus|
|**Ultimate**<br>**Creditor**<br>**Organisation -**<br>**Scheme Name**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/Ul<br>tmtCdtr/Id/OrgId/Othr/SchmeNm|O|[0,1]|If the Category Purpose assigned to this payment<br>transaction is PENS (Superannuation Payment)<br>and Ultimate Creditor Identification contains the<br>Unique Superannuation Identifier (USI) member<br>number, Use the value "USI ".<br>For additional guidance for super, tax and payroll<br>payments refer to the Message Usage Guidance<br>inNPPA/Resources-guides-papers-Australian<br>Payments Plus|
|**Purpose**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/P<br>urp|O|[0,1]|Purpose of the payment represented<br>Refer to Appendix D for commonly used purpose<br>codes|
|**Unstructured**<br>**Remittance**<br>**Information**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/R<br>mtInf/Ustrd|O|[0,2]|Information supplied to enable the<br>matching/reconciliation of a payment with the<br>items that the payment is intended to settle.<br>Guidance to be provided by NPP FI|
|**Referred**<br>**Document**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/R<br>mtInf/Strd/RfrdDocInf|O|[0,1]|The date on which the referred payment is made.|

<!-- page 15 -->

|**Field Names**|**pain.001 Message Element (V11 -**<br>**pain.001.001.11)**|**Optionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Information -**<br>**Related Date**||||If the Category Purpose assigned to this payment<br>transaction is PENS, populate the date which the<br>employer makes a payment to their employee<br>(i.e. the Qualifying Earnings Date)<br>For additional guidance for super, tax and payroll<br>payments refer to the Message Usage Guidance<br>inNPPA/Resources-guides-papers-Australian<br>Payments Plus|
|**Referred**<br>**Document**<br>**Information -**<br>**Type**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/R<br>mtInf/Strd/RfrdDocInf/Tp/CdOrPrtry/Prt<br>ry|O|[0,1]|Proprietary identification of the type of the<br>remittance document.<br>If the Category Purpose assigned to this payment<br>transaction is PENS, populate "PAYROLL DATE".<br>For additional guidance for super, tax and payroll<br>payments refer to the Message Usage Guidance<br>inNPPA/Resources-guides-papers-Australian<br>Payments Plus|
|**Creditor**<br>**Reference**<br>**Information**|/CstmrCdtTrfInitn/PmtInf/CdtTrfTxInf/R<br>mtInf/Strd/CdtrRefInf|O|[0,1]|Unique reference, as assigned by the creditor, to<br>unambiguously refer to the payment transaction.<br>Usage may vary across scenarios (e.g. Super<br>payments, PayTo refunds etc)<br>For additional guidance for super, tax and payroll<br>payments refer to the Message Usage Guidance<br>inNPPA/Resources-guides-papers-Australian<br>Payments Plus|

<!-- page 16 -->

|**Field Names**|**pain.001 Message Element (V11 -**<br>**pain.001.001.11)**|**Optionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Additional**|/PmtTpInf/InstrPrty|O|[0,3]|Additional information, in free text form, to|
|**Remittance**||||complement the structured remittance|
|**Information**||||information.|
|||||Guidance to be provided by NPP FI|

<!-- page 17 -->

### **NPP ISO 20022 pain.002 Guidance**

|**Field Names**|**pain.002 Message Element (V13 -**<br>**pain.002.001.13)**|**Optionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Group Header**|CstmrPmtStsRpt/GrpHdr|M|[1,1]|Set of characteristics shared by all individual<br>transactions included in the status report<br>message|
|**Message**<br>**Identification**|/CstmrPmtStsRpt/GrpHdr/MsgId|M|[1,1]|Unique message identification<br>Guidance to be provided by NPP FI|
|**Creation Date**<br>**Time**|/CstmrPmtStsRpt/GrpHdr/CreDtTm|M|[1,1]|Date and time at which the message was<br>created.|
|**Initiating Party**<br>**Name**|/CstmrCdtTrfInitn/GrpHdr/InitgPty/Nm|O|[0,1]|Party that initiated the Payment Instruction|
|**Original Group**<br>**Information**<br>**and Status**|/CstmrPmtStsRpt/OrgnlGrpInfAndSts|M|[1,1]|Original group information concerning the group<br>of transactions, to which the status report<br>message refers to.|
|**Original**<br>**Message**<br>**Identification**|/CstmrPmtStsRpt/OrgnlGrpInfAndSts/Or<br>gnlMsgId|M|[1,1]|Identification of the original payment instruction.<br>Mapping from the original payment instruction:<br>/CstmrCdtTrfInitn/GrpHdr/MsgId|
|**Original**<br>**Creation Date**<br>**Time**|/CstmrPmtStsRpt/OrgnlGrpInfAndSts/Or<br>gnlCreDtTm|O|[0,1]|Date and time at which the original message<br>was created.<br>Mapping from the original payment instruction:<br>/CstmrCdtTrfInitn/GrpHdr/CreDtTm|

<!-- page 18 -->

|**Field Names**|**pain.002 Message Element (V13 -**<br>**pain.002.001.13)**|**Optionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Original**<br>**Number of**<br>**Transactions**|/CstmrPmtStsRpt/OrgnlGrpInfAndSts/Or<br>gnlNbOfTxs|O|[0,1]|Number of individual transactions contained in<br>the original message.<br>Mapping from the original payment instruction:<br>/CstmrCdtTrfInitn/GrpHdr/NbOfTxs|
|**Original**<br>**Control Sum**|/CstmrPmtStsRpt/OrgnlGrpInfAndSts/Or<br>gnlCtrlSum|O|[0,1]|Total of all individual amounts included in the<br>original message.<br>Mapping from the original payment instruction:<br>/CstmrPmtStsRpt/OrgnlGrpInfAndSts/OrgnlCtrlS<br>um|
|**Group Status**|/CstmrPmtStsRpt/OrgnlGrpInfAndSts/Gr<br>pSts|O|[0,1]|Purpose of the payment represented<br>Refer to Appendix E for NPP Status codes|
|**Status Reason**<br>**Code**|/CstmrPmtStsRpt/OrgnlGrpInfAndSts/Sts<br>RsnInf/Rsn/Cd|O|[0,1]|Reason for the group status.<br>Guidance to be provided by NPP FI|
|**Number Of**<br>**Transactions**<br>**Per Status**|/CstmrPmtStsRpt/OrgnlGrpInfAndSts/Nb<br>OfTxsPerSts/DtldNbOfTxs|O|[0, *]|Number of individual transactions contained in<br>the message, detailed per status.<br>Guidance to be provided by NPP FI|
|**Detailed status**|/CstmrPmtStsRpt/OrgnlGrpInfAndSts/Nb<br>OfTxsPerSts/DtldSts|O|[0,1]|Common transaction status for all individual<br>transactions reported.<br>Guidance to be provided by NPP FI|

<!-- page 19 -->

|**Field Names**|**pain.002 Message Element (V13 -**<br>**pain.002.001.13)**<br>**O**|**ptionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Detailed**<br>**Control Sum**|/CstmrPmtStsRpt/OrgnlGrpInfAndSts/Nb<br>OfTxsPerSts/DtldCtrlSum|O|[0,1]|Total of all individual amounts included in the<br>message, irrespective of currencies, detailed per<br>status.<br>Guidance to be provided by NPP FI|
|**Original**<br>**Payment**<br>**Information**<br>**and Status**|/CstmrPmtStsRpt/OrgnlPmtInfAndSts|O|[0, *]|Information concerning the original payment<br>information, to which the status report message<br>refers.|
|**Original**<br>**Payment**<br>**Information**<br>**Identification**|/CstmrPmtStsRpt/OrgnlPmtInfAndSts/Or<br>gnlPmtInfId|M|[1,1]|Original Payment Information Identification from<br>the underlying Payment Instruction.<br>Mapping from the original payment instruction:<br>/CstmrPmtStsRpt/OrgnlPmtInfAndSts/OrgnlPmtI<br>nfId|
|**Payment**<br>**Information**<br>**Status**|/CstmrPmtStsRpt/OrgnlPmtInfAndSts/P<br>mtInfSts|O|[0,1]|Specifies the status of the payment information<br>group.<br>Refer to Appendix E for NPP Status codes<br>Further Guidance to be provided by NPP FI|
|**Transaction**<br>**Information**<br>**and Status**|/CstmrPmtStsRpt/OrgnlPmtInfAndSts/TxI<br>nfAndSts|O|[0, *]|Provides information on the original transactions<br>to which the status report message refers.|
|**Transaction**<br>**Status**<br>**Identification**|/CstmrPmtStsRpt/OrgnlPmtInfAndSts/TxI<br>nfAndSts/StsId|O|[0,1]|Unique identification, assigned to the reported<br>status of the transaction<br>Guidance to be provided by NPP FI|

<!-- page 20 -->

|**Field Names**|**pain.002 Message Element (V13 -**<br>**pain.002.001.13)**|**Optionality**|**Multiplicity**|**Guidance**|
|---|---|---|---|---|
|**Original**<br>**Instruction**<br>**Identification**|/CstmrPmtStsRpt/OrgnlPmtInfAndSts/TxI<br>nfAndSts/OrgnlInstrId|O|[0,1]|Original Instruction Identification from the<br>underlying payment instruction.<br>Mapping from the original payment instruction:<br>/CstmrPmtStsRpt/OrgnlPmtInfAndSts/TxInfAndSt<br>s/OrgnlInstrId|
|**Original End to**<br>**End**<br>**Identification**|/CstmrPmtStsRpt/OrgnlPmtInfAndSts/TxI<br>nfAndSts/OrgnlEndToEndId|M|[1,1]|Original End to End Identification from the<br>underlying payment instruction.<br>Mapping from the original payment instruction:<br>/CstmrPmtStsRpt/OrgnlPmtInfAndSts/TxInfAndSt<br>s/OrgnlEndToEndId|
|**Transaction**<br>**Status**|/CstmrPmtStsRpt/OrgnlPmtInfAndSts/TxI<br>nfAndSts/TxSts|O|[0,1]|Specifies the status of a transaction, as<br>assigned by the FI<br>Refer to Appendix E for NPP Status codes<br>Further Guidance to be provided by NPP FI|
|**Status Reason**<br>**Information -**<br>**Reason Code**|/CstmrPmtStsRpt/OrgnlPmtInfAndSts/TxI<br>nfAndSts/StsRsnInf/Rsn/Cd|O|[0,1]|Rejection reason code only populated if<br>transaction status is RJCT.<br>Refer to Appendix F for common NPP reason<br>codes<br>Further guidance to be provided by NPP FI|
|**Status Reason**<br>**Information -**<br>**Additional info**|/CstmrPmtStsRpt/OrgnlPmtInfAndSts/TxI<br>nfAndSts/StsRsnInf/AddtlInf|O|[0, *]|Further details on the status reason. Additional<br>information can be used for several purposes<br>such as the reporting of repaired information.|

<!-- page 21 -->

|**Field Names**|**pain.002 Message Element (V13 -**<br>**pain.002.001.13)**|**Optionality**|**Multiplicity**|**Guidance**<br>Guidance to be provided by NPP FI.|
|---|---|---|---|---|
|**Acceptance**<br>**Date Time**|/Document/CstmrPmtStsRpt/OrgnlPmtI<br>nfAndSts/TxInfAndSts/AccptncDtTm|O|[0,1]|May be populated with the timestamp assigned<br>by the FI indicating from when the status is<br>'Accepted'.<br>Further guidance to be provided by NPP FI|

<!-- page 22 -->

### **Excluded Fields in NPP Pain.001**

The following fields are not typically used in NPP messages for the single credit transfer service and PayTo, however, if there is a need or requirement, please discuss with your NPP FI.

|**Field Name**|**ISO Tag**|
|---|---|
|Authorisation|Authstn|
|Initiation Source|InitnSrc|
|Requested Advice Type|ReqdAdvcTp|
|Payment Type Information|PmtTpInf|
|Pooling Adjustment Date|PoolgAdjstmntDt|
|Debtor Agent Account|DbtrAgtAcct|
|Charge Bearer|ChrgBr|
|Charges Account|ChrgsAcct|
|Charges Account Agent|ChrgsAcctAgt|
|Exchange Rate Information|XchgRateInf|
|Cheque Instruction|ChqInstr|
|Intermediary Agent 1|IntrmyAgt1|
|Intermediary Agent 1Account|IntrmyAgt1Acct|
|Intermediary Agent 2|IntrmyAgt2|
|Intermediary Agent 2Account|IntrmyAgt2Acct|
|Intermediary Agent 3|IntrmyAgt3|
|Intermediary Agent 3Account|IntrmyAgt3Acct|
|Creditor Agent Account|CdtrAgtAcct|
|Related Remittance Information|RltdRmtInf|
|Supplementary Data|SplmtryData|

<!-- page 23 -->

### **Excluded Fields in NPP Pain.002**

The following fields are not typically used in NPP messages for the single credit transfer service and PayTo, however, if there is a need or requirement, please discuss with your NPP FI.

|**Field Name**|**ISO Tag**|
|---|---|
|Forwarding Agent|FwdgAgt|
|Debtor Agent|DbtrAgt|
|Creditor Agent|CdtrAgt|
|Charges Information|ChrgsInf|
|Requested Collection Date|ReqdColltnDt|
|Creditor Scheme Identification|CdtrSchmeId|
|Settlement Information|SttlmInf|
|Mandate Related Information|MndtRltdInf|
|Ultimate Debtor Agent|UltmtDbtr/Agt|
|Debtor Agent|Dbtr/Agt|
|Debtor Agent Account|DbtrAgtAcct|
|Creditor Agent Account|CdtrAgtAcct|
|Creditor Agent|Cdtr/Agt|
|Supplementary Data|SplmtryData|

<!-- page 24 -->

## Appendix

### **Appendix A - Types of PayIDs**

|**PayID**|**Description**|**Customer**|**PayID Value-**|**PayID Value-**|
|---|---|---|---|---|
|**Type**||**Types**|**Formats**|**Example**|
|/TELI|Mobile, landline,<br>international numbers|Individuals<br>and<br>Businesses|<+ plus symbol><br><Numeric Country<br>Code><br><- hyphen><br><telephone<br>number>|+61-397656547<br>(landline) or<br>+61-423765879<br>(mobile)<br>+61-1800123456<br>(local free call)<br>+61-131234<br>(professional)|
|/EMAL|Email addresses|Individuals<br>and<br>Businesses|256 characters.<br>Must include @<br>symbol|npp@mail.com|
|/AUBN|Registered Business<br>Number, such as:<br>•<br>Australian Business<br>Numbers (ABNs),<br>•<br>Australian Company<br>Numbers ACNs),<br>•<br>Australian<br>Registered Body<br>Numbers (ARBNs),<br>•<br>Australian<br>Registered Scheme<br>Numbers(ARSNs)|Businesses<br>only|9- or 11-digit<br>number|601428737|
|/ORGN|Organisation ID<br>Includes either the<br>description of the type of<br>business and/or location of<br>the business)|Businesses<br>only|256 characters|aardvark plumbing<br>mosman nsw<br>tru blu loyalty<br>program|

<!-- page 25 -->

### **Appendix B - Category Purpose Codes**

|**Code**|**Usage**|
|---|---|
|SSBE|For Australian Government payments associated with Code of Operation.|
|SUPP|For eInvoicing payments.|
|SALA|For salary / payroll payments|
|TAXS|For payments made to a Federal (ATO), State, Territory or Local government|
|PENS|For superannuation payments|

For additional guidance for super, tax and payroll payments refer to the Message Usage Guidance in NPPA/Resources -guides-papers - Australian Payments Plus

### **Appendix C - Instruction Priority**

|**Instruction Priority**|**NPP Definition**|
|---|---|
|High|Unattended Message - does not require real-time response|
|Norm|Attended Message - requires real-time response|

Note: Further guidance to be provided by NPP FI

### **Appendix D – Purpose Codes**

|**Code**|**Usage**|
|---|---|
|SALA|For salary / payroll payments|
|TAXS|For payments made to a Federal (ATO), State, Territory or Local government|
|PENS|For superannuation payments|
|HLRV|For mortgage payments|
|UBIL|For utility Payments|
|LOAN|For loan payments|
|DEPD|For dependant support payments|
|GAMB|For gambling payments|
|RETL|For retail payments|
|PERS|For personal payment|

<!-- page 26 -->

|**Code**|**Usage**|
|---|---|
|GOVT|For government payments|
|REFU|For refund|
|OTHR|For other service payments|

Note: Further guidance to be provided by NPP FI on the Purpose Code usage.

### **Appendix E – Status Code**

|**Code**|**Usage**|
|---|---|
|ACTC|Initial File validation has been completed successfully; transactional validations<br>have not been started|
|ACSC|All the transactions in the file have been processed (group level), or the specific<br>transaction has been settled and completed (transaction level)|
|RJCT|Initial File validation has failed; transactional validations were not done (group<br>level), or the specific transaction has been rejected (transaction level)|
|PART|Partial Processing: Due to the volume/processing difficulties the bulk file is<br>processed in multiple portions|

Note: NPP FI may offer alternative status codes – further guidance will be by the NPP FI on the status codes usage.

### **Appendix F – Reason Codes**

|**Reason**<br>**Code**|**ISO Name**|**Description of the error**|
|---|---|---|
|AC02|Invalid Debtor<br>Account Number|<br>Debtor account number invalid, missing or not reachable via NPP|
|AC03|Invalid Creditor<br>Account Number|<br>Creditor account number invalid, missing or not reachable via<br>NPP|
|AC05|Closed Debtor<br>Account Number|<br>Debtor account number closed|
|AC06|Blocked Account|Invalid Debtor Account/Invalid Creditor Account|
|AC07|Closed Creditor<br>Account Number|<br>Creditor account number closed|

<!-- page 27 -->

|**Reason**<br>**Code**|**ISO Name**|**Description of the error**|
|---|---|---|
|AC13|Invalid Debtor<br>Account Type|Debit Account is not NPP reachable|
|AC14|Invalid Creditor<br>Account Type|Credit Account is not NPP reachable|
|AC15|Account Details<br>Changed|Debtor PayID is linked to a different account|
|AG01|Transaction<br>Forbidden|Debit/Credit account is not PayTo enabled|
|AG03|Transaction Not<br>Supported|Debit/Credit account is not NPP reachable|
|AGNT|Incorrect Agent|Account is not reachable for NPPpayment|
|AM01|Zero Amount|Transaction amount cannot be zero|
|AM02|Not Allowed<br>Amount|Transaction amount cannot be zero.|
|AM03|Not Allowed<br>Currency|Account to be debited cannot draw funds in AUD|
|AM04|Insufficient<br>Funds|The specified Debtor Account has insufficient funds (available<br>balance is too low)to cover the requested amount.|
|AM06|Too Low Amount|The requested amount is below the minimum allowed under the<br>PayTo agreement.|
|AM09|Wrong Amount|The PayTo payment amount in the instruction is not the amount<br>agreed or expected|
|AM12|Invalid Amount|Amount is invalid or missing|
|AM19|Invalid Group<br>Number of<br>Transactions|Number of transactions is invalid or missing|
|AM21|Limit Exceeded|The requested amount exceeds the agreed limit between the<br>debtor and the bank|
|BE06|Unknown End<br>Customer|Account does not exist or exists but cannot be debited or accept<br>funds.|
|BE08|Missing Debtor<br>Name|The information regarding the Payer Customer Name is required<br>but notprovided.|
|BE22|Missing Creditor<br>Name|The information regarding the Payee Customer Name is required<br>but notprovided.|
|CH20|Decimal Points<br>Not Compatible<br>with Currency|The amount does not have two or zero fraction digits.|
|CH21|Required<br>Compulsory<br>Element Missing|One or more mandatory fields have not been provided.|

<!-- page 28 -->

|**Reason**|**ISO Name**|**Description of the error**|
|---|---|---|
|**Code**|||
|CURR|Incorrect<br>Currency|Currency of the payment is incorrect|
|DT02|Invalid Creation<br>Date|Invalid creation date and time in Group Header (e.g. historic date)|
|DT04|Future Date not<br>Supported|Future dated payments not supported.|
|FF10|Bank System<br>ProcessingError|File or transaction cannot be processed due to technical issues at<br>the bank side|
|MD01|No Mandate|PayTo agreement ID is missingin thepayment instruction|
|NARR|Narrative|The NPP Payment was rejected, and the reason is carried in the<br>Additional Information block.|
|NAUT|Not Authorised|The PayTo Payment Request contents do not align with the<br>agreement terms|
|TD03|Incorrect File<br>Structure|The file format is incomplete or invalid.|

Note: NPP FI may offer alternative reason codes - further guidance to be provided by NPP FI on the reason codes usage.
