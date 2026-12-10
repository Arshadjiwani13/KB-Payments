---
document_id: g01-014
title: 'Payments Canada — Rule F1: Rules Applicable to AFT Transactions (2026)'
group: G01
group_title: Retail Low-Value Payments
source: Payments Canada (Canadian Payments Association)
regulator: PAYCA
jurisdiction: CA
doc_type: rulebook
tier: 1A
status: in-force
effective_date: '2026'
licence: public
source_url: https://www.payments.ca/sites/default/files/f1eng.pdf
format: pdf
page_count: 29
retrieved: '2026-12-10'
retrieval_status: OK
sha256: b1e48f586d2064546de8788c445639e5b56fe063a53b2a9d8fdbe063afbca727
converter: pymupdf4llm/2.0
tags:
- ca
- g01
- payca
- rulebook
- settlement
---

# Payments Canada — Rule F1: Rules Applicable to AFT Transactions (2026)

> **Publisher:** Payments Canada (Canadian Payments Association) · **Jurisdiction:** CA · **Type:** rulebook · **Tier:** 1A · **Status:** in-force · **Date:** 2026  
> **Source:** <https://www.payments.ca/sites/default/files/f1eng.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 29 · **Original:** [g01-014-payments-canada-rule-f1-rules-applicable-to-aft-transactions.pdf](../originals/g01-014-payments-canada-rule-f1-rules-applicable-to-aft-transactions.pdf)  
> ACSS rule for AFT (CPA-005) credits and debits: exchange, returns, tracing and settlement

---

<!-- page 1 -->

# RULE F1

RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

2026 CANADIAN PAYMENTS ASSOCIATION

This Rule is copyrighted by the Canadian Payments Association. All rights reserved, including the right of reproduction in whole or in part, without express written permission by the Canadian Payments Association.

Payments Canada is the operating brand name of the Canadian Payments Association (CPA). For legal purposes we continue to use “Canadian Payments Association” (or the Association) in these rules and in information related to rules, by-laws, and standards.

<!-- page 2 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

## **TABLE OF CONTENTS**

|IMPLEMENTED  … 5|
|---|
|AMENDMENTS  … 5|
|INTRODUCTION  … 7|
|SCOPE  … 7|
|GENERAL - REFERENCE  … 7|
|DEFINITIONS  … 8|
|PART I – GENERAL REQUIREMENTS  … 10|
|PARTICIPATION  … 10|
|REGISTRATION  … 11|
|CHANGES TO AN AFT EXCHANGE POINT … 11|
|PART II – EXCHANGE & PROCESSING PROCEDURES  … 12|
|AFT FILE LAYOUT  … 12|
|EXCHANGE DEADLINES AND PERIODS  … 12|
|SERVICEABILITY CODE ASSIGNMENT  … 12|
|CREDIT TRANSACTION LEAD TIMES AND EXCHANGE  … 12|
|CREDIT TRANSACTION FUNDS AVAILABILITY  … 12|
|DEBIT TRANSACTION EXCHANGE DATES  … 13|
|TRANSMISSION REQUIREMENTS  … 13|
|AFT FILE RECEIPT  … 13|
|AFT INITIAL FILE EDIT AND REJECTED FILES  … 14|
|DELIVERY OF AFT FILES TO INDIRECT CLEARERS  … 14|
|TRANSACTION EDIT, ACCOUNT VALIDATION AND REJECTED TRANSACTIONS .... 14|
|RESUBMISSION OF REJECTED TRANSACTIONS  … 15|
|PROHIBITION AGAINST AMALGAMATION  … 15|
|PART III – RETURNS & EXCEPTION PROCESSING  … 15|
|TIME LIMITATION FOR RETURN  … 15|
|EXCEPTIONS TO TIME LIMITATION: PAYOR/PAYEE INITIATED RETURNS  … 15|
|UNPOSTED/DISHONOURED TRANSACTIONS/TRANSACTIONS REFUSED BY<br>PAYOR/PAYEE  … 16|
|RE-PRESENTMENT AND REJECTED RETURNED TRANSACTIONS  … 16|
|RE-ROUTING OF TRANSACTIONS  … 16|
|REIMBURSEMENT CLAIM  … 16|
|ACCURACY AND DELIVERY OF RETURNED TRANSACTIONS  … 17|

<!-- page 3 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

|ERROR CORRECTION TRANSACTIONS  … 17<br>|
|---|
|TIME FRAMES FOR ERROR CORRECTION  … 17|
|ACCURACY OF ERROR CORRECTION TRANSACTIONS  … 17|
|TIME LIMIT FOR ERROR CORRECTION REFUSAL  … 18|
|REJECTED ERROR CORRECTION TRANSACTIONS  … 18|
|PART IV – CONTROLS & TRACING  … 18|
|RETENTION OF FILE CREATION NUMBERS  … 18|
|TRACING FACILITIES  … 18|
|TRACE REQUESTS, TRACING LIMITS AND TRACING PROCEDURES  … 18|
|PART V – SETTLEMENT PROCEDURES  … 19|
|SETTLEMENT  … 19|
|ACSS ENTRIES  … 19<br>|
|DEFAULT  … 20|
|PART VI – DIRECT CLEARER AND CSN INCIDENTS  … 20|
|DIRECT CLEARER INCIDENTS AND NOTIFICATION TO THE ASSOCIATION  … 20|
|DIRECT CLEARER INCIDENT EMERGENCY CONFERENCE CALL MEETING(S)  … 20|
|CSN INCIDENT  … 21|
|CSN INCIDENT EMERGENCY CONFERENCE CALL MEETING(S)  … 21|
|RESPONSIBILITIES OF DIRECT CLEARERS DURING A CSN INCIDENT  … 21|
|RESPONSIBILITIES OF THE ASSOCIATION DURING A CSN INCIDENT  … 21|
|RESPONSIBILITIES OF DIRECT CLEARERS RELATING TO EXCHANGE OF AFT FILES<br> … 21|
|RESPONSIBILITIES OF INDIRECT CLEARERS RELATING TO EXCHANGE OF AFT|
|FILES  … 21|
|DISASTER RECOVERY SITE  … 22|
|INCIDENT REPORTS  … 22|
|PART VII – NOTICE OF CHANGE PROCEDURES  … 22|
|NOTICE OF CHANGE  … 22|
|PARTICIPANTS  … 22|
|NOTIFICATION OF NOC PARTICIPATION  … 23|
|NOC CESSATION AND REISSUANCE  … 23|
|OBLIGATION OF THE NOC ORIGINATING DIRECT CLEARER AND INACCURATE<br>NOCS  … 23|
|OBLIGATION OF NOC PROCESSING DIRECT CLEARER AND REJECTED FILES AND<br>TRANSACTIONS  … 24|

