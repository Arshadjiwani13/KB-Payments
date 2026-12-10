---
document_id: g14-011
title: EPC — Guidance on reason codes for SCT Inst R-transactions (EPC059-18 v7.1, 2026)
group: G14
group_title: Payment Operations
also_in:
- G01
- G07
source: European Payments Council
regulator: EPC
jurisdiction: EU
doc_type: guideline
tier: 1A
status: in-force
effective_date: '2026-09-30'
licence: public
source_url: https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC059-18%20v7.1%20Guidance%20on%20Reason%20Codes%20for%20SCT%20Inst%20R-transactions.pdf
format: pdf
page_count: 20
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 69ebdf8f5a979549d98221e6f40d03b358c85d5a8240055a5ab5074d21246934
converter: pymupdf4llm/2.0
tags:
- epc
- eu
- g14
- guideline
- instant-payments
- sepa
---

# EPC — Guidance on reason codes for SCT Inst R-transactions (EPC059-18 v7.1, 2026)

> **Publisher:** European Payments Council · **Jurisdiction:** EU · **Type:** guideline · **Tier:** 1A · **Status:** in-force · **Date:** 2026-09-30  
> **Source:** <https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC059-18%20v7.1%20Guidance%20on%20Reason%20Codes%20for%20SCT%20Inst%20R-transactions.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 20 · **Original:** [g14-011-epc-guidance-on-reason-codes-for-sct-inst-r-transactions-epc.pdf](../originals/g14-011-epc-guidance-on-reason-codes-for-sct-inst-r-transactions-epc.pdf)  
> R-transaction codes for instant SEPA — rejects within 10 s, recalls, requests for status update under 24x7 operations

---

<!-- page 1 -->

**Guidance On Reason Codes For SCT R-transactions EPC135-18 Version 2.0 Date issued: 27 May 2019**

**European Payments Council AISBL** Cours Saint-Michel, 30 - B - 1040 Brussels T +32 2 733 35 33 Entreprise N°0873.268.927 secretariat@epc-cep.eu

**Guidance On Reason Codes for SCT Inst R-transactions**

**EPC059-18 / Version 7.1 / Date of Publication: 30 September 2026 Public**

<!-- page 2 -->

# **1. SCT Inst R-transaction definition**

The content of this document applies to the SEPA Instant Credit Transfer (SCT Inst) rulebook.

Some SCT Inst transactions require exception handling, because one of the parties involved does not or cannot process the transaction in the normal way. This exception handling involves the sending of messages called R-transactions because their names all start with an R: Rejects, Recalls and Requests for Recall by the Originator (RFRO). The definitions of the various R-transactions are outlined in the Exception Processing Flow section of the SCT Inst rulebook.

The type of R-transaction used depends on the point in time in the processing chain at which the R-transaction is initiated or sent as well as on the party initiating or sending the R-transaction. The process of exception handling starts at the point in the process where the problem is detected.

It is important to note that a SCT Inst scheme participant must channel Rejects, Recalls and RFROs through the same Clearing and Settlement Mechanism (CSM<sup>1</sup> ) used for the clearing and settlement of the initial SCT Inst transaction, unless otherwise agreed between the SCT Inst scheme participants.

The R-transactions foreseen within the SCT Inst scheme must be processed within the timeline described below. It is pointed out that the Beneficiary PSP is in breach with the SCT Inst scheme rulebook if it does not send **its answer** to a Recall or a RFRO within **15** Banking Business Days following the receipt of the Recall or the RFRO from the Originator PSP.

> 1 For the definition of the term CSM in this guidance document, we refer to Chapter 7 of the SCT Inst rulebook

<!-- page 3 -->

# **2. Issues reported in the use of SCT Inst R-transaction reason codes**

Some SCT Inst scheme participants, when acting as a Beneficiary PSP, are not applying the correct R-transaction reason codes. Therefore, all scheme participants are reminded to use the correct SCT Inst R-transaction reason codes described in the SCT Inst rulebook.

