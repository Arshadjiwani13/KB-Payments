---
document_id: g01-010
title: EPC — Guidance on Reason Codes for SCT R-transactions (EPC135-18 v6.1, 2026)
group: G01
group_title: Retail Low-Value Payments
also_in:
- G14
source: European Payments Council
regulator: EPC
jurisdiction: EU
doc_type: guideline
tier: 1A
status: in-force
effective_date: '2026-09-30'
licence: public
source_url: https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC135-18%20v6.1%20Guidance%20on%20Reason%20Codes%20for%20SCT%20R-transactions.pdf
format: pdf
page_count: 19
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 98084c52b109792ff0c2c7d66174ee50c19ee14a2ecfe446a30903433043163f
converter: pymupdf4llm/2.0
tags:
- epc
- eu
- g01
- guideline
---

# EPC — Guidance on Reason Codes for SCT R-transactions (EPC135-18 v6.1, 2026)

> **Publisher:** European Payments Council · **Jurisdiction:** EU · **Type:** guideline · **Tier:** 1A · **Status:** in-force · **Date:** 2026-09-30  
> **Source:** <https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC135-18%20v6.1%20Guidance%20on%20Reason%20Codes%20for%20SCT%20R-transactions.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 19 · **Original:** [g01-010-epc-guidance-on-reason-codes-for-sct-r-transactions-epc135-1.pdf](../originals/g01-010-epc-guidance-on-reason-codes-for-sct-r-transactions-epc135-1.pdf)  
> Authoritative mapping of ISO reason codes (AC01, AM04, MS03 ...) to SCT rejects, returns and recalls

---

<!-- page 1 -->

## **Guidance On Reason Codes**

**For SCT R-transactions EPC135-18 Version 2.0 Date issued: 27 May 2019**

**European Payments Council AISBL** Cours Saint-Michel, 30 - B - 1040 Brussels T +32 2 733 35 33 Entreprise N°0873.268.927 secretariat@epc-cep.eu

# **Guidance On Reason Codes For SCT R-transactions**

**EPC135-18 / Version 6.1 / Date of Publication: 30 September 2026 Public**

<!-- page 2 -->

### **1. SCT R-transaction definition**

The content of this document applies to the SEPA Credit Transfer (SCT) rulebook.

Some SCT transactions require exception handling, because one of the parties involved does not or cannot process the transaction in the normal way. This exception handling involves the sending of messages called R-transactions because their names all start with an R: Rejects, Recalls, Request for Recall by the Originator (RFRO) and Returns. The definitions of the various R-transactions are outlined in the Exception Processing Flow section of the SCT rulebook. The rulebook also defines in a separate section an SCT Inquiry process for a Claim of Non-Receipt, and for a Claim for Value Date Correction.

The type of R-transaction used depends on the point in time in the processing chain at which the R-transaction is initiated or sent as well as on the party initiating or sending the R-transaction. The process of exception handling starts at the point in the process where the problem is detected.

It is important to note that a SCT scheme participant must channel Rejects, Recalls, RFROs, Returns and SCT Inquiries through the same Clearing and Settlement Mechanism (CSM<sup>1</sup> ) used for the clearing and settlement of the initial SCT transaction, unless otherwise agreed between the SCT scheme participants.

The R-transactions and the SCT Inquiries foreseen within the SCT scheme must be initiated within the timeline described below. It is pointed out that the Beneficiary PSP is in breach with the SCT rulebook if it does not send **its answer:**

- to a Recall or an RFRO within **15** Banking Business Days following the receipt of the Recall or the RFRO from the Originator PSP;

- to an SCT Inquiry within **10** Banking Business Days following the receipt of the SCT inquiry from the Originator PSP.

> 1 For the definition of the term CSM in this guidance document, we refer to Chapter 7 of the rulebook

<!-- page 3 -->

### **2. Issues reported in the use of SCT R-transaction reason codes**

Some SCT scheme participants, when acting as a Beneficiary PSP, are not applying the correct R-transaction reason codes. Therefore, all scheme participants are reminded to use the correct SCT R-transaction reason codes described in the SCT rulebook. Section 3 of this document provides guidance to the SCT scheme participants about the reason codes to be used to report specific SCT transaction issues, SCT inquiries and related responses.

<!-- page 4 -->