<!-- page 4 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

|FILE CREATION NUMBERS  … 24|
|---|
|FORWARDING OF NOCS  … 24|
|RECORD RETENTION  … 24|
|TRACING FACILITIES  … 24|
|APPENDIX I: AFT SAMPLE TRACE REQUEST FORM  … 25|
|APPENDIX II: AFT SAMPLE REIMBURSEMENT CLAIM REQUEST FORM<br>26|
|APPENDIX III: PAYMENT OPERATIONS CENTRE CONTACT<br>INFORMATION  … 27|
|APPENDIX IV: PROCEDURES FOR THE MAINTENANCE OF AFT<br>TRANSACTION CODES  … 28|
|APPENDIX V: PROCEDURES FOR THE MAINTENANCE OF AFT<br>TRANSACTION CODES  … 29|

<!-- page 5 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

### IMPLEMENTED

August 17, 2015

### AMENDMENTS

- Amendments to consolidate Rules F1, F2, F3, F4, F5, F6, F11, & F12 and changes to reflect current business practices.

- Amendments to accommodate the ISO 20022 AFT Message Formats, approved by the Board February 18, 2016, effective April 18, 2016.

- Amendments to appendix IV, section 3 to replace operational committee names (‘AFT Sub Committee’ to ‘E-Payments Working Group’) to reflect the restructuring of operational committees.  Approved by the Board December 1, 2016, effective January 3, 2017.

- Amendments to replace references to Standard 017 with the Canadian ISO 20022 Usage Guidelines, approved by the Board December 1, 2016, effective January 30, 2017.

- Amendments to add reasons for error corrections and to reference Standard 018, approved by the Board February 23, 2017, effective April 24, 2017.

- Administrative revisions made under the authority of the CPA President, effective August 21, 2017.

- Amendments to remove the note from section 6b) that permits delivery of some Debit Transactions to a Processing Direct Clearer prior to the due date, approved by the Board February 22, 2018, effective April 23, 2018.

- Amendments to accommodate Phase 1 of the AFT Enhancements including an additional daily exchange and changes to the funds availability requirements; approved by the Board June 22, 2017, section 13 effective October 15, 2018, and all other sections effective September 17, 2018.

- Amendments to section 11(b) and 12(a) to clarify the requirements of notification of a missing or rejected AFT file. Approved by the Board February 27, 2020 effective April 27, 2020.

- Amendments to update the definitions of “Severity 1 Contingency Situations” (now “Direct Clearer Incidents”), “Severity 2 Contingency Situations” (now “CSN Incident”) and notification requirements for those incidents to reflect operational practices. Approved by the Board September 21, 2020, effective November 23, 2020.

- Amendments to add clarity regarding time frames for Error Corrections. Approved by the Board September 21, effective November 23, 2020.

- Consequential amendments to reflect changes to Rules G2 and G3. Approved by the Board December 3, 2020, effective January 2, 2021.

<!-- page 6 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

- Amendments to provide a notification period where Direct Clearers will receive requests made for changes to the List of Account Formats and Validation Criteria document. Approved by the Board December 2, 2021, effective January 31, 2022.

- Amendments to update the Part IV heading to reflect the accurate order of procedures. Approved by the Board March 2, 2023, effective May 3, 2023.

- Amendments to section 37 to require the retention of File Creation Numbers for Canadian dollar AFT Files. Approved by the Board March 2, 2023, effective May 3, 2023.

- Amendments to Appendix IV to introduce new lead time requirements for new AFT Transaction Codes or Return Reason Codes. Approved by the Board, March 2, 2023, effective May 3, 2023.

- Administrative amendment to remove an outdated section reference, approved by President, effective June 23, 2023.

- Amendments to update information on the access of digitized forms for Incident Reports. Approved by Board March 7, 2024, effective June 17, 2024.

- Amendments to clarify the tracing requirements and to accommodate the ACSS clean-up exercise, approved by the Board February 27, 2025, effective April 28, 2025.

- Amendments to accommodate the Bill Payment Framework Review initiative. Approved by the Board February 27, 2025, effective April 28, 2025.

- Amendments to clarify requirements related to the amalgamation of a Direct Clearer or Group Clearer with an Indirect Clearer. Approved by the Board December 9, 2025, effective February 9, 2026.

- Amendments to clarify the notification requirements for Notice of Change requests. Approved by the Board May 28, 2026, effective July 27, 2026.

<!-- page 7 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

#### Introduction

This Rule governs the Exchange of Automated Funds Transfer (AFT) Transactions through the use of Standard 005 between Canadian Financial Institutions (FIs), for the purposes of Clearing and Settlement pursuant to the Canadian Payments Act and the _By-law No.3 - Payment Items and ACSS_ . It includes general rules relating to the Exchange of AFT Files, procedures applicable to the processing of AFT transactions, as well as the Settlement of obligations arising from the Exchange and Clearing of AFT debits and credits between Direct Clearers. It also contains procedures applicable to exception processing, problem resolution, incidents, and escalation procedures in the AFT environment.

References to Eastern Time (ET) in this Rule are to be understood as either Eastern Standard Time or Eastern Daylight Time, depending on the time in Ottawa.

#### Scope

This Rule applies to all Canadian dollar and US dollar AFT Transactions, subject to the exceptions   outlined in Rule K8.

For rules and procedures applicable to ISO AFT Transactions created in accordance with the ISO AFT Usage Guidelines, refer to Rule F4.

#### General - Reference

This Rule must be read in conjunction with the following rules, standards and guidelines:

- a. Introduction to the ACSS Rules;

- b. Rule A4;

- c. Rule F7;

- d. Rule F8;

- e. Rule H1;

- f. Rule H3;

- g. Rule G12;

- h. Rule K5;