Section 3 of this document provides guidance to the SCT Inst scheme participants about the reason codes to be used to report specific SCT Inst transaction issues.

SCT Inst scheme participants should avoid the use of general codes when a more precise reason can be given which is not legally forbidden in the country of the Beneficiary PSP. However, there are some restrictions in the use of R-transaction reason codes due to national legislation (e.g., data protection laws).

<!-- page 4 -->

# **3. Guidance in using SCT Inst R-transaction reason codes**

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|AB05|Timeout<br>Creditor<br>Agent|Transaction<br>stopped due to<br>timeout at the<br>Creditor Agent.|Reject.|Beneficiary PSP has not<br>received the initial SCT Inst<br>Transaction within the<br>time-out deadline defined<br>by the SCT Inst rulebook,<br>or within a shorter<br>timeline agreed on a<br>bi/multilateral basis.|Connection, processing or<br>validation issue at any step<br>starting from the Originator<br>PSP, across the CSM(s) up to<br>the Beneficiary PSP.|• Originator PSP to<br>suggest to the<br>Originator to re-<br>issue an SCT Inst<br>transaction at a<br>later stage or to<br>use another<br>instrument (e.g.,<br>SCT);<br>• Originator to<br>contact the<br>Beneficiary for<br>alternative solution<br>topay.|
|AB06|Timeout<br>Instructed<br>Agent|Transaction<br>stopped due to<br>timeout at the<br>Instructed Agent.|Reject.|• Any CSM between the<br>Originator PSP and the<br>Beneficiary PSP has not<br>received the initial SCT<br>Inst Transaction within<br>the time-out deadline<br>defined by the SCT Inst<br>rulebook, or within a<br>shorter timeline agreed<br>between SCT Inst<br>scheme participants on<br>a bi/multilateral basis;|Connection, processing or<br>validation issue at any step<br>starting from the Originator<br>PSP, across the CSMs up to<br>the Beneficiary PSP and back<br>to the CSM of the Beneficiary<br>PSP.|• Originator PSP to<br>suggest to the<br>Originator to re-<br>issue an SCT Inst<br>transaction at a<br>later stage or to<br>use another<br>instrument (e.g.,<br>SCT);<br>• Originator to<br>contact the<br>Beneficiaryfor|

<!-- page 5 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||• The CSM of the<br>Beneficiary PSP has not<br>received any<br>confirmation message<br>at all about the SCT<br>Inst Transaction from<br>the Beneficiary PSP<br>within the time-out<br>deadline defined by<br>the SCT Inst rulebook,<br>or within a shorter<br>timeline agreed<br>between SCT Inst<br>scheme participants on<br>a bi/multilateral basis.||alternative solution<br>to pay.|
|AB07|Offline Agent|Agent of message<br>is not online.<br>Generic usage if it<br>cannot be<br>determined who<br>exactly is not<br>online.|Reject.|The connection<br>infrastructure of a CSM<br>between the Originator<br>PSP and the Beneficiary<br>PSP is unavailable to<br>transmit and/or to process<br>any type of SCT Inst<br>scheme-related message.|The connection to and from<br>the CSM is not available.|• Originator PSP to<br>suggest to the<br>Originator to re-<br>issue an SCT Inst<br>transaction at a<br>later stage or to<br>use another<br>instrument (e.g.,<br>SCT);<br>• Originator to<br>contact the<br>Beneficiaryfor|