SCT scheme participants should avoid the use of general codes when a more precise reason can be given which is not legally forbidden in the country of the Beneficiary PSP. However, there are some restrictions in the use of R-transaction reason codes due to national legislation (e.g., data protection laws).

### **3. Guidance in using SCT R-transaction and SCT Inquiry reason codes**

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|AC01|Incorrect<br>Account<br>Number|Account identifier<br>invalid or incorrect<br>(i.e. invalid IBAN or<br>account number<br>does not exist).|Reject,<br>Return.|Reject:<br>• Invalid format of the<br>IBAN;<br>• IBAN not existing at the<br>Beneficiary PSP level.<br>Return: IBAN not existing<br>at Beneficiary PSP level.|• Beneficiary gave invalid<br>IBAN;<br>• Originator used wrong<br>IBAN data from its<br>customers’ database;<br>• Originator had technical<br>problem during the<br>processing of the SCT<br>instruction issuance.|Originator to contact<br>the Beneficiary to get<br>the correct IBAN of<br>the Beneficiary.|
|AC03|Invalid<br>Creditor<br>Account<br>Number|Wrong unique<br>identifier of the<br>Beneficiary<br>account.|RFRO.|Originator has made an<br>SCT transaction which was<br>addressed to a wrong<br>IBAN.|Originator itself selected or<br>entered a wrong IBAN of the<br>Beneficiary when issuing the<br>SCT instruction.|Originator:<br>• Adapt this<br>internal SCT<br>instruction<br>issuance<br>processes to<br>avoid the<br>selection of a<br>wrong IBAN in<br>the future;<br>• Pay more<br>attention in<br>selecting/|

<!-- page 5 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||||entering the IBAN<br>when issuing a<br>SCT instruction.|
|AC04|Closed<br>Account<br>Number|Account closed.|Return,<br>Negative<br>answer to a<br>Recall or to a<br>RFRO.|The account of the<br>Beneficiary is closed at the<br>Beneficiary PSP.<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. MS03**<br>**could be used as an**<br>**alternative.**|Beneficiary closed his account<br>since the last time the<br>Originator made a SCT<br>instruction to this Beneficiary.|Originator to contact<br>the Beneficiary for<br>the new account.|
|AC06|Blocked<br>Account|Account blocked.|Return.|Account blocked for any<br>financial transaction.|• Beneficiary PSP has<br>blocked the account due<br>to a Court Order;<br>• Beneficiary PSP has<br>blocked the account (e.g.,<br>suspicion of misuse,<br>request from the<br>Beneficiary).|Originator to contact<br>the Beneficiary for<br>alternative account/<br>solution to pay.|
|ACNR|Accepted<br>Claim Non-<br>Receipt|Inter-PSP positive<br>response to Claim<br>Non-Receipt.|Positive<br>answer to<br>SCT Inquiry<br>“Claim Non-<br>Receipt”.|The Beneficiary PSP<br>confirms to have credited<br>the initial SCT transaction<br>on the IBAN of the<br>Beneficiary. It provides the<br>Originator PSP with the<br>date on which this SCT|No root cause to be defined.|Originator PSP to<br>report back to the<br>Originator that its<br>SCT instruction was<br>processed according<br>to his/her<br>instructions.|