- i. Rule K8;

- j. Standard 005;

- k. Standard 007;

- l. Standard 018; and

<!-- page 8 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

m. The ISO AFT Usage Guidelines.

#### Definitions

In this Rule,

“Adjustment” means a credit or debit required to rectify or reconcile a clearing error. Examples of such errors include, but are not limited to, the receipt of Free Items, capture or balancing errors, or missing items;

“AFT” means Automated Funds Transfer by electronic media and in accordance with Standard 005 and the ISO AFT Usage Guidelines;

“AFT Exchange Point” means the electronic site from which a Direct Clearer delivers and receives AFT Files;

“AFT File” means a file containing one or more AFT Transactions as outlined in Association standards;

“AFT Initial File Edit” means the process of validating an Exchanged AFT File;

“AFT Logical Record Type” means a logical record type as defined in Standard 005;

“AFT Transaction” means a Payment Item Exchanged in an AFT File as defined in Standard 005 or the ISO AFT Usage Guidelines;

“CPA Services Network (CSN)” means the Association managed network that is used by CSN participants to transmit certain electronic Payment Items, and which may be used to transmit proprietary files on a bilateral basis, as agreed to by the parties and with the consent of the Association;

“Credit Transaction” means a credit Payment Item Exchanged in an AFT File as defined in Standard 005;

“Debit Transaction” means a Pre-authorized Debit Payment Item within the meaning of Rule H1 Exchanged in an AFT File as defined in Standard 005.

“Due Date” means the date indicated by the Payment Originator of the transaction on which AFT Transaction funds are to be credited to a Payee’s account, in the case of a Credit Transaction, or debited from a Payor’s account, in the case of a Debit Transaction. Note: “Due Date” is also referred to as “Date Funds To Be Available” for Logical Record Types “C”, “E”, and “I” in Standard 005;

<!-- page 9 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

“Error Correction Transaction” means an AFT Transaction used to correct an error made by the Payment Originator or the Originating Direct Clearer;

Note: This is equivalent to a Payment Reversal Transaction as defined in Rule F4 and the ISO AFT Usage Guidelines;

“Exchange Deadline” means the point in time at the end of an Exchange Period. For example, where the Exchange Period is between 09:30:01 hours ET and 16:30:00 hours ET, the Exchange Deadline is 16:30:00 hours ET;

“Exchange Period” means a period of time defined in this Rule in which an AFT File may be Exchanged between an Originating and a Processing Direct Clearer.

“IC Cut-off” means, in relation to a Credit Transaction, the point in time 2 hours following the end of the Exchange Period in which the AFT File containing the transaction was Exchanged. For example, where the Exchange Period is between 09:30:01 hours ET and 16:30:00 hours ET, the IC Cut-off is 18:30:00 hours ET;

“Notice of Change (NOC)” means a non-financial transaction created by a Processing Direct Clearer which allows the Originating Direct Clearer to inform Payment Originators of changes to payment routing information;

Note: This is equivalent to an Identification Modification Advice (IMA) message as defined in Rule F4;

“NOC File” means a file containing one or more NOCs as outlined in Standard 005;

“NOC Originating Direct Clearer” means the issuer of an NOC;

- “NOC Processing Direct Clearer” means the recipient of an NOC;

“Originating Direct Clearer” means the Direct Clearer that delivers AFT Files to another Direct Clearer;

“Payment Originator” means a business, association, government or other entity which, upon authorization from its Payee or Payor, initiates an AFT Transaction;

“Processing Direct Clearer” means the Direct Clearer that receives AFT Transactions from an Originating Direct Clearer;

“Rejected Transaction” means an AFT Transaction which has not passed the Transaction Edit by the Processing Direct Clearer, and is delivered back to the Originating Direct Clearer in an AFT File;

<!-- page 10 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

"Return Reason Code” means a three digit code, as assigned by the Association and defined in Standard 007, which is used by the Processing Direct Clearer or Indirect Clearer to identify the reason for the return of the payment to the Payee/Payor;

“Returned Transaction” means an AFT Transaction which is unpostable, dishonoured, or refused by the Payor/Payee at the Branch of account, and is delivered back to the Originating Direct Clearer in an AFT File;

“Serviceability Code” means a code representing the number of Business Days required to credit a Payee’s account with an AFT Credit Transaction on the date those funds are to be made available;

“Summary of Data Delivered Report” means a report of the total number and dollar amount of the AFT Transactions contained on an AFT File;

“Trace Request” means a request by the Originating Direct Clearer for the trace of an AFT Transaction which has been delivered to a Processing Direct Clearer;

“Transaction Code” means a three digit code, as assigned by the Association and defined in Standard 007, which is used by the Payment Originator to identify the type of payment, and by the Processing Direct Clearer or Indirect Clearer to further identify the payment to the Payee/Payor;

“Transaction Edit” means the process of validating individual AFT Transactions contained on an Exchanged AFT File in accordance with Standard 005, the ISO AFT Usage Guidelines and the Financial Institution File (FIF);

“ Warehoused AFT Transactions” means those AFT Transactions held by a Direct Clearer for future processing.

### PART I – GENERAL REQUIREMENTS

#### Participation

- a. Subject to subsection (b), each Direct Clearer must participate in the Exchange of AFT Files via the CSN.

- b. Where a Direct Clearer amalgamates with an Indirect Clearer and that Indirect Clearer has Clearing arrangements in place with a different Direct Clearer that is not part of the amalgamation, the amalgamating Direct Clearer may allow the other Direct Clearer to continue to Exchange AFT Files using the Institution Number of the Indirect Clearer during the transition period set out in Rule D4.

<!-- page 11 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

#### Registration

- a. At least 90 calendar days prior to participating in AFT Exchange, each Direct Clearer must register with the Association and provide notification regarding which AFT Exchange Point(s) (i.e., 10 – Montreal, 20 – Toronto, 90 – Calgary and 00 – Vancouver) the Direct Clearer will use.