<!-- page 6 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||||alternative solution<br>topay.|
|AB08|Offline<br>Creditor<br>Agent|Creditor Agent is<br>not online.|Reject.|The connection to and<br>from the Beneficiary PSP is<br>unavailable to transmit<br>and/or to process any type<br>of SCT Inst scheme-related<br>message.|The connection to and from<br>the Beneficiary PSP is not<br>available.|• Originator PSP to<br>suggest to the<br>Originator to re-<br>issue an SCT Inst<br>transaction at a<br>later stage or to<br>use another<br>instrument (e.g.,<br>SCT);<br>• Originator to<br>contact the<br>Beneficiary for<br>alternative solution<br>topay.|
|AB09|Error<br>Creditor<br>Agent|Transaction<br>stopped due to<br>error at the<br>Creditor Agent.|Reject.|Transaction process<br>aborted due to an error at<br>the Beneficiary PSP.|(A part of) the SCT Inst<br>service at the Beneficiary PSP<br>is not available.|• Originator to<br>contact the<br>Beneficiary for<br>alternative solution<br>to pay; or<br>• Originator PSP to<br>suggest to the<br>Originator to<br>resubmit the SCT<br>Inst transaction or<br>to use an<br>alternative|

<!-- page 7 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||||payment<br>instrument.|
|AB10|Error<br>Instructed<br>Agent|Transaction<br>stopped due to<br>error at the<br>Instructed Agent.|Reject.|Transaction process<br>aborted due to an error at<br>the CSM.|(A part of) the SCT Inst<br>service at the CSM is not<br>available.|• Originator to<br>contact the<br>Beneficiary for<br>alternative solution<br>to pay; or<br>• Originator PSP to<br>suggest to the<br>Originator to<br>resubmit the SCT<br>Inst transaction or<br>to use an<br>alternative<br>payment<br>instrument.|
|AC01|Incorrect<br>Account<br>Number|Account identifier<br>invalid or incorrect<br>(i.e. invalid IBAN or<br>account number<br>does not exist).|Reject.|Reject:<br>Invalid format of the IBAN;<br>IBAN not existing at the<br>Beneficiary PSP.|Beneficiary gave invalid IBAN;<br>Originator used wrong IBAN<br>data from its customers’<br>database;<br>Originator had technical<br>problem during the<br>processing of the SCT Inst<br>instruction issuance.|Originator to contact<br>the Beneficiary to get<br>the correct IBAN of the<br>Beneficiary.|
|AC03|Invalid<br>Creditor<br>Account<br>Number|Wrong unique<br>identifier of the<br>Beneficiary<br>account.|RFRO.|Originator has made an<br>SCT Inst transaction which<br>was addressed to a wrong<br>IBAN.|Originator itself selected or<br>entered a wrong IBAN of the<br>Beneficiary when issuing the<br>SCT Inst instruction.|Originator:<br>• adapt this internal<br>SCT Inst instruction<br>issuanceprocesses|

<!-- page 8 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||||to avoid the<br>selection of a<br>wrong IBAN in the<br>future;<br>• Pay more attention<br>in selecting/<br>entering the IBAN<br>when issuing a SCT<br>Inst instruction.|
|AC04|Closed<br>Account<br>Number|Account closed.|Reject,<br>Negative<br>answer to a<br>Recall or to a<br>RFRO.|The account of the<br>Beneficiary is closed at the<br>Beneficiary PSP.<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. MS03**<br>**could be used as an**<br>**alternative.**|Beneficiary closed his account<br>since the last time the<br>Originator made a SCT Inst<br>instruction to this Beneficiary.|Originator to contact<br>the Beneficiary for the<br>new account.|
|AC06|Blocked<br>account|Account blocked.|Reject.|Account blocked for any<br>financial transaction.|• Beneficiary PSP has<br>blocked the account due<br>to a Court Order;<br>• Beneficiary PSP has<br>blocked the account (e.g.,<br>suspicion of misuse,<br>request from the<br>Beneficiary).|Originator to contact<br>the Beneficiary for<br>alternative account/<br>solution to pay.|