<!-- page 6 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||transaction has been<br>credited.|||
|ACVA|Accepted<br>Value Date<br>Adjustment|Inter-PSP positive<br>response to Claim<br>for Value Date<br>Correction.|Positive<br>answer to<br>SCT Inquiry<br>“Claim for<br>Value Date<br>Correction”.|The Beneficiary PSP:<br>• Accepts to correct the<br>currently applied value<br>date of the SCT<br>transaction; and<br>• Requests an interest<br>compensation from the<br>Originator PSP**before**<br>it executes this<br>correction.|The cause for the claimed<br>incorrect value date lies not<br>with the Beneficiary PSP.|Originator PSP to pay<br>first the interest<br>compensation to the<br>Beneficiary PSP.|
|AG01|Transaction<br>Forbidden|Credit transfer<br>forbidden on this<br>account (e.g.,<br>savings account).|Return.|A SCT transaction cannot<br>be booked on this type of<br>account.|Beneficiary gave information<br>of an account on which SCT<br>transactions cannot be<br>booked.|Originator to contact<br>the Beneficiary to<br>agree on another<br>payment instrument.|
|AG02|Invalid Bank<br>Operation<br>Code|Operation code/<br>transaction code<br>incorrect, invalid<br>file format.|Reject,<br>Return.|The identification code of<br>the scheme (i.e. service<br>level or local instrument)<br>specified in the message is<br>incorrect.<br>**For specific XML file**<br>**setting issues (i.e. invalid**<br>**file format), please use**<br>**FF01 instead.**|Originator: technical error or<br>error due to the processing of<br>the SCT transaction or the file<br>containing SCT instructions.|Originator to correct<br>the wrong<br>information.|
|AM04|Insufficient<br>Funds|Insufficient funds<br>on the account.|Negative<br>answer to a|There are not enough<br>funds on the Beneficiary’s<br>account to debit the full|Insufficient funds on the<br>Beneficiary’s account.|Originator (and<br>Originator PSP if it<br>concerns a Recall due|

<!-- page 7 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
||||Recall or to a<br>RFRO.|amount of the Recall or of<br>the RFRO.<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. CUST**<br>**could be used as an**<br>**alternative.**||to an error made by<br>the Originator PSP<br>itself) to contact the<br>Beneficiary directly<br>to obtain back the<br>funds outside the<br>Recall - or the RFRO<br>procedures of the<br>SCT scheme.|
|AM05|Duplication|Duplicate payment.|Reject,<br>Return.|CSM or Beneficiary PSP<br>considers that an identical<br>SCT transaction had been<br>sent or processed very<br>recently.|Originator/ Originator PSP:<br>technical or human error.|Originator/<br>Originator PSP to<br>check if the<br>transaction is really<br>duplicated.|
|AM09|Wrong<br>Amount|Wrong amount.|RFRO.|Originator has made an<br>SCT instruction for an<br>amount higher than<br>intended.|Originator: technical or<br>human error.|Originator to adapt<br>this internal SCT<br>instruction issuance<br>processes to avoid<br>transferring wrong<br>amounts in the<br>future.|
|ARDT|The<br>Transaction<br>Has Already<br>Been<br>Returned|Already returned<br>transaction.|Negative<br>answer to a<br>Recall or to a<br>RFRO;<br>Negative<br>answer to<br>SCT Inquiry|• Negative answer to a<br>Recall or to a RFRO: the<br>Beneficiary has already<br>transferred back the<br>funds to the Originator<br>(via SCT, SCT Inst or|• Not applicable.|• No action.|

<!-- page 8 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
||||“Claim Non-<br>Receipt”.|another payment<br>means).<br>• Negative answer to SCT<br>Inquiry “Claim Non-<br>Receipt”: the<br>Beneficiary PSP had<br>not been able to<br>process the initial SCT<br>transaction.|• See the provided Return<br>reason code for the SCT<br>transaction.|• See the<br>suggested actions<br>for the SCT<br>Return reason<br>code.|
|ARJT|Already<br>Rejected<br>Transaction|Already rejected<br>transaction.|Negative<br>answer to<br>SCT Inquiry<br>“Claim Non-<br>Receipt”.|The Beneficiary PSP had<br>not been able to process<br>the initial SCT transaction.|See the provided Reject<br>reason code for the SCT<br>transaction.|See the suggested<br>actions for the SCT<br>Reject reason code.|
|BE04|Missing<br>Creditor<br>Address|Account address<br>invalid.|Return.|Address of the Beneficiary<br>is not provided in the SCT<br>transaction.|Missing or invalid address in<br>case it is necessary for further<br>processing.|Originator PSP to ask<br>the Originator to<br>provide the address<br>of the Beneficiary.|
|CERI|Check ERI|The credit transfer<br>is not tagged as an<br>Extended<br>Remittance<br>Information (ERI)<br>transaction but<br>contains ERI.|Reject.|The SCT instruction is not<br>tagged as an Extended<br>Remittance Information<br>(ERI) instruction but<br>contains ERI.|Error is made at the level of<br>the Originator or the<br>Originator PSP system when<br>creating the payment<br>message.|Originator PSP to<br>check its processes<br>and possibly revert to<br>the Originator.|
|CNOR|Creditor Bank<br>Is Not<br>Registered|Beneficiary PSP is<br>not registered|Reject,<br>Return.|Beneficiary PSP is not/ no<br>longer registered as a SCT|Beneficiary PSP not/ no<br>longer declared as (indirect)<br>participant to this CSM.|Originator to ask the<br>Beneficiary how that<br>Beneficiarycan|