- c. Registration with the Association constitutes notice that the Direct Clearer is prepared to:

   - i. receive all AFT Logical Record Types at a minimum of one AFT Exchange Point;

   - ii. deliver, at a minimum, Rejected Transactions and AFT Logical Record Types “I” and “J”;

   - iii. provide the Association with its Account Number Formats and Validation Criteria (for all Canadian and U.S. dollar accounts domiciled in Canada) for reproduction in the Association’s “List of Account Number Formats and Validation Criteria”; and

   - iv. employ security controls to protect the integrity, privacy and confidentiality of AFT Transaction content, in accordance with Standard 018.

- c. Prior to the Exchange of AFT Files, the Direct Clearer must mutually Exchange test files with all other Direct Clearers and must provide confirmation of successful testing to the Association prior to the effective date.

- d. Each Processing Direct Clearer must receive all AFT Logical Record Types destined for an AFT Exchange Point for all its Branches and any FI for which it acts as a Clearing Agent.

- e. Despite anything else in this Rule, each Direct Clearer is responsible and liable for every Credit Transaction, and every Payment Item purporting to be a Credit Transaction, that it delivers for the purpose of Clearing and Settlement. Each Direct Clearer must indemnify the Association and its Members for any direct loss, costs or damages caused by the Direct Clearer’s failure to comply with Association rules.

#### Changes to an AFT Exchange Point.

- a.  A Direct Clearer may cease to accept AFT Files at any AFT Exchange Point by providing 180 calendar days’ written notice to the Association, provided it continues to Exchange through a minimum of one AFT Exchange Point.  The Association will give notice to all other Direct Clearers.  Withdrawal from an AFT Exchange Point with less than 180 calendar days’ notice requires the unanimous consent of all Direct Clearers.

- b. Where a Direct Clearer wishes to add an additional Exchange Point, it must provide the Association with at least 90 calendar days’ notice in advance of the effective date of the addition.

<!-- page 12 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

### PART II – EXCHANGE & PROCESSING PROCEDURES

AFT File Layout

The content and structure of an AFT File must be in accordance with Standard 005.

Exchange Deadlines and Periods

An AFT File may be Exchanged within the following Exchange Periods, as organized by the applicable Exchange Deadline (in ET):

||**Exchange Deadline**<br>**(for receipt of file)**<br>**(Business Days only)**|**Exchange Period**|
|---|---|---|
|1|09:30:00 hours|21:00:01 – 09:30:00 hours<br>(this period begins on one Business Day<br>and ends on the next Business Day)|
|2|16:30:00 hours|09:30:01–16:30:00 hours|
|3|21:00:00 hours|16:30:01–21:00:00 hours|

#### Serviceability Code Assignment

Each Direct Clearer must designate on the FIF a Serviceability Code of:

- a. “0” for each of its destination Branches; and

- b. Either “0”, “1”, or “2” for each destination Branch of an FI for which it acts as a Clearing Agent.

#### Credit Transaction Lead Times and Exchange

- Each Originating Direct Clearer must Exchange AFT Credit Transactions, where available, on or before the Due Date, in accordance with the lead time requirement and Serviceability Code of the destination Branch. Serviceability Codes and associated lead times are as follows:

- a. Serviceability Code “0” – Credit Transactions must be Exchanged on the earlier of (i) the Business Day prior to the Due Date, where the Credit Transactions are available for Exchange; or (ii) the Due Date;

- b. Serviceability Code “1” – Credit Transactions must be Exchanged 1 Business Day before the Due Date; and

- c. Serviceability Code “2” – Credit Transactions must be Exchanged 2 Business Days before the Due Date.

#### Credit Transaction Funds Availability

- Where a Credit Transaction Logical Record Type “C” is received by a Payee’s FI in accordance with section 7 and 13, that Processing Direct Clearer or Indirect Clearer , unless

<!-- page 13 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

precluded by a prior restriction placed on the Payee’s account, is responsible for ensuring the funds are available for withdrawal or other use in accordance with the terms of agreement (for example, an account agreement) between the Payee’s FI and the Payee within the following timeframes:

- a. Subject to subsections (c) and (d), where the destination Branch is a Serviceability Code “0”, funds must be made available within 2 hours of the Exchange Deadline by which the transaction was received;

- b. Where the destination Branch is a Serviceability Code “1” or “2”, funds must be made available by the opening of business on the Due Date of the transaction;

- c. Subject to subsection (d), where the destination Branch is an Indirect Clearer with a Serviceability Code “0”, funds must be made available within 2 hours of the IC Cutoff by which the transaction was received by the Indirect Clearer.

- d. i. Where a Credit Transaction is received the Business Day prior to the Due Date, funds must be made available by the opening of business on the Due Date.

   - ii. Where a Credit Transaction is destined to an account other than a demand deposit account, the transaction may be treated as though destined to a Serviceability Code “1” Branch.

#### Debit Transaction Exchange Dates

- An Originating Direct Clearer may not deliver a Debit Transaction to a Processing Direct Clearer prior to the Due Date.

#### Transmission Requirements

- a. An Originating Direct Clearer must make reasonable efforts to transmit AFT Files with sufficient time to allow the Processing Direct Clearer to receive the file prior to the applicable Exchange Deadline.

- b. A Summary of Data Delivered Form must be sent to the Processing Direct Clearer concurrent with the Exchange of the associated AFT File.

#### AFT File Receipt

- a. An AFT File is considered delivered in the Exchange Period in which the Processing Direct Clearer received the file, regardless of whether the transmission was initiated in a previous Exchange Period.

- b. With respect to the first and second Exchange Period, where a Processing Direct Clearer does not receive an AFT File from an Originating Direct Clearer within the applicable Exchange Period, the Processing Direct Clearer must, give notice to the Originating Direct Clearer of non-receipt or late receipt as soon as possible and no later than 1 hour after the applicable Exchange Deadline.

<!-- page 14 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

- c. With respect to the third Exchange Period, where a Processing Direct Clearer does not receive an AFT File from an Originating Direct Clearer, the processing Direct Clearer must give notice to the Originating Direct Clearer of non-receipt or late receipt as soon as possible and prior to the first Exchange Deadline.

#### AFT Initial File Edit and Rejected Files

- a.   With respect to the first and second Exchange Period, the Processing Direct Clearer must perform an initial edit check in accordance with Standard 005 on each AFT File received and if unable to process the AFT File, must give notice to the Originating Direct Clearer as soon as possible and no later than 1 hour after the applicable Exchange Deadline, and indicate the File Creation Number, File Creation Date, and a reason for rejecting the AFT File.