<!-- page 9 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|AG01|Transaction<br>Forbidden|Credit transfer<br>forbidden on this<br>account.|Reject.|A SCT Inst transaction<br>cannot be booked on this<br>type of account.|Beneficiary gave information<br>of an account on which SCT<br>Inst transactions cannot be<br>booked.|• Originator to<br>contact the<br>Beneficiary to<br>agree on another<br>payment<br>instrument;<br>• Subject to<br>applicable law<sup>2</sup>,<br>Originator PSP to<br>re-initiate the<br>credit transfer as a<br>SCT transaction if<br>agreed earlier<br>between the<br>Originator and the<br>Originator PSP.|
|AG02|Invalid Bank<br>Operation<br>Code|Operation code/<br>transaction code<br>incorrect, invalid<br>format.|Reject.|The identification code of<br>the scheme (i.e. service<br>level or local instrument)<br>specified in the message is<br>incorrect.|Originator: technical error or<br>error due to the processing of<br>the SCT Inst transaction or<br>the file containing SCT Inst<br>instructions.|Originator to correct<br>the wrong information.|

> 2 The Article 5a (1) of Regulation (EU) 2024/886 of the European Parliament and of the Council amending Regulations (EU) No 260/2012 and (EU) 2021/1230 and Directives 98/26/EC and (EU) 2015/2366 as regards instant credit transfers in euro, also known as the Instant Payments Regulation (IPR), specifies that PSPs based in the EEA offering their customers a payment service of sending and receiving euro credit transfers shall offer to all of their customers a payment service of sending and receiving instant euro credit transfers.

The PSPs concerned must ensure that all payment accounts that are reachable for euro credit transfers are also reachable for instant euro credit transfers 24 hours a day and on any calendar day. These PSPs must comply with this Article as of a certain date. This date depends on the type of PSP and on the Member State in which this PSP is located.

<!-- page 10 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|AG09|Payment Not<br>Received|Original payment<br>never received|Reject.|The Beneficiary PSP or the<br>CSM has never received<br>the SCT Inst transaction<br>which the SCT Inst<br>transaction status<br>investigation message<br>refers to.|a) The SCT Inst transaction<br>status investigation<br>message is addressed to<br>the wrong Beneficiary<br>PSP. The cause may be<br>the Originator PSP itself<br>or a CSM.<br>b) The Beneficiary PSP is the<br>intended Beneficiary PSP<br>in the SCT Inst<br>transaction. The cause<br>may be a connection or a<br>processing issue.|a) Originator PSP or<br>the CSM to address<br>the SCT Inst<br>transaction status<br>investigation<br>message to the<br>correct Beneficiary<br>PSP.<br>b) Originator PSP to<br>investigate the<br>concrete issue and<br>inform the<br>Originator about<br>the failed<br>transaction.|
|AG10|Agent<br>Suspended|Agent of message<br>is suspended from<br>the Real Time<br>Payment system|Reject.|Any agent in the chain<br>following the Originator<br>PSP up to the Beneficiary<br>PSP is (temporarily)<br>suspended.<br>**This code must be used**<br>**when it cannot be**<br>**determined whether it is**<br>**the Beneficiary PSP itself**<br>**or another agent in the**<br>**chain which is**<br>**(temporarily) suspended**.|The overseer of the<br>concerned agent has<br>(temporarily) suspended this<br>agent.|• Originator PSP to<br>determine an<br>alternative route<br>through which its<br>SCT Inst transaction<br>can be sent to the<br>Beneficiary PSP;<br>• Originator PSP to<br>suggest to the<br>Originator to re-<br>issue an SCT Inst<br>transaction at a<br>later stage or to<br>use another|