<!-- page 9 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||under this BIC in<br>the CSM.||scheme participant under<br>this BIC at the CSM.||receive SCT<br>transactions via<br>another PSP.|
|CUST|Requested By<br>Customer|a. By request of<br>the Originator<br>without any<br>reason<br>specified.<br>b. Refusal by the<br>Beneficiary.|a. RFRO.<br>b. Negative<br>answer<br>to a<br>Recall or<br>to a<br>RFRO.|a. Originator wishes to<br>recover the funds of an<br>earlier settled SCT<br>transaction.<br>b. Beneficiary does not<br>want to honour the<br>Recall or the RFRO.|a. The Originator does not<br>give a specific reason to<br>recover the funds.<br>b. Beneficiary claims to be<br>entitled to the received<br>funds.|a. No action.<br>b. Originator (and<br>Originator PSP if<br>it concerns a<br>Recall due to an<br>error made by<br>the Originator<br>PSP itself) to<br>contact the<br>Beneficiary<br>directly to obtain<br>back the funds<br>outside the Recall<br>or the RFRO<br>procedures of the<br>SCT scheme.|
|CVAA|Correct Value<br>Date Already<br>Applied|Inter-PSP negative<br>response to Claim<br>for Value Date<br>Correction.|Negative<br>answer to<br>SCT Inquiry<br>“Claim for<br>Value Date<br>Correction”.|The Beneficiary PSP rejects<br>the claim to correct the<br>currently applied value<br>date of the SCT<br>transaction.|The Beneficiary PSP claims to<br>have applied the correct<br>value date as outlined in the<br>SCT transaction.|Originator PSP to<br>explain to the<br>Originator that the<br>SCT instruction has<br>been executed<br>according to the<br>instructions of the<br>Originator.|

<!-- page 10 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|DNOR|Debtor Bank<br>Is Not<br>Registered|Originator PSP is<br>not registered<br>under this BIC in<br>the CSM.|Reject.|Originator PSP is not/no<br>longer registered as a SCT<br>scheme participant under<br>this BIC at the CSM.|The Originator PSP sends SCT<br>transactions by mistake to its<br>former CSM.|• Originator PSP to<br>rout its SCT<br>transaction to its<br>current CSM;<br>• Contact<br>Originator to<br>agree on another<br>means of<br>payment with the<br>Beneficiary.|
|DUPL|Duplicate<br>Payment|Duplicate Sending.|Recall.|Originator or Originator<br>PSP detects itself a<br>duplicate SCT transaction<br>and tries to recover the<br>funds of this duplication.|Originator/ Originator PSP:<br>technical or human error.|Originator and/or<br>Originator PSP: no<br>action apart of<br>setting up measures<br>preventing the<br>duplicate initiation<br>and/or exchange of<br>SCT transactions<br>from happening in<br>the future.|
|ED05|Settlement<br>Failed|Settlement of the<br>SEPA Credit<br>Transfer failed.|Reject.|The Originator PSP or the<br>CSM must report a<br>settlement failure.|The inter-PSP SCT funding<br>facilities of the Originator PSP<br>are insufficient to settle this<br>transaction.|Action depends on<br>the SLA between the<br>Originator PSP and<br>the CSM.|
|ERIN|ERI Option<br>Not<br>Supported|The Extended<br>Remittance<br>Information (ERI)|Reject,<br>Return.|•<br>Reject: the Originator<br>PSP and/or the<br>addressed Beneficiary|The Originator PSP and/or<br>Beneficiary PSP do not<br>support the ERI option.|At the discretion of<br>the Originator on<br>how to proceed<br>further.|

<!-- page 11 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||option is not<br>supported.||PSP do not support the<br>ERI option.<br>•<br>Return: The addressed<br>Beneficiary PSP does<br>not support the ERI<br>option.|||
|FF01|Invalid File<br>Format|Operation/<br>transaction code<br>incorrect, invalid<br>file format.|Reject|Issues with XML-file<br>specific settings:<br>• XML file was not duly<br>filled out or is not<br>correct;<br>• There is a syntax error<br>in the file;<br>• Originator PSP or its<br>CSM did not complete<br>a XSD check before<br>submittingthe file.|• Originator;<br>• Originator PSP;<br>• CSM.|Repair the XML file.|
|FOCR|Following<br>Cancellation<br>Request|Positive answer to<br>the Recall.|Positive<br>answer to a<br>Recall or to a<br>RFRO.|Beneficiary PSP or the<br>Beneficiary accepts the<br>Recall request or the RFRO<br>to reimburse the funds to<br>the Originator or to the<br>Originator PSP.|Not applicable.|Not applicable.|
|FRAD|Fraudulent<br>Origin|Fraudulent<br>originated credit<br>transfer.|Recall.|Originator or Originator<br>PSP detects a fraudulent<br>SCT transaction and tries<br>to recover the funds.|• Originator claims to be a<br>victim of a fraudulently<br>executed SCT transaction;<br>• Fraudsters manipulated<br>the SCT applications or|Originator and/or<br>Originator PSP: no<br>action apart of<br>setting up measures<br>preventingsuch|