- b. With respect to the third Exchange Period, a Processing Direct Clearer must perform an initial edit check in accordance with Standard 005 and Standard 007 as necessary on each AFT File received and if unable to process the AFT File, must give notice to the Originating Direct Clearer as soon as possible and prior to the first Exchange Deadline, and indicate the File Creation Number, File Creation Date and a reason for rejecting the AFT File.

- c. If the Originating Direct Clearer is unable to resend an AFT File rejected under subsection (a) in the same Exchange Period, the Originating Direct Clearer may resend the file in a subsequent Exchange Period.

#### Delivery of AFT Files to Indirect Clearers

- A Processing Direct Clearer acting for an Indirect Clearer with Branch(es) bearing Serviceability Code “0” must deliver, at a minimum, all Logical Record Type “C” Credit Transactions destined for that Indirect Clearer‘s Serviceability Code “0” Branch(es) no later than the IC Cut-off applicable to the Credit Transactions.

- Note: For greater clarity, nothing in this Rule prevents a Processing Direct Clearer and an Indirect Clearer from establishing a mutually agreed upon time for the delivery of transactions that is earlier than the IC Cut-off.

#### Transaction Edit, Account Validation and Rejected Transactions

- a. AFT Transactions failing to pass the Transaction Edit must be rejected and delivered back to the Originating Direct Clearer in an AFT File no later than the Business Day following editing of the original AFT File.  The total number of Rejected Transactions due on each Settlement date must be included with the appropriate totals in the Summary of Data Delivered Report (refer to Standard 005, Section C, Appendix 1).

- b. i. Each Direct Clearer must notify the Association of additions or revisions to validation routines and account number formats by submitting an Account Validation Input Sheet.  Direct Clearers will have the greater of 180 calendar

<!-- page 15 -->

- RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

days or the stated effectiveness date to implement the change upon circulation of the Account Validation Input Sheet by the Association.

   - ii. A Processing Direct Clearer may not reject AFT Transactions destined to an Indirect Clearer for which it acts as Clearing Agent for reason of invalid account number, where the Clearing Agent has not made available the Indirect Clearer’s account number formats and validation routines for publication in the Association’s “List of Account Number Formats and Validation Criteria” in accordance with paragraph b.(i).

- c. i. Rejected Transactions must bear a 900 transaction type and the appropriate invalid data element as specified in Section D, of Standard 005.

   - ii. Where an AFT File contains 50 or more Rejected Transactions, the Processing Direct Clearer must immediately notify the Originating Direct Clearer.

- d. i. Credit Transactions with a Due Date more than 30 calendar days prior to the File Creation Date must be rejected.

   - ii. Debit Transactions with a Due Date more than 173 calendar days prior to the File Creation Date may be rejected.

#### Resubmission of Rejected Transactions

- If an AFT Transaction has been rejected by a Processing Direct Clearer, it may only be resubmitted by the Originating Direct Clearer as a new transaction.

#### Prohibition against Amalgamation

- Each AFT Transaction received by a Processing Direct Clearer must be handled individually and may not be amalgamated with any other AFT Transaction.

### PART III – RETURNS & EXCEPTION PROCESSING

#### Time Limitation for Return

- Subject to sections 18 and 19, where an FI is returning a Debit or Credit Transaction, it must return the transaction no later than the Business Day following receipt by the first organizational unit that is able to make or act upon a decision to dishonor or refuse an Item.

#### Exceptions to Time Limitation: Payor/Payee Initiated Returns

- Each Debit Transaction being returned due to a Payor’s claim for reimbursement must be returned in accordance with the time limitation set out in Rule H1.

- A Credit Transaction may be refused by a Payee up to and including 90 calendar days after the date on which the transaction was processed to the Payee’s account. Credit Transactions being refused after this time must be addressed outside of the Clearing.

<!-- page 16 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

#### Unposted/Dishonoured Transactions/Transactions Refused by Payor/Payee

- AFT Transactions (Logical Record Types “C”, “D”, “E” and “F”) that are accepted in the AFT Initial File Edit by the Processing Direct Clearer and subsequently unposted, dishonoured or refused by a Payor/Payee must be returned using the applicable Return Reason Code indicated in Standard 007.

- A Returned Transaction (Logical Record Type "I" and “J”) accepted in the AFT Initial File Edit may not be returned for the purpose of Clearing and Settlement.  It must be treated as an Item in Dispute (refer to Rule A6).

#### Re-presentment and Rejected Returned Transactions

- A Debit Transaction which has been returned for the reason “Non-Sufficient Funds” (Return Reason Code 901), or “Funds Not Cleared” (Return Reason Code 908), may be re-presented on a one-time only basis provided that re-presentment occurs within 30 calendar days following the return of the original Debit Transaction.  In addition, a Pre-Authorized Debit may only be re-presented for the same amount as the original Pre-Authorized Debit (i.e. may not include additional charges).  If the Debit Transaction is dishonoured a second time, it may not be re-presented by the Originating Direct Clearer.

- Despite section 22, a Processing Direct Clearer may not resubmit a Returned Transaction (Logical Record Type “I” or “J”) that has been rejected by the Originating Direct Clearer.

#### Re-Routing of Transactions

- Where an FI undertakes the re-routing of a Debit or Credit Transaction, any liability resulting directly from the re-routing must be borne by that FI.

- Where an FI has elected to re-route a Debit or Credit Transaction and wishes to advise the Payment Originator of corrections to Branch account information, the re-routing FI must deliver a NOC.

#### Reimbursement Claim

- Where a Reimbursement Claim is required for the return of an AFT Debit Transaction (refer to Rule H1), the Payor’s FI must retain the Reimbursement Claim for a minimum period of 12 months from the date the Item was returned.

- In the event that a copy of the Reimbursement Claim is required, the following procedures must apply:

- a. The Originating Direct Clearer must submit a Reimbursement Claim Request Form (sample provided in Appendix II) to the Processing Direct Clearer (refer to the AFT Master Contact List) prior to the expiration of the 12 month retention timeframe.

- b. Where the Payor’s FI is an Indirect Clearer, the Processing Direct Clearer must forward the completed Reimbursement Claim Request Form to that Indirect Clearer as soon as possible but no later than the next Business Day.