<!-- page 11 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||||instrument (e.g.,<br>SCT).|
|AG11|Creditor<br>Agent<br>Suspended|Creditor Agent of<br>message is<br>suspended from<br>the Real Time<br>Payment system.|Reject.|The concernedBeneficiary<br>PSPto which the SCT Inst<br>transaction has been sent<br>to, is (temporarily)<br>suspended.|The overseer of the<br>Beneficiary PSP or the CSM of<br>the Beneficiary PSP has<br>(temporarily) suspended the<br>BeneficiaryPSP.|Originator to contact<br>the Beneficiary for<br>details of an<br>alternative Beneficiary<br>PSP.|
|AM04|Insufficient<br>Funds|Insufficient funds<br>on the account.|Negative<br>answer to a<br>Recall or to a<br>RFRO.|There are not enough<br>funds on the Beneficiary’s<br>account to debit the full<br>amount of the Recall or of<br>the RFRO.<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. CUST**<br>**should be used instead.**|Insufficient funds on the<br>Beneficiary’s account.|Originator (&<br>Originator PSP if it<br>concerns a Recall due<br>to an error made by<br>the Originator PSP<br>itself) to contact the<br>Beneficiary directly to<br>obtain back the funds<br>outside the Recall or<br>the RFRO procedures<br>of the SCT Inst scheme.|
|AM05|Duplication|Duplicate payment.|Reject.|CSM or Beneficiary PSP<br>considers that an identical<br>SCT Inst transaction had<br>been sent or processed<br>veryrecently.|Originator/ Originator PSP:<br>technical or human error.|Originator/ Originator<br>PSP to check if the<br>transaction is really<br>duplicated.|
|AM09|Wrong<br>Amount|Wrong amount.|RFRO.|Originator has made an<br>SCT Inst instruction for an<br>amount higher than<br>intended.|Originator: technical or<br>human error.|Originator to adapt this<br>internal SCT Inst<br>instruction issuance<br>processes to avoid|

<!-- page 12 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||||transferring wrong<br>amounts in the future.|
|AM23|Amount<br>Exceeds<br>Settlement<br>Limit|Transaction<br>amount exceeds<br>settlement limit.|Reject.|The Originator PSP has<br>insufficient (pre-funded)<br>inter-PSP SCT Inst<br>settlement guarantees<br>available to meet its<br>settlement obligation for<br>this specific SCT Inst<br>transaction.|• Sudden peak of SCT Inst<br>transactions for this SCT<br>Inst scheme participant in<br>its role of Originator PSP;<br>• Originator PSP is unable<br>to top up its inter-PSP SCT<br>Inst settlement<br>guarantee;<br>• The monitoring service on<br>the remaining SCT Inst<br>settlement guarantees of<br>the Originator PSP fails<br>and the Originator PSP<br>does not note this failure.|• Originator PSP to<br>replenish its inter-<br>PSP SCT Inst<br>settlement<br>guarantees as soon<br>as possible;<br>• Originator PSP to<br>suggest to the<br>Originator to re-<br>issue an SCT Inst<br>transaction at a<br>later stage or to<br>use another<br>instrument (e.g.,<br>SCT);<br>• Originator to<br>contact the<br>Beneficiary for an<br>alternative solution<br>topay.|
|ARDT|The<br>Transaction<br>Has Already<br>Been<br>Returned|Already returned<br>transaction.|Negative<br>answer to a<br>Recall or to a<br>RFRO.|The Beneficiary has<br>already transferred back<br>the funds to the Originator<br>(via SCT, SCT Inst or<br>anotherpayment means).|Not applicable.|No action.|