<!-- page 12 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
||||||systems of the Originator<br>PSP to execute afterwards<br>fraudulent transactions.|fraudulent SCT<br>transactions from<br>happening in the<br>future.|
|LEGL|Legal<br>Decision|Legal reasons.|Negative<br>answer to a<br>Recall or to a<br>RFRO.|Beneficiary PSP is not<br>allowed to reimburse the<br>funds following the Recall<br>or the RFRO from the<br>Originator PSP.|The funds cannot be<br>reimbursed for legal reasons.|Originator (and<br>Originator PSP if it<br>concerns a Recall due<br>to an error made by<br>the Originator PSP<br>itself) to contact the<br>Beneficiary directly<br>to obtain back the<br>funds outside the<br>Recall or the RFRO<br>procedures of the<br>SCT scheme.|
|MD07|End<br>Customer<br>Deceased|Beneficiary<br>deceased.|Return.|Beneficiary deceased<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. In this**<br>**case MS03 can be used as**<br>**alternative.**|Not applicable.|No action.|
|MODI|Modified As<br>Per Request|Inter-PSP<br>**confirmed**positive<br>response to Claim<br>for Value Date<br>Correction.|**Confirmed**<br>positive<br>answer to<br>SCT Inquiry<br>“Claim for|The Beneficiary PSP<br>confirms to have corrected<br>the value date of the<br>booked SCT transaction on|The Beneficiary PSP:<br>• Has well received the<br>interest compensation<br>from the Originator PSP<br>followingthe Beneficiary|Originator PSP to pay<br>the interest<br>compensation when<br>the Beneficiary PSP<br>has sent the code|

<!-- page 13 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
||||Value Date<br>Correction”.|the IBAN of the<br>Beneficiary.|PSP’s positive answer to<br>the SCT Inquiry “Claim for<br>Value Date Correction”<br>containing the code<br>ACVA; or<br>• Does not request an<br>interest compensation at<br>all; or<br>• Cannot request an<br>interest compensation<br>because the calculation<br>results in a negative<br>amount; or<br>• Requests the Originator<br>PSP to pay the interest<br>compensation a later<br>point in time. The code<br>VADA (Value Date<br>Adjustment) marks such<br>request.|VADA in the<br>confirmed positive<br>answer.|
|MS02|Not Specified<br>Reason<br>Customer<br>Generated|By order of the<br>Beneficiary.|Return.|Refusal by Beneficiary at<br>presentation of the SCT<br>transaction to the<br>Beneficiary PSP.|The Beneficiary PSP acts on<br>behalf of the Beneficiary<br>following an instruction from<br>the Beneficiary for not<br>accepting funds from a<br>specific account, Originator or<br>via a specific payment<br>scheme.|Originator to contact<br>the Beneficiary<br>directly how the<br>Originator should<br>settle any financial<br>obligation towards<br>the Beneficiary.|