- c. The Payor’s FI must fulfill the request within 30 calendar days of receipt by:

<!-- page 17 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

- i. providing a copy of the Reimbursement Claim to the requestor, or

- ii. if unable to do so, by reimbursing the amount of the claim, according to the instructions provided in the Reimbursement Claim Request Form.

#### Accuracy and Delivery of Returned Transactions

- A Direct Clearer initiating a Returned Transaction is responsible for ensuring the accuracy of every Returned Transaction it delivers to another Direct Clearer.  Where an incorrect debit Returned Transaction is delivered, the Direct Clearer that initiated the Transaction must reimburse the receiving Direct Clearer for the value equal to the inaccurate Returned Transaction and any service or interest charges incurred.

#### Error Correction Transactions

- An Error Correction Transaction may only be initiated to correct to the following types of errors:

- a. duplicate payment;

- b. incorrect amount in original payment;

- c. incorrect account number;

- d. canceled PAD agreement; and

- e. transaction not in accordance with PAD agreement.

Returned Transactions (i.e. “I” and “J” records) are not eligible for Error Correction.

- Error Correction Transactions may not be originated to protect a Member from an insolvent Payment Originator.

- An Error Correction Transaction may not be rejected for the reason that the original transaction, where received in the same Exchange Period, has not yet been processed.

#### Time Frames for Error Correction

- a. Delivery of Error Correction Transactions must be made as soon as possible following the Exchange of the original Debit or Credit Transaction, and no later than 3 Business Days following the Settlement date.

#### Accuracy of Error Correction Transactions

- An Originating Direct Clearer must ensure the accuracy of every Error Correction Transaction it delivers to a Processing Direct Clearer.  Where an incorrect Error Correction Transaction is delivered to and received by the Processing Direct Clearer, the Originating Direct Clearer that delivered it must reimburse the Processing Direct Clearer for the value

<!-- page 18 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

equal to the inaccurate Error Correction Transaction and any service or interest charges incurred.

Time Limit for Error Correction Refusal

- A customer may refuse an AFT Error Correction Transaction (Logical Record Type “E” and “F”) provided that it does so within 90 calendar days subsequent to the posting date. In this case, the AFT Error Correction Transaction must be returned using Return Reason Code 915 (to return a Logical Record Type “E”) or 922 (to return a Logical Record Type “F”) in accordance with Standards 005 and 007.

#### Rejected Error Correction Transactions

- An Originating Direct Clearer may not resubmit an Error Correction Transactions (Logical Record Type “E” or “F”) that has been rejected by the Processing Direct Clearer.

### PART IV – CONTROLS & TRACING

#### Retention of File Creation Numbers

- Each Processing Direct Clearer must maintain a record of the last 30 Canadian dollar AFT File Creation Numbers processed.  If the number does not conform to Standard 005 it is cause for rejection.

#### Tracing Facilities

All Direct Clearers must maintain all records necessary to respond to Trace Requests and specific supporting documentation for a minimum period of 12 months, subject to the following exceptions:

- a. a Direct Clearer may require that another Direct Clearer retain its records relating to a specific Adjustment until all tracing information has been provided;

- b. tracing records and specific supporting documentation for an Item in Dispute must be retained until the matter is resolved; and,

- c. upon request, records relating to a period during which a Direct Clearer suffered a Contingency Situation should be retained until the affected Direct Clearer advises that they may be destroyed.

#### Trace Requests, Tracing Limits and Tracing Procedures

- a. A Trace Request (refer to Appendix I) must be initiated by the Originating Direct Clearer to the Processing Direct Clearer at the AFT Exchange Point subject to Regional Clearing Association arrangements. The Originating Direct Clearer is not obliged to respond to an enquiry from a customer of a Processing Direct Clearer.

<!-- page 19 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

- b. A Processing Direct Clearer is not obliged to respond to any Trace Requests received more than 12 months after the AFT Transaction Settlement date.

- c. A Processing Direct Clearer is not obliged to respond to any Trace Requests regarding an AFT Transaction of less than $20.

- d. At the option of the Processing Direct Clearer, a Trace Request may be accepted by telephone. Adequate records of telephone requests must be kept by the Processing Direct Clearer.

- e. The Processing Direct Clearer must advise the Originating Direct Clearer of the status of the AFT Transaction and any action taken, within the following timeframes:

   - i. within 2 Business Days of the date of receipt of the request, for Trace Requests with Settlement dates of up to 30 calendar days; or

   - ii. within 5 Business Days of the date of the receipt of the request, for Trace Requests with Settlement dates of greater than 30 calendar days.

### PART V – SETTLEMENT PROCEDURES

#### Settlement

- a. Each Direct Clearer must maintain a summary of Debit and Credit Transactions, by AFT File, and by Due Date for all AFT Transactions Exchanged for a period of 1 year.

- b. Settlement may not be made for obligations arising from any AFT Transactions contained in a rejected AFT File.

- c. Settlement must be effected for obligations arising from the Exchange and Clearing of Rejected Transactions.

- d. The Settlement date must be the Business Day following the Due Date or the Business Day following the date of Exchange for AFT Transactions delivered after the Due Date.

- e. Where applicable, the rules and regulations of the Regional Clearing Association for the handling of Clearing Logs and Settling of balances will apply.

#### ACSS Entries

- a.  Each Processing Direct Clearer must initiate, in the National Electronic Settlement Region and using stream identifier “C”, a debit entry against each of the other Direct Clearers from which it has received Credit Transactions (i.e., “C”, “F” and “I” Logical Record Types) for Settlement in accordance with subsection 40(d).  Each debit entry must specify the total volume and value of AFT Transactions received from the Direct Clearer being debited.  Such debit entry must be made by 05:00 hours ET on the Settlement date, except where the Settlement date is a Business Day following a Regional or Civic Holiday, in which case entries may be made up to 09:30 hours ET on that day.

<!-- page 20 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

- b. Each Originating Direct Clearer must initiate, in the National Electronic Settlement Region and using stream identifier “D”, a debit entry against each of the other Direct Clearers from which it has delivered Debit Transactions (i.e., “D”, “E” and “J” Logical Record Types).  Each debit entry must specify the total volume and value of AFT Transactions delivered to each Direct Clearer being debited.  Such debit entry must be made by 05:00 hours ET on the Settlement date, except where the Settlement date is a Business Day following a Regional or Civic Holiday, in which case entries may be made up to 09:30 hours ET on that day.