<!-- page 13 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|BE04|Missing<br>Creditor<br>Address|Account address<br>invalid.|Reject.|Address of the Beneficiary<br>is not provided in the SCT<br>Inst transaction.|Missing or invalid address in<br>case it is necessary for further<br>processing.|Originator PSP to ask<br>the Originator to<br>provide the address of<br>the Beneficiary.|
|CNOR|Creditor Bank<br>Is Not<br>Registered|Beneficiary PSP is<br>not registered<br>under this BIC in<br>the CSM.|Reject.|Beneficiary PSP is not/ no<br>longer registered as a SCT<br>Inst scheme participant<br>under this BIC at the CSM.|Beneficiary PSP is not/ no<br>longer declared as (indirect)<br>participant to this CSM.|Originator to ask the<br>Beneficiary how that<br>Beneficiary can receive<br>SCT Inst transactions<br>via another PSP.|
|CUST|Requested By<br>Customer|a. By request of<br>the Originator<br>without any<br>reason<br>specified.<br>b. Refusal by the<br>Beneficiary.|a. RFRO.<br>b. Negative<br>answer<br>to a<br>Recall or<br>to a<br>RFRO.|a. Originator wishes to<br>recover the funds of an<br>earlier settled SCT Inst<br>transaction.<br>b. Beneficiary does not<br>want to honour the<br>Recall or the RFRO.|a. RFRO: the Originator does<br>not give a specific reason<br>to recover the funds.<br>b. Beneficiary claims to be<br>entitled to the received<br>funds.|a. No action.<br>b. Originator (and<br>Originator PSP if it<br>concerns a Recall<br>due to an error<br>made by the<br>Originator PSP<br>itself) to contact<br>the Beneficiary<br>directly to obtain<br>back the funds<br>outside the Recall<br>or the RFRO<br>procedures of the<br>SCT Inst scheme.|
|DNOR|Debtor Bank<br>Is Not<br>Registered|Originator PSP is<br>not registered<br>under this BIC in<br>the CSM.|Reject.|Originator PSP is not/no<br>longer registered as a SCT<br>Inst scheme participant<br>under this BIC at the CSM.|The Originator PSP sends SCT<br>Inst transactions by mistake<br>to its former CSM.|• Originator PSP to<br>rout its SCT Inst<br>transaction to its<br>current CSM;|

<!-- page 14 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||||• Contact Originator<br>to agree on<br>another means of<br>payment with the<br>Beneficiary (e.g.,<br>SCT).|
|DUPL|Duplicate<br>Payment|Duplicate Sending|Recall.|Originator or Originator<br>PSP detects itself a<br>duplicate SCT Inst<br>transaction and tries to<br>recover the funds of this<br>duplication.|Originator/ Originator PSP:<br>technical or human error.|Originator and/or<br>Originator PSP: no<br>action apart of setting<br>up measures<br>preventing the<br>duplicate initiation<br>and/or exchange of<br>SCT Inst transactions<br>from happening in the<br>future.|
|FF01|Invalid File<br>Format|Operation/<br>transaction code<br>incorrect, invalid<br>file format.|Reject.|Issues with XML-file<br>specific settings:<br>• XML file was not duly<br>filled out or is not<br>correct;<br>• There is a syntax error<br>in the file;<br>• Originator PSP or its<br>CSM did not complete<br>a XSD check before<br>submittingthe file.|• Originator;<br>• Originator PSP;<br>• CSM.|Repair the XML file.|

<!-- page 15 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|FOCR|Following<br>Cancellation<br>Request|Positive answer to<br>the Recall.|Positive<br>answer to a<br>Recall or to a<br>RFRO.|Beneficiary PSP or the<br>Beneficiary accepts the<br>Recall request or the RFRO<br>to reimburse the funds to<br>the Originator or to the<br>Originator PSP.|Not applicable.|Not applicable.|
|FRAD|Fraudulent<br>Origin|Fraudulent<br>originated instant<br>credit transfer.|Recall.|Originator or Originator<br>PSP detects a fraudulent<br>SCT Inst transaction and<br>tries to recover the funds.|• Originator claims to be a<br>victim of a fraudulently<br>executed SCT Inst<br>transaction;<br>• Fraudsters manipulated<br>the SCT Inst applications<br>or systems of the<br>Originator PSP to execute<br>afterwards fraudulent<br>transactions.|Originator and/or<br>Originator PSP: no<br>action apart of setting<br>up measures<br>preventing such<br>fraudulent SCT Inst<br>transactions from<br>happening in the<br>future.|
|LEGL|Legal<br>Decision|Legal reasons.|Negative<br>answer to a<br>Recall or to a<br>RFRO.|Beneficiary PSP is not<br>allowed to reimburse the<br>funds following the Recall<br>or the RFRO from the<br>Originator PSP.|The funds cannot be<br>reimbursed for legal reasons.|Originator (and<br>Originator PSP if it<br>concerns a Recall due<br>to an error made by<br>the Originator PSP<br>itself) to contact the<br>Beneficiary directly to<br>obtain back the funds<br>outside the Recall or<br>the RFRO procedures<br>of the SCT Inst scheme.|