<!-- page 14 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|MS03|Not Specified<br>Reason<br>Agent<br>Generated|Reason not<br>specified.|Reject,<br>Return.|Only to be used in case<br>national legislation (e.g.,<br>data protection laws) does<br>not allow the use of AC04,<br>RR01, RR02, RR03 and<br>RR04.<br>**Note: limit the use of the**<br>**reason code MS03 and**<br>**select the appropriate**<br>**reason code in the list.**||Originator to contact<br>the Beneficiary<br>directly how the<br>Originator should<br>settle any financial<br>obligation towards<br>the Beneficiary.|
|NERI|No ERI|The SEPA Credit<br>Transfer is tagged<br>as an Extended<br>Remittance<br>Information (ERI)<br>transaction but<br>does not contain<br>ERI.|Reject.|The SCT instruction is<br>tagged as an Extended<br>Remittance Information<br>(ERI) instruction but does<br>not contain ERI.|Error is made at the level of<br>the Originator or the<br>Originator PSP system when<br>creating the payment<br>message (file).|• Originator to re-<br>submit its SCT<br>instruction (file)<br>with ERI included;<br>• Originator PSP to<br>check its<br>processes and<br>possibly revert to<br>the Originator.|
|NOAS|No Answer<br>From<br>Customer|No response from<br>Beneficiary.|Negative<br>answer to a<br>Recall or to a<br>RFRO.|Originator or Originator<br>PSP tries to recover funds<br>from a previously executed<br>SCT transaction.|• Beneficiary PSP is not able<br>to reach the Beneficiary;<br>• The Beneficiary does not<br>reply to the authorization<br>demands from the<br>Beneficiary PSP to<br>reimburse the funds to<br>the Originator or the<br>Originator PSP.|Originator (and<br>Originator PSP if it<br>concerns a Recall due<br>to an error made by<br>the Originator PSP<br>itself) to contact the<br>Beneficiary directly<br>to obtain back the<br>funds outside the|

<!-- page 15 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||||Recall -or the RFRO<br>procedures of the<br>SCT scheme.|
|NOOR|No Original<br>Transaction<br>Received|Original Credit<br>Transfer never<br>received.|Negative<br>answer to a<br>Recall or to a<br>RFRO;<br>Negative<br>answer to<br>SCT Inquiry<br>“Claim Non-<br>Receipt”.|Beneficiary PSP or<br>Beneficiary denies having<br>received the initial SCT<br>transaction.|• Recall or RFRO: this<br>request has been<br>addressed to the wrong<br>Beneficiary PSP or<br>Beneficiary.<br>• Negative answer to SCT<br>Inquiry “Claim Non-<br>Receipt”: the Beneficiary<br>PSP has not received the<br>initial SCT transaction.|Originator PSP to<br>address the Recall,<br>the RFRO or the SCT<br>Inquiry to the correct<br>Beneficiary PSP or<br>Beneficiary.|
|RC01|Bank<br>Identifier<br>Incorrect|PSP identifier<br>incorrect (i.e.<br>invalid BIC).|Reject,<br>Return.|BIC of the scheme<br>participant is not correct.|• Originator: the provided<br>BIC for a non-EEA SEPA<br>SCT transaction is not<br>complete (BIC8 instead of<br>BIC11);<br>• CSM or Beneficiary PSP:<br>the provided BIC in the<br>inter-PSP message does<br>not exist in their BIC<br>database.|• Originator to<br>contact the<br>Beneficiary for<br>the correct BIC<br>for a non-EEA<br>SEPA SCT<br>transaction;<br>• Originator PSP to<br>allocate the<br>correct and<br>complete BIC of<br>the Beneficiary<br>PSP in the inter-<br>PSP message.|

<!-- page 16 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|RJNR|Rejected<br>Claim Non-<br>Receipt|Inter-PSP negative<br>response to Claim<br>Non-Receipt.|Negative<br>answer to<br>SCT Inquiry<br>“Claim Non-<br>Receipt”|The Beneficiary PSP states<br>a more precise reason for<br>rejecting the SCT inquiry.<br>One of the following codes<br>must be provided:**NOOR,**<br>**RNPR, ARJT, ARDT or**<br>**RR04**.|• NOOR: it was never<br>received;<br>• RNPR: it was received but<br>it was not processable;<br>• ARJT: it has already been<br>rejected;<br>• ARDT: it has already been<br>returned;<br>• RR04: a regulatory<br>reason.|See suggested<br>actions under the<br>reason codes NOOR,<br>RNPR, ARJT, ARDT<br>and RR04.|
|RJVA|Rejected<br>Value Date<br>Adjustment|Inter-PSP negative<br>response to Claim<br>for Value Date<br>Correction.|Negative<br>answer to<br>SCT Inquiry<br>“Claim for<br>Value Date<br>Correction”.|The Beneficiary PSP rejects<br>the claim to correct the<br>currently applied value<br>date of the SCT<br>transaction.|The Beneficiary PSP rejects<br>the value date correction<br>because<br>• the debit date of the SCT<br>transaction exceeds the<br>13 months preceding the<br>submission date of the<br>SCT inquiry;<br>• the SCT transaction has a<br>debit date prior to 17<br>November 2019 being the<br>entry-into-force date of<br>the SCT Inquiry<br>procedure.|No further action.|
|RNPR|Original<br>Transaction<br>Received but|Original<br>Transaction|Negative<br>answer to<br>SCT Inquiry|The Beneficiary PSP is not<br>able to process the SCT|In case the Beneficiary PSP<br>cannot process the SCT|Originator PSP and<br>Beneficiary PSP may<br>contact each other|