Default

- In the event of a Default, AFT Transactions must be returned or rejected in accordance with the procedures outlined in Rules L1 (for Default of a Direct Clearer) or L2 (for Default of an Indirect Clearer).

### PART VI – DIRECT CLEARER AND CSN INCIDENTS

Direct Clearer Incidents and Notification to the Association

Each Direct Clearer encounters a “Direct Clearer Incident” if it:

- a. cannot process AFT Files and an Exchange Deadline is missed;

- b. cannot send or receive AFT Files and an Exchange Deadline is missed;

- c. cannot make funds available, in accordance with section 8, to the Payee’s account for Credit Transactions; or

- d. has an internal incident that is likely to impact more than one other Direct Clearer (e.g., has sent duplicate AFT Files or AFT Transactions).

Within 15 minutes of becoming aware of encountering a “Direct Clearer Incident”, the Direct Clearer must give notice to the Association by contacting the Payment Operations Centre (see Appendix III of this Rule).

#### Direct Clearer Incident Emergency Conference Call Meeting(s)

- Upon the Association receiving notice from a Direct Clearer encountering a Direct Clearer Incident, it will advise the AFT representatives of each Direct Clearer and such other Persons or entities considered appropriate.  Emergency conference call meetings will be arranged as deemed necessary by the Association in consultation with the AFT representatives.

- During each emergency conference call meeting or as otherwise requested by the Association, the Direct Clearer encountering a Direct Clearer Incident must report on the following information:

- a. the nature of the Direct Clearer Incident, anticipated recovery time, what systems or processes are affected, and suggested schedule of update for communication; and

<!-- page 21 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

- b. if possible, specific details on the cause of the Direct Clearer Incident (e.g., hardware, software, procedural or personnel), what additional Payment Items (if any) are affected, the customer impact (if any), and a summary of the procedures that are being conducted to resolve the Direct Clearer Incident.

CSN Incident

- A “CSN Incident” will be declared if the CSN is not operational for all Direct Clearers (in any situation other than a Force Majeure Situation)

CSN Incident Emergency Conference Call Meeting(s)

- Upon the Association discovering or receiving notice of a potential CSN Incident, it will advise the AFT representatives of each Direct Clearer and such other persons or entities considered appropriate.  The Association, in consultation with the AFT representatives of each Direct Clearer, will determine the nature and extent of the incident and arrange conference call meetings as deemed necessary.

#### Responsibilities of Direct Clearers during a CSN Incident

- In the event the CSN is not operational for Direct Clearers, Direct Clearers must give notice to the Association within 15 minutes of becoming aware, unless the Association originally identified the CSN Incident.

#### Responsibilities of the Association during a CSN Incident

- In the event of a CSN Incident, the Association will report on the CSN Incident during each emergency conference call meeting.  This report will include, at a minimum, the following information:

- a. the nature of the CSN Incident, anticipated recovery time, what systems or processes are affected, likely time for resolution of the CSN problem and suggested schedule of update for communication; and

- b. if possible, specific details of the cause of the CSN Incident (e.g., hardware, software, procedural or personnel), what additional Payment Items (if any) are affected, and a summary of the procedures that are being conducted to resolve the CSN Incident.

#### Responsibilities of Direct Clearers Relating to Exchange of AFT Files

- In the event of a CSN Incident, Direct Clearers must delay pre-scheduled transmissions of AFT Files to each Direct Clearer until such time that the network becomes operational.

#### Responsibilities of Indirect Clearers Relating to Exchange of AFT Files

<!-- page 22 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

- Where an Indirect Clearer with one or more Serviceability Code “0” Branches experiences an interruption in services and cannot make funds available to the Payee’s account in accordance with section 8, it must immediately give notice to the Association by contacting the Payment Operations Centre (see Appendix III of this Rule).

#### Disaster Recovery Site

- Each Direct Clearer must have, and maintain, two separate and distinct sites (primary site and disaster recovery site) connected to the CSN at all times, for the transmission of AFT Files.

- Each Direct Clearer must test its disaster recovery site at least once per calendar year.  The tests will be coordinated by the Association on pre-determined dates.

- The Originating Direct Clearer is prepared to recreate and resubmit an AFT File upon request from a Processing Direct Clearer, provided that such a request is made within 3 Business Days of the AFT File Exchange.  The Processing Direct Clearer should have the facility to process the original Logical Record Type “A” and related control data.

#### Incident Reports

- Each Direct Clearer that is required to report on a Direct Clearer Incident in accordance with this Rule must complete and submit an ACSS/USBE Post Incident Report Form to the Association as soon as possible and no later than 10 Business Days of encountering a Direct Clearer Incident.

### PART VII – NOTICE OF CHANGE PROCEDURES

#### Notice of Change

- This Part outlines procedures for a Processing Direct Clearer to give Notice of Change (NOC) to a Payment Originator via the Originating Direct Clearer, using an automated method.

- a. The procedures outlined below are applicable to all changes to payment routing information affecting Canadian and U.S. dollar accounts. NOC transactions are zero-dollar transactions.

- b. The procedures outlined are applicable to Logical Record Types “S”, “U”, and “V” as defined in Standard 005.

#### Participants

- a.  It is mandatory for Direct Clearers and Public Services and Procurement Canada (PSPC) to receive NOCs.

<!-- page 23 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

- b. A Direct Clearer that elects to use a NOC to notify other Direct Clearers of changes to payment routing information must provide notice to the Association in accordance with section 58.

#### Notification of NOC Participation

- a. Prior to delivering NOCs, a Direct Clearer must notify the Association at least 180 calendar days in advance of the implementation date.  The notice must include the following information:

   - i. the expected implementation date of the NOC issuance, and

   - ii. the delivery frequency.

- b. The Association will notify other participants that the Direct Clearer is prepared, as of its implementation date, to deliver NOC Files subject to subsection (c).  The Association will notify Direct Clearers of all new NOC participation, including implementation dates, and the delivery frequency.

- c. NOC participants must Exchange and successfully process test files with a minimum of two other participants prior to initial Exchange of production files.