<!-- page 16 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|MD07|End<br>Customer<br>Deceased|Beneficiary<br>deceased.|Reject.|Beneficiary deceased<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. In this**<br>**case MS03 can be used as**<br>**alternative.**|Not applicable.|No action.|
|MS02|Not Specified<br>Reason<br>Customer<br>Generated|By order of the<br>Beneficiary.|Reject.|Refusal by Beneficiary at<br>presentation of the SCT<br>Inst transaction to the<br>Beneficiary PSP.|The Beneficiary PSP acts on<br>behalf of the Beneficiary<br>following an instruction from<br>the Beneficiary for not<br>accepting funds from a<br>specific account, Originator or<br>via a specific payment<br>scheme.|Originator to contact<br>the Beneficiary directly<br>how the Originator<br>should settle any<br>financial obligation<br>towards the<br>Beneficiary.|
|MS03|Not Specified<br>Reason<br>Agent<br>Generated|Reason not<br>specified.|Reject.|Only to be used in case<br>national legislation (e.g.,<br>data protection laws) does<br>not allow the use of AC04,<br>RR01, RR02, RR03 and<br>RR04.<br>**Note: limit the use of the**<br>**reason code MS03 and**<br>**select the appropriate**<br>**reason code in the list.**||Originator to contact<br>the Beneficiary directly<br>how the Originator<br>should settle any<br>financial obligation<br>towards the<br>Beneficiary.|
|NOAS|No Answer<br>From<br>Customer|No response from<br>Beneficiary.|Negative<br>answer to a<br>Recall or to a<br>RFRO.|Originator or Originator<br>PSP tries to recover funds<br>from a previously executed<br>SCT Inst transaction.|• Beneficiary PSP is not able<br>to reach the Beneficiary;|Originator (and<br>Originator PSP if it<br>concerns a Recall due<br>to an error made by|

<!-- page 17 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
||||||• The Beneficiary does not<br>reply to the authorization<br>demands from the<br>Beneficiary PSP to<br>reimburse the funds to<br>the Originator or the<br>Originator PSP.|the Originator PSP<br>itself) to contact the<br>Beneficiary directly to<br>obtain back the funds<br>outside the Recall or<br>the RFRO procedures<br>of the SCT Inst scheme.|
|NOOR|No Original<br>Transaction<br>Received|Original SEPA<br>Instant Credit<br>Transfer never<br>received.|Negative<br>answer to a<br>Recall or to a<br>RFRO.|Beneficiary PSP or<br>Beneficiary denies having<br>received the initial SCT Inst<br>transaction.|Recall or RFRO has been<br>addressed to the wrong<br>Beneficiary PSP.|Originator PSP to<br>address the Recall or<br>the RFRO to the correct<br>Beneficiary PSP or<br>Beneficiary.|
|RC01|Bank<br>Identifier<br>Incorrect|PSP identifier<br>incorrect (i.e.<br>invalid BIC).|Reject.|BIC of the scheme<br>participant is not correct.|• Originator: the provided<br>BIC for a non-EEA SEPA<br>SCT Inst transaction is not<br>complete (BIC8 instead of<br>BIC11);<br>• CSM or Beneficiary PSP:<br>the provided BIC in the<br>inter-PSP message does<br>not exist in their BIC<br>database.|• Originator to<br>contact the<br>Beneficiary for the<br>correct BIC for a<br>non-EEA SEPA SCT<br>Inst transaction;<br>• Originator PSP to<br>allocate the correct<br>and complete BIC<br>of the Beneficiary<br>PSP in the inter-PSP<br>message.|
|RR01|Missing<br>Debtor<br>Account Or<br>Identification|Regulatory Reason.|Reject.|Missing Originator account<br>details.|Specification of the<br>Originator’s account or<br>unique identification needed<br>for reasons of regulatory|Originator PSP to check<br>the transaction and if<br>necessary repair the<br>transaction by|