<!-- page 17 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
||Not<br>Processable|Received but Not<br>Processable.|“Claim Non-<br>Receipt”.|transaction at this point in<br>time.|transaction for a reason other<br>than ARJT, ARDT and RR04.|on how to possibly<br>resolve the issue<br>causing the non-<br>execution of the SCT<br>transaction.|
|RR01|Missing<br>Debtor<br>Account Or<br>Identification|Regulatory Reason.|Reject,<br>Return.|Missing Originator account<br>details.|Specification of the<br>Originator’s account or<br>unique identification needed<br>for reasons of regulatory<br>requirements is insufficient or<br>missing.|Originator PSP to<br>check the transaction<br>and if necessary<br>repair the transaction<br>by completing the<br>Originator account.|
|RR02|Missing<br>Debtor’s<br>Name Or<br>Address|Regulatory Reason.|Reject,<br>Return.|• Missing Originator<br>name (address is<br>optional field for EEA<br>SCT transactions);<br>• Missing address of the<br>Originator for non-EEA<br>SCT transactions;<br>• Provided address<br>format of the<br>Originator is invalid or<br>no longer allowed.<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. MS03**<br>**could be used as an**<br>**alternative.**|Specification of the<br>Originator’s name and/or<br>address needed for<br>regulatory requirements is<br>insufficient or missing.|Originator PSP to<br>repair the transaction<br>by completing the<br>Originator’s name<br>and/or address<br>information.|

<!-- page 18 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|RR03|Missing<br>Creditor’s<br>Name Or<br>Address|Regulatory Reason.|Reject,<br>Return.|• Missing Beneficiary’s<br>name (address is<br>optional field);<br>• Provided address<br>format of the<br>Beneficiary is invalid or<br>no longer allowed.<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. MS03**<br>**could be used as an**<br>**alternative.**|Specification of the<br>Beneficiary’s name needed<br>for regulatory requirements is<br>insufficient or missing.|Originator PSP to<br>repair the transaction<br>by completing the<br>Beneficiary’s name.|
|RR04|Regulatory<br>Reason|Regulatory Reason.|<br>Reject,<br>Return;<br>Negative<br>answer to<br>SCT Inquiry<br>“Claim Non-<br>Receipt”.|Only to be used for<br>Regulatory Reasons other<br>than RR01, RR02 or RR03.<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. MS03**<br>**could be used as an**<br>**alternative except to a**<br>**negative answer to a SCT**<br>**Inquiry “Claim Non-**<br>**Receipt” (please refer to**<br>**the code RJNR). **|Potential hit due to AML,<br>Embargo or Counter-<br>Terrorist-Financing reasons.|Originator to contact<br>the Originator PSP.|

<!-- page 19 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|TECH|Technical<br>Problem|Technical problems<br>resulting in<br>erroneous SCTs.|Recall.|Originator or Originator<br>PSP detects a technical<br>problem with the result of<br>incorrect SCT transactions<br>sent out. Originator or<br>Originator PSP tries to<br>recover the funds.|• Technical issue at the<br>applications or systems of<br>the Originator itself when<br>creating the SCT<br>instruction(s) or files;<br>• Technical issue at the SCT<br>applications or systems of<br>the Originator PSP itself<br>when handling the SCT<br>instruction(s)/ files or in<br>their conversion into SCT<br>transactions for further<br>inter-PSPprocessing.|Originator and/or<br>Originator PSP: no<br>action apart of<br>setting up measures<br>preventing such<br>technical problems<br>from happening in<br>the future.|
|TM01|Cut Off Time|File received after<br>Cut-off Time.|Reject.|The CSM has not received<br>the initial SCT transaction<br>(files) within the cut-off<br>time deadline defined by<br>that CSM.|Connection, processing or<br>validation issue at any step<br>starting from the Originator<br>PSP to the CSM(s).|Originator PSP to re-<br>submit the SCT<br>transactions before<br>the next cut-off time.|