#### NOC Cessation and Reissuance

- a. In the event that a NOC participant intends to no longer issue NOCs, it must provide the Association notice of cessation as soon as practicable.

- b. A Direct Clearer must notify the Association in the event that it elects to resume issuing NOCs after having provided notice of cessation in accordance with subsection (a), above. The notice must include the following information:

   - i. the expected implementation date of the NOC reissuance,

   - ii. the delivery frequency, and

   - iii. whether testing will be required prior to implementation and the number of partners involved.

- c. The Association will notify other participants that the Direct Clearer is prepared to reissue NOCs, including implementation dates, and the delivery frequency.

#### Obligation of the NOC Originating Direct Clearer and Inaccurate NOCs

- a.   The NOC Originating Direct Clearer is responsible for the accuracy of the NOC.

- b. A Summary of NOC Transactions Delivered form must be provided by the NOC Originating Direct Clearer.

- c. The NOC Originating Direct Clearer is responsible for every NOC that it delivers and is liable for the indemnification of the Association and its Members for any direct loss, costs or damages, incurred by them as a result of an NOC that it has delivered,

<!-- page 24 -->

- RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

except where such loss, costs or damages resulted from an error by the NOC Processing Direct Clearer.

- d. A Payment Item that is misdirected as a result of an inaccurate NOC, may be treated as an Item in Dispute and dealt with in accordance with Rule A6.

- e. The NOC Originating Direct Clearer must ensure that NOCs for Canadian and US dollar accounts are delivered in separate NOC Files.

#### Obligation of NOC Processing Direct Clearer and Rejected Files and Transactions

- The NOC Processing Direct Clearer’s Data Centre must edit each NOC File received and, if unacceptable give notice to the NOC Originating Direct Clearer that the NOC File is unacceptable, within 3 Business Days after receipt, along with the reason for rejection.

- Where a NOC transaction is rejected, the NOC Processing Direct Clearer must give notice of rejection to the NOC Originating Direct Clearer within 5 Business Days after receipt of the original NOC File, along with the reason for rejection.

- In the case of NOCs for Credit Transactions, where the NOC Processing Direct Clearer forwards an NOC to a Payment Originator, the NOC Processing Direct Clearer must ensure the Payment Originator has been made aware of the importance of accepting and acting upon the NOC in relation to Credit Transactions similar to the importance of accepting and acting upon an NOC in relation to Debit Transactions as set out in Rule H1.

#### File Creation Numbers

- Each Direct Clearer must keep a record of the last 30 File Creation Numbers processed in order to ensure that adequate control of NOC File Creation Numbers is maintained.  If the NOC File Creation Number does not conform to Standard 005, the NOC File must be rejected.

#### Forwarding of NOCs

- The NOC Processing Direct Clearer must forward the NOC to the Payment Originator within 7 Business Days of receipt of the NOC from the NOC Originating Direct Clearer.

#### Record Retention

- The NOC Originating Direct Clearer must have the ability to recreate the NOC File, for a period of 7 Business Days after delivery.

#### Tracing Facilities

- Each Direct Clearer must maintain adequate tracing facilities to ensure that all NOC Originating Direct Clearers and all NOC Processing Direct Clearers are able to trace NOCs for a period of 2 years.  Traces of NOCs may not be initiated to determine whether a NOC has been acted upon.

<!-- page 25 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

### APPENDIX I: AFT SAMPLE TRACE REQUEST FORM

<!-- page 26 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

### APPENDIX II: AFT SAMPLE REIMBURSEMENT CLAIM REQUEST FORM

<!-- page 27 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

### APPENDIX III: PAYMENT OPERATIONS CENTRE CONTACT INFORMATION

Direct Clearer Incident and CSN Incident

<u>Hours of Availability</u> Payment Operations By phone or email from Sunday at 21:30 hours to Friday at Centre – 21:30 hours ET. (On hours support) Payment Operations Monitored voicemail only from Friday at 21:30 hours to Centre – Sunday at 21:30 hours ET. (On hours support)

<u>Telephone Number</u> 1-800-263-8863

<u>Email Address</u> POC@payments.ca

<!-- page 28 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

### APPENDIX IV: PROCEDURES FOR THE MAINTENANCE OF AFT TRANSACTION CODES

Introduction

- This Appendix outlines procedures that are required to add and modify Transaction Codes and Return Reason Codes in Standard 007.

Annual Process for Transaction Codes Updates

- The addition of or modification to a Transaction Code or Return Reason Code by all Direct Clearers and PSPC must occur once per calendar year as described in sections 3 and 4, subject to the evaluation of any ad-hoc requests as described in section 5.

- Requests for adding or modifying a Transaction Code or Return Reason Code must be submitted to the Association by a Direct Clearer or PSPC no later than the first Business Day of January for implementation on the first Business Day of July of the same year, using the “AFT Transaction Code Application Form”.

- Where no requests for the addition or modification of a Transaction Code or Return Reason Code are made by any Direct Clearer or PSPC by the January deadline, a request may be submitted to the Association no later than the first Business Day of April for implementation on the first Business Day of October of the same year.

- All requests received outside of the submissions deadline must be evaluated by the E- Payments Working Group on the basis of potential volume of transactions, potential percentage of total transactions Exchanged bearing the modified or additional Transaction Code, applicability of the modified or additional Transaction Code to a broad cross-section of Payees/Payors, and other issues related to the benefit of the modified or additional Transaction Code as may be identified by the applicant.

Requests for new Transaction Codes for financial transactions that are restricted to a limited range of Payees or Payors may not be considered.  Where a Transaction Code is deemed previously allocated at a generic level, the request for a new Transaction Code must be denied with the recommendation that appropriate descriptive fields, such as originator long name and sundry information, be utilized instead.

Notification of Approved Transaction Codes

- Upon approval by the Board, Direct Clearers must be notified of the additions or modifications of AFT Transaction Codes and their effective dates.

<!-- page 29 -->

RULE F1 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS

### APPENDIX V: PROCEDURES FOR THE MAINTENANCE OF AFT TRANSACTION CODES

Please return to: Canadian Payments Association Payment Operations Centre Tel: 1-800-263-8863 <u>POC@payments.ca</u>