<!-- page 18 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
||||||requirements is insufficient or<br>missing.|completing the<br>Originator account<br>details.|
|RR02|Missing<br>Debtor’s<br>Name Or<br>Address|Regulatory Reason.|Reject.|• Missing Originator<br>name (address is<br>optional field for EEA<br>SCT Inst transactions);<br>• Missing address of the<br>Originator for non-EEA<br>SCT Inst transactions;<br>• Provided address<br>format of the<br>Originator is invalid or<br>no longer allowed.<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. MS03**<br>**could be used as an**<br>**alternative.**|Specification of the<br>Originator’s name and/or<br>address needed for<br>regulatory requirements is<br>insufficient or missing.|Originator PSP to<br>repair the transaction<br>by completing the<br>Originator’s name<br>and/or address<br>information.|
|RR03|Missing<br>Creditor’s<br>Name Or<br>Address|Regulatory Reason.|<br>Reject.|• Missing Beneficiary’s<br>name (address is<br>optional field);<br>• Provided address<br>format of the<br>Beneficiary is invalid or<br>no longer allowed.|Specification of the<br>Beneficiary’s name needed<br>for regulatory requirements is<br>insufficient or missing.|Originator PSP to<br>repair the transaction<br>by completing the<br>Beneficiary’s name.|

<!-- page 19 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
|||||**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. MS03**<br>**could be used as an**<br>**alternative.**|||
|RR04|Regulatory<br>Reason|Regulatory Reason.|Reject.|Only to be used for<br>Regulatory Reasons other<br>than RR01, RR02 or RR03.<br>**Note: This code cannot be**<br>**used in certain SEPA**<br>**countries for reasons of**<br>**data protection. MS03**<br>**could be used as an**<br>**alternative.**|Potential hit due to AML,<br>Embargo or Counter-<br>Terrorist-Financing reasons.|Originator to contact<br>the Originator PSP.|
|TECH|Technical<br>Problem|Technical problems<br>resulting in<br>erroneous SCT Inst<br>transactions.|Recall.|Originator or Originator<br>PSP detects a technical<br>problem with the result of<br>incorrect SCT Inst<br>transactions sent out.<br>Originator or Originator<br>PSP tries to recover the<br>funds.|• Technical issue at the<br>applications or systems of<br>the Originator itself when<br>creating the SCT Inst<br>instruction(s) or files;<br>• Technical issue at the SCT<br>Inst applications or<br>systems of the Originator<br>PSP when handling the<br>SCT Inst<br>instruction(s)/files or in<br>their conversion into SCT<br>Inst transactions for|Originator and/or<br>Originator PSP: no<br>action apart of setting<br>up measures<br>preventing such<br>technical problems<br>from happening in the<br>future.|

<!-- page 20 -->

|**Code**|**ISO**<br>**definition**|**Reason in the**<br>**Rulebook or IGs**|**Type of**<br>**R-trans.**|**Exhaustive list of use-**<br>**cases**|**Possible root cause**|**Suggested action**|
|---|---|---|---|---|---|---|
||||||further inter-PSP<br>processing.||
|TM01|Invalid Cut<br>Off Time|Time-out –<br>maximum<br>execution time has<br>been exceeded|Reject.|The SCT Inst (positive)<br>confirmation message<br>from the Beneficiary PSP<br>back to the CSM of the<br>Beneficiary PSP did not<br>reach that CSM within the<br>maximum execution time<br>defined by the SCT Inst<br>rulebook.<br>**This reason code can only**<br>**be used between the**<br>**Beneficiary PSP and its**<br>**CSM.**<br>**Reason code TM01 is not**<br>**allowed in a negative**<br>**confirmation message to**<br>**the Originator PSP.**<br>**Instead the code AB05 or**<br>**AB06 can be used.**|Connection, processing or<br>validation issue at any step<br>between the Beneficiary PSP<br>and its CSM.||
