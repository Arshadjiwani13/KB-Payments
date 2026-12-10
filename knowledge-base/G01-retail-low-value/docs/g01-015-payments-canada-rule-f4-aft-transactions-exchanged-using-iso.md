---
document_id: g01-015
title: 'Payments Canada — Rule F4: AFT Transactions Exchanged Using ISO 20022 Messages (2026)'
group: G01
group_title: Retail Low-Value Payments
also_in:
- G07
source: Payments Canada (Canadian Payments Association)
regulator: PAYCA
jurisdiction: CA
doc_type: rulebook
tier: 1A
status: in-force
effective_date: '2026'
licence: public
source_url: https://www.payments.ca/sites/default/files/f4eng.pdf
format: pdf
page_count: 39
retrieved: '2026-12-10'
retrieval_status: OK
sha256: b017ddc40988fd74ac545e852a2342edfa254b96975d767981683cf790cc889f
converter: pymupdf4llm/2.0
tags:
- ca
- g01
- iso20022
- payca
- rulebook
---

# Payments Canada — Rule F4: AFT Transactions Exchanged Using ISO 20022 Messages (2026)

> **Publisher:** Payments Canada (Canadian Payments Association) · **Jurisdiction:** CA · **Type:** rulebook · **Tier:** 1A · **Status:** in-force · **Date:** 2026  
> **Source:** <https://www.payments.ca/sites/default/files/f4eng.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 39 · **Original:** [g01-015-payments-canada-rule-f4-aft-transactions-exchanged-using-iso.pdf](../originals/g01-015-payments-canada-rule-f4-aft-transactions-exchanged-using-iso.pdf)  
> Rule governing ISO 20022 (pacs.008/pacs.003/pacs.004) AFT exchange in ACSS

---

<!-- page 1 -->

# RULE F4

RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

2026 CANADIAN PAYMENTS ASSOCIATION

This Rule is copyrighted by the Canadian Payments Association. All rights reserved, including the right of reproduction in whole or in part, without express written permission by the Canadian Payments Association.

Payments Canada is the operating brand name of the Canadian Payments Association (CPA). For legal purposes we continue to use “Canadian Payments Association” (or the Association) in these rules and in information related to rules, by-laws, and standards.

<!-- page 2 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

## **TABLE OF CONTENTS**

|IMPLEMENTED  … 5|
|---|
|AMENDMENTS POST-APRIL 2016  … 5|
|INTRODUCTION  … 7|
|SCOPE  … 7|
|GENERAL - REFERENCE  … 7|
|DEFINITIONS  … 8|
|PART I – GENERAL REQUIREMENTS  … 12|
|PARTICIPATION  … 12|
|REGISTRATION FOR THE EXCHANGE OF ISO AFT TRANSACTIONS  … 12|
|ADDITIONAL REQUIREMENTS FOR DIRECT CLEARER PARTICIPATION  … 13|
|ADDITIONAL REQUIREMENTS FOR INDIRECT CLEARER PARTICIPATION  … 13|
|PROHIBITED CONTENT  … 13|
|CHANGES TO AN AFT EXCHANGE POINT  … 14|
|PART II – EXCHANGE & PROCESSING PROCEDURES  … 14|
|ISO AFT FILE LAYOUT  … 14|
|EXCHANGE DEADLINES AND PERIODS  … 14|
|SERVICEABILITY CODE ASSIGNMENT  … 15|
|CREDIT TRANSACTION LEAD TIMES & EXCHANGE  … 15|
|CREDIT TRANSACTION FUNDS AVAILABILITY  … 15|
|DEBIT TRANSACTION EXCHANGE DATES  … 16|
|TRANSMISSION REQUIREMENTS  … 16|
|AFT FILE RECEIPT  … 16|
|AFT INITIAL FILE EDIT AND REJECTED FILES  … 17|
|DELIVERY OF ISO AFT FILES TO INDIRECT CLEARERS  … 17|
|TRANSACTION EDIT, ACCOUNT VALIDATION AND REJECTED TRANSACTIONS .... 17|
|RESUBMISSION OF REJECTED TRANSACTIONS  … 18|
|PROHIBITION AGAINST AMALGAMATION  … 18|
|REMITTANCE INFORMATION  … 18|
|PART III – RETURNS & EXCEPTION PROCESSING  … 20|
|TIME LIMITATION FOR RETURN  … 20|
|EXCEPTIONS TO TIME LIMITATION: DEBTOR/CREDITOR INITIATED RETURNS  … 20<br>UNPOSTED/DISHONOURED TRANSACTIONS/TRANSACTIONS REFUSED BY<br>PAYOR/PAYEE  … 20|

<!-- page 3 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

|RE-PRESENTMENT AND REJECTED RETURNED ISO TRANSACTIONS  … 20<br>RE-ROUTING OF TRANSACTIONS  … 21|
|---|
|REIMBURSEMENT CLAIM  … 21|
|ACCURACY AND DELIVERY OF RETURNED TRANSACTIONS  … 21|
|PAYMENT REVERSAL TRANSACTIONS  … 22<br>|
|TIME FRAMES FOR PAYMENT REVERSAL  … 22|
|TIME LIMIT FOR REFUSAL OF AN ISO AFT PAYMENT REVERSAL TRANSACTION .. 22<br>|
|REJECTED PAYMENT REVERSAL TRANSACTIONS  … 22|
|PART IV – RETENTION & TRACING  … 23|
|MESSAGE IDENTIFICATION NUMBERS RECORDS  … 23|
|TRACING FACILITIES  … 23|
|TRACE REQUESTS, TRACING LIMITS AND TRACING PROCEDURES  … 23|
|PART V – SETTLEMENT PROCEDURES  … 24|
|SETTLEMENT  … 24|
|ACSS ENTRIES  … 24|
|DEFAULT  … 25|
|PART VI – DIRECT CLEARER AND CSN INCIDENTS  … 25|
|DIRECT CLEARER INCIDENTS AND NOTIFICATION TO THE ASSOCIATION  … 25|
|DIRECT CLEARER INCIDENT EMERGENCY CONFERENCE CALL MEETING(S)  … 25|
|CSN INCIDENT  … 26|
|CSN INCIDENT EMERGENCY CONFERENCE CALL MEETING(S)  … 26|
|RESPONSIBILITIES OF DIRECT CLEARERS DURING A CSN INCIDENT  … 26|
|RESPONSIBILITIES OF THE ASSOCIATION DURING A CSN INCIDENT  … 26|
|RESPONSIBILITIES OF DIRECT CLEARERS RELATING TO EXCHANGE OF ISO AFT<br>FILES  … 26|
|RESPONSIBILITIES OF INDIRECT CLEARERS RELATING TO EXCHANGE OF ISO AFT<br>FILES  … 27|
|DISASTER RECOVERY SITE  … 27|
|INCIDENT REPORTS  … 27|
|PART VII – IDENTIFICATION MODIFICATION ADVICE PROCEDURES .... 27|
|IDENTIFICATION MODIFICATION ADVICE  … 27|
|PARTICIPANTS  … 27|
|REGISTRATION AND NOTIFICATION OF IMA PARTICIPATION  … 28|
|IMA CESSATION AND REISSUANCE  … 28|

<!-- page 4 -->

|OBLIGATION OF THE PARTICIPATING MEMBER ORIGINATING AN IMA AND|
|---|
|INACCURATE IMAS  … 28|
|OBLIGATION OF THE PARTICIPATING MEMBER PROCESSING AN IMA AND|
|REJECTED FILES AND TRANSACTIONS  … 29|
|IMA MESSAGE IDENTIFICATION NUMBERS  … 29|
|FORWARDING OF IMAS  … 30|
|RECORD RETENTION  … 30|
|TRACING FACILITIES  … 30|
|APPENDIX I: ISO AFT SAMPLE EXCHANGE PARTICIPATION<br>NOTIFICATION FORM  … 31|
|APPENDIX II: SAMPLE REMITTANCE INFORMATION REMOVAL<br>NOTIFICATION FORM  … 32|
|APPENDIX III: ISO AFT SAMPLE TRACE REQUEST FORM  … 33|
|APPENDIX IV: ISO AFT SAMPLE REIMBURSEMENT CLAIM REQUEST<br>FORM  … 34|
|APPENDIX V: SUMMARY OF ISO AFT DATA DELIVERED  … 35|
|APPENDIX VI: PAYMENT OPERATIONS CENTRE CONTACT<br>INFORMATION  … 37|
|APPENDIX VII: PROCEDURES FOR THE MAINTENANCE OF AFT<br>TRANSACTION CODES  … 38|

<!-- page 5 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### IMPLEMENTED

April 18, 2016

### AMENDMENTS POST-APRIL 2016

- Amendments to Appendix VII section 3 replace operational committee names (‘AFT Sub Committee’ to ‘E-Payments Working Group’) to reflect the restructuring of operational committees.  Approved by the Board December 1, 2016, effective January 3, 2017.

- Amendments to replace references to Standard 017 with the Canadian ISO 20022 Usage Guidelines, approved by the Board December 1, 2016, effective January 30, 2017.

- Amendment to include reasons for reversals and to reference Standard 018, approved by the Board February 23, 2017, effective April 24, 2017.

- Amendments to accommodate Phase 1 of the AFT Enhancements, including an additional daily AFT exchange and changes to the funds availability requirements, approved by the Board June 22, 2017, section 18 effective October 15, 2018, and all other sections effective September 17, 2018.

- Amendments to clarify the requirements of notification of a mission or rejected file. Approved by the Board September 21, effective November 23, 2020.

- Amendments to update the definitions of “Severity 1 Contingency Situations” (now “Direct Clearer Incidents”), “Severity 2 Contingency Situations” (now “CSN Incident”) and notification requirements for those incidents to reflect operational practices. Approved by the Board September 21, 2020, effective November 23, 2020.

- Amendments to provide clarity regarding time frames for Error Corrections. Approved by the Board, September 21, 2020, effective November 23, 2020.

- Amendments to provide a notification period where Direct Clearers will receive requests made for changes to the List of Account Formats and Validation Criteria document. Approved by the Board December 2, 2021, effective January 31, 2022.

- Amendments to Appendix VII to introduce new lead time requirements for new AFT Transaction Codes and Return Reason Codes. Approved by the Board March 2, 2023, effective May 3, 2023.

- Amendments to update information on the access of digitized forms for Incident Reports. Approved by Board March 7, 2024, effective June 17, 2024.

- Amendments to clarify tracing requirements and to accommodate the ACSS clean-up exercise, approved by the Board February 27, 2025, effective April 28, 2025.

<!-- page 6 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

- Amendments to accommodate the Bill Payment Framework Review initiative. Approved by the Board 27, 2025, effective April 28, 2025.

- Amendments to clarify requirements related to the amalgamation of a Direct Clearer or Group Clearer with an Indirect Clearer. Approved by the Board December 9, 2025, effective February 9, 2026.

- Amendments to clarify the notification requirements for Identification Modification Advice. Approved by the Board May 28, 2026, effective July 27, 2026.

<!-- page 7 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

#### Introduction

This Rule governs the Exchange of Automated Funds Transfer (AFT) Transactions through the use of the ISO Usage Guidelines available on the Association website between Canadian FIs that are Participating Members, for the purposes of Clearing and Settlement pursuant to the Canadian Payments Act and the _By-law No.3 - Payment Items and ACSS_ . It includes general rules relating to the Exchange of ISO AFT Files, procedures applicable to the processing of ISO AFT Transactions, as well as the Settlement of obligations arising from the Exchange and Clearing of ISO AFT Debits and Credits Transactions between Participating Members. It also contains procedures applicable to exception processing, problem resolution, incidents, and escalation procedures in the ISO 20022 AFT environment.

Nothing in this Rule is intended to impede or restrict any Member from complying with applicable legislation. Such legislation may include the Personal Information Protection and Electronic Documents Act, SC 2000, c 5, or the Proceeds of Crime (Money Laundering) and Terrorist Financing Act, SC 2000, c 17.

References to Eastern Time (ET) in this Rule are to be understood as either Eastern Standard Time or Eastern Daylight Time, depending on the time in Ottawa.

#### Scope

This Rule applies to all Canadian and US dollar ISO AFT Transactions as defined within the ISO AFT Usage Guidelines, subject to the exceptions outlined in Rule K8.

For rules and procedures applicable to AFT Transactions issued in accordance with Standard 005, refer to Rule F1.

#### General - Reference

This Rule must be read in conjunction with the following Rules, Standards and guidelines:

- a. Introduction to the ACSS Rules;

- b. Rule A4;

- c. Rule F7;

- d. Rule F8;

- e. Rule K5;

- f. Rule K8;

- g. Rule H1;

- h. Rule H3;

- i. Rule G12;

- j. Standard 007;

<!-- page 8 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

- k. Standard 018; and

- l. The ISO AFT Usage Guidelines.

#### Definitions

In this Rule,

“Adjustment” means a credit or debit required to rectify or reconcile a clearing error. Examples of such errors include, but are not limited to, the receipt of Free Items, capture or balancing errors, or missing items;

“AFT” means Automated Funds Transfer by electronic media and in accordance with Standard 005 and the ISO AFT Usage Guidelines;

“AFT Exchange Point” means the electronic site from which a Direct Clearer delivers and receives AFT Files;

“AFT File” means a file containing one or more AFT Transactions as outlined in ISO AFT Usage Guidelines;

“AFT Initial File Edit” means the process of validating an Exchanged AFT File;

“AFT Transaction” means a Payment Item Exchanged in an AFT File as defined in Standard 005 or the ISO AFT Usage Guidelines;

“CPA Services Network (CSN)” means the Association managed network that is used by CSN participants to transmit certain electronic Payment Items, and which may be used to transmit proprietary files on a bilateral basis, as agreed to by the parties and with the consent of the Association;

“Creditor” means a Payee of an ISO AFT Transaction;

“Debtor” means a Payor of an ISO AFT Transaction;

“Due Date” means the date indicated by the Payment Originator of the transaction on which AFT Transaction funds are to be credited to a Creditor’s account, in case of an ISO AFT Credit Transaction, or debited from a Debtor’s account, in case of an ISO AFT Debit Transaction;

“Exchange Deadline” means the point in time at the end of an Exchange Period. For example, where the Exchange Period is between 09:30:01 hours ET and 16:30:00 hours ET, the Exchange Deadline is 16:30:00 hours ET;

“Exchange Period” means a period of time defined in this Rule in which an AFT File may be Exchanged between an Originating and a Processing Direct Clearer;

<!-- page 9 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

“Extended Remittance Information” means any detail provided in an ISO AFT Debit Transaction or an ISO AFT Credit Transaction in the following elements (including their respective subelements) as defined in the ISO AFT Usage Guidelines, Parts A and B:

- a. Ultimate Debtor;

- b. Ultimate Creditor;

- c. Initiating Party;

- d. Related Remittance Information; or

- e. Structured Remittance Information;

“IC Cut-off” means, in relation to an ISO AFT Credit Transaction, the point in time 2 hours following the end of the Exchange Period in which the AFT File containing the transaction was Exchanged. For example, where the Exchange Period is between 09:30:01 hours ET and 16:30:00 hours ET, the IC Cut-off is 18:30:00 hours ET;

“Identification Modification Advice (IMA)” means a non-financial transaction created by a Participating Member to allow the Originating Participating Member to inform a Payment Originator of a change to the payment routing information, including the Account Number; [Note this is equivalent to a Notice of Change (NOC) as defined in Rule F1];

“IMA Message” means a message containing one or more IMAs as outlined in the ISO AFT Usage Guidelines;

“Instructed Agent” means the Participating Member that is instructed by the previous Member to carry out the payment instruction;

“Instructing Agent” means the Participating Member instructing the next Member to carry out the payment Instruction;

“ISO AFT Credit Transaction” means a credit Payment Item Exchanged in an AFT File as defined in the ISO AFT Usage Guidelines, Part A;

“ISO AFT Debit Transaction” means a Pre-authorized Debit Payment Item within the meaning of Rule H1 Exchanged in an AFT File as defined in the ISO AFT Usage Guidelines, Part B;

“ISO AFT File” means an AFT File containing one or more ISO AFT Transactions;

“ISO AFT Message Types” means the structure of an ISO AFT File created in accordance with the ISO AFT Usage Guidelines;

“ISO AFT Transaction” means an AFT Transaction as defined in the ISO AFT Usage Guidelines;

<!-- page 10 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

“Originating Direct Clearer” means the Direct Clearer that delivers AFT Files to another Direct Clearer;

“Originating Participating Member” means a Participating Member that originates an ISO AFT File or receives an ISO AFT File from a Payment Originator;

“Participating Member” means any Member that registers to participate in the Exchange of ISO AFT Transactions;

“Payment Originator” means a business, association, government or other entity which, upon authorization from its Payee or Payor, initiates an AFT Transaction;

“Payment Reversal Transaction” means an AFT Transaction used to correct an error made by the Payment Originator or the Originating Direct Clearer as defined in the ISO AFT Usage Guidelines, Part D. [Note: This is the Standard 005 equivalent to an Error Correction Transaction];

“Processing Direct Clearer” means the Direct Clearer that receives AFT Transactions from an Originating Direct Clearer;

“Rejected ISO AFT Transaction” means an ISO AFT Transaction which has not passed the Transaction Edit by the Processing Direct Clearer, and is delivered back to the Originating Direct Clearer in an AFT File as defined the ISO AFT Usage Guidelines, Part C;

“Remittance Beneficiary” means the Debtor or Creditor to whom the Payment Originator is providing Remittance Information;

“Remittance Information” means all detail provided within the Extended Remittance Information and the Unstructured Remittance Information elements in an ISO AFT Debit Transaction or an ISO AFT Credit Transaction;

“Returned ISO AFT Transaction” means an ISO AFT Transaction which is unpostable, dishonoured or refused by the Payor or Payee at the Branch of account and is delivered back to the Participating Member that initiated the original AFT Transaction in an AFT File as defined in the ISO AFT Usage Guidelines;

"Return Reason Code” means a three digit code, as assigned by the Association and defined in Standard 007, which is used by the Processing Direct Clearer or Indirect Clearer to identify the reason for the return of the payment to the Payee/Payor;

“Serviceability Code” means a code representing the number of Business Days required to credit a Payee’s account with an AFT Credit Transaction on the date those funds are to be made available;

“Summary of ISO AFT Data Delivered” means a summary substantially in the form of Appendix V, listing the total number and dollar amount of the AFT Transactions contained in an ISO AFT File;

<!-- page 11 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

“Trace Request” means a request by the Originating Direct Clearer for the trace of an AFT Transaction which has been delivered to a Processing Direct Clearer;

“Transaction Code” means a three digit code, as assigned by the Association and defined in Standard 007, which is used by the Payment Originator to identify the type of payment, and by the Processing Direct Clearer or Indirect Clearer to further identify the payment to the Payee/Payor;

“Transaction Edit” means the process of validating individual AFT Transactions contained on an Exchanged AFT File in accordance with Standard 005, the ISO AFT Usage Guidelines and the Financial Institution File (FIF);

“Unstructured Remittance Information” means the information contained within the Unstructured Remittance Element as defined in the ISO AFT Usage Guidelines, Parts A and B;

“Universal Resource Locator (URL)” means a unique address for an object on the internet, containing a “protocol” (e.g. http, https, ftp, ldap, mailto, etc.) and an address that identifies the location of something (e.g. a domain and path to a file such as “xyz.com/index.htm”, an email address, a telephone number, etc.).  A domain name (e.g. “example.com”) by itself is not a URL;

“Warehoused AFT Transactions” means those AFT Transactions held by a Direct Clearer for future processing.

<!-- page 12 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### PART I – GENERAL REQUIREMENTS

Participation

- a. Subject to subsection 1(b) and sections 2 and 3, each Direct Clearer must participate in the Exchange of ISO AFT Files via the CSN.

- b. Where a Direct Clearer amalgamates with an Indirect Clearer and that Indirect Clearer has Clearing arrangements in place with a different Direct Clearer that is not part of the amalgamation, the amalgamating Direct Clearer may allow the other Direct Clearer to continue to Exchange ISO AFT Files using the Institution Number of the Indirect Clearer during the transition period set out in Rule D4.

Registration for the Exchange of ISO AFT Transactions

- a. Each Member that elects to participate in the Exchange of ISO AFT Transactions must register by providing notice in the form of Appendix I to the Association, at least 180 calendar days in advance of their first intended Exchange.

- b. Registration with the Association constitutes notice that the Member will:

   - i. develop the capability to deliver and receive all ISO AFT Messages Types as defined in the ISO AFT Usage Guidelines, by the date of their first Exchange; and

   - ii. employ security controls to protect the integrity, privacy and confidentiality of ISO AFT Transaction content, including any personal or otherwise sensitive information, in accordance with Standard 018;

Note: For further clarity, the requirement to develop the capability to deliver and receive all ISO AFT Message Types does not obligate Members to initiate any ISO AFT Transaction(s) or restrict the right and discretion of an Originating Participating Member to decline acceptance or inclusion of any content, from its Payment Originator, that is intended to form Remittance Information.

- c. Prior to the Exchange of ISO AFT Files, the Participating Member must ensure successful completion of a test of its ISO AFT Message Types using tools and criteria as set out by the Association in its on-boarding process.

- d. Each Participating Member must receive all ISO AFT Message Types destined for all of its Branches and any FI for which it is a Clearing Agent.

- e. Each Originating Participating Member is responsible and liable for any direct loss, costs or damages incurred by other Participating Members or the Association as a result of every ISO AFT Credit Transaction, and every Payment Item purporting to be an ISO AFT Credit Transaction, that it Exchanges for the purpose of Clearing and

<!-- page 13 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

Settlement. Each Originating Participating Member must indemnify the Association and its Members for any direct loss, costs or damages caused by the Originating Participating Member’s failure to comply with this Rule. In no event is an Originating Participating Member responsible for any indirect, consequential, special, aggravated, punitive or exemplary damages, including lost profits, regardless of the cause of action.

Additional Requirements for Direct Clearer Participation

Direct Clearers registering to participate in accordance with Section 2 must:

- a. deliver and receive ISO AFT Files at a minimum of one AFT Exchange Point (i.e., 10 – Montreal, 20 – Toronto, 90 – Calgary and 00 – Vancouver) and provide notice of which it will use to the Association;

- b. provide the Association with its Account Number Formats and Validation Criteria (for all Canadian and U.S. dollar accounts domiciled in Canada) for reproduction in the Association’s “List of Account Number Formats and Validation Criteria”;

- c. submit a request for change, as necessary, to the Association in accordance with the procedures outlined in the CSN Service Level Description (SLD); and

- d. ensure bilateral testing has been successfully completed with at least two Participating Direct Clearers.  At a minimum, such testing must include the following: file creation, file transmission, forward presentment of ISO AFT Debit and Credit Transactions, returns and reversals of such debits and credits, representment of returned debits, notices of change (IMA Message Type) and end of day reporting. The Association must be notified of the successful completion of the bilateral testing by each Participating Direct Clearer.

Note: Bilateral testing may take place with only one testing partner where there are only two Participating Direct Clearers.

Additional Requirements for Indirect Clearer Participation

- An Indirect Clearer may not provide notice of intent to participate in the Exchange of ISO AFT Files, unless its Clearing Agent is already a Participating Member.

#### Prohibited Content

Each Participating Member that Exchanges an ISO AFT Transaction for a Payment Originator will prescribe terms and conditions prohibiting the Payment Originator from including any harmful content in the ISO AFT Transaction. For greater certainty, harmful content includes anything that:

- a. is illegal, relates to illegal activities, or the inclusion or transmission of which is otherwise in contravention of applicable law;

<!-- page 14 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

- b. is the personal information of an individual, unless such inclusion has been appropriately consented to by that individual, in accordance with applicable law, including personal information protection legislation; or

- c. the receipt or use of which may cause harm to the Remittance Beneficiary or any Member that transmits or processes the ISO AFT Transaction (examples of content that may cause harm include malicious code and deceptive or malicious URLs).

For greater certainty, the foregoing list is not exhaustive. Each Participating Member may describe and prohibit such additional harmful content as it deems appropriate.

Changes to an AFT Exchange Point

- a. A Direct Clearer may cease to accept ISO AFT Files at any AFT Exchange Point by providing 180 calendar days Date written notice to the Association, provided they continue to Exchange through a minimum of one AFT Exchange Point. The Association will give notice to all other Direct Clearers. Withdrawal from an AFT Exchange Point with less than 180 calendar days’ notice requires the unanimous consent of all Direct Clearers.

- b. Where a Direct Clearer wishes to add an additional Exchange Point, it must provide the Association with at least 90 calendar days’ notice in advance of the effective date of the addition.

### PART II – EXCHANGE & PROCESSING PROCEDURES

ISO AFT File Layout

- The content and structure of an ISO AFT File must be in accordance with the ISO AFT Usage Guidelines.

- An ISO AFT Transaction may not include a URL unless the URL is contained in the Related Remittance Information Element as defined in the ISO AFT Usage Guidelines, Parts A and B.

Exchange Deadlines and Periods

- An ISO AFT File may be Exchanged within the following Exchange Periods, as organized by the applicable Exchange Deadline (in ET):

<!-- page 15 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

|Exchange Deadline<br>(for receipt of file)<br>(Business Days only)|Exchange Period|
|---|---|
|1<br>09:30:00 hours|21:00:01 – 09:30:00 hours<br>(this period begins on one<br>Business Day and ends on<br>the next Business Day)|
|2<br>16:30:00 hours|09:30:01 – 16:30:00 hours|
|3<br>21:00:00 hours|16:30:01 – 21:00:00 hours|

Serviceability Code Assignment

Each Direct Clearer must designate on the FIF a Serviceability Code of:

- a. “0” for each of its destination Branches; and

- b. Either “0”, “1”, or “2” for each destination Branch of an FI for which it acts as a Clearing Agent.

Credit Transaction Lead Times & Exchange

- Each Originating Direct Clearer must Exchange AFT Credit Transactions, where available, on or before the Due Date, in accordance with the lead time requirement and Serviceability Code of the destination Branch. Serviceability Codes and associated lead times are as follows:

- a. Serviceability Code “0” – Credit Transactions must be Exchanged on the earlier of (i) the Business Day prior to the Due Date, where the Credit Transactions are available for Exchange; or (ii) the Due Date;

- b. Serviceability Code “1” – Credit Transactions must be Exchanged 1 Business Day before the Due Date; and

- c. Serviceability Code “2” – Credit Transactions must be Exchanged 2 Business Days before the Due Date.

#### Credit Transaction Funds Availability

Where a Credit Transaction is received by a Creditor’s FI in accordance with sections 11 and 18, that Processing Direct Clearer or Indirect Clearer, unless precluded by a prior restriction placed on the Creditor’s account, is responsible for ensuring the funds are available for withdrawal or other use in accordance with the terms of agreement (for example, an account agreement) between the Creditor’s FI and the Creditor within the following timeframes:

<!-- page 16 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

- a. Subject to subsections (c) and (d), where the destination Branch is a Serviceability Code “0”, funds must be made available within 2 hours of the Exchange Deadline by which the transaction was received.

- b. Where the destination Branch is a Serviceability Code “1” or “2”, funds must be made available by the opening of business on the Due Date of the transaction.

- c. Subject to subsection (d), where the destination Branch is an Indirect Clearer with a Serviceability Code “0”, funds must be made available within 2 hours of the IC Cutoff by which the transaction was received by the Indirect Clearer.

- d. i. Where a Credit Transaction is received the Business Day prior to the Due Date, funds must be made available by the opening of business on the Due Date.

   - ii. Where a Credit Transaction is destined to an account other than a demand deposit account, the transaction may be treated as though destined to a Serviceability Code “1” Branch.

#### Debit Transaction Exchange Dates

- An Originating Direct Clearer may not deliver an ISO AFT Debit Transaction to a Processing Direct Clearer prior to the Due Date.

#### Transmission Requirements

- a. An Originating Direct Clearer must make reasonable efforts to transmit ISO AFT Files with sufficient time to allow the Processing Direct Clearer to receive the file prior to the applicable Exchange Deadline.

- b. A Summary of ISO AFT Data Delivered, substantially in the Form Appendix V, must be sent to the Processing Direct Clearer concurrent with the Exchange of the associated ISO AFT File.

#### AFT File Receipt

- a. An ISO AFT File is considered delivered in the Exchange Period in which the Processing Direct Clearer receives the file, regardless of whether transmission was initiated in a previous Exchange Period.

- b. With respect to the first and second Exchange Period, where a Processing Direct Clearer does not receive an ISO AFT File from an Originating Direct Clearer within the applicable Exchange Period, the Processing Direct Clearer must give notice to the Originating Direct Clearer of non-receipt or late receipt as soon as possible and no later than 1 hour after the applicable the Exchange Deadline.

<!-- page 17 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

- c. With respect to the third Exchange Period, where a Processing Direct Clearer does not receive an ISO AFT File from an Originating Direct Clearer, the Processing Direct Clearer must give notice to the Originating Direct Clearer of non-receipt or late receipt as soon as possible and prior to the first Exchange Deadline.

AFT Initial File Edit and Rejected Files

   - a. With respect to the first and second Exchange Period, the Processing Direct Clearer must perform an initial edit check on each ISO AFT File received, in accordance with the ISO AFT Usage Guidelines, and if unable to process the ISO AFT File, must give notice to the Originating Direct Clearer as soon as possible and no later than 1 hour after the applicable Exchange Deadline, by indicating the Message Identification Number(s), the Creation Date and Time(s), and the reason for rejecting the ISO AFT File.

   - b. With respect to the third Exchange Period, a Processing Direct Clearer must perform an initial edit check on each ISO AFT File received, in accordance with the ISO AFT Usage Guidelines, and if unable to process the ISO AFT File, must give notice to the Originating Direct Clearer as soon as possible and prior to the first Exchange Deadline, by indicating the Message Identification Number(s), the Creation Date and Time(s), and the reason for rejecting the ISO AFT File.

   - c. If the Originating Direct Clearer is unable to resend an ISO AFT File rejected under subsection (a) in the same Exchange Period, the Originating Direct Clearer may resend the file in a subsequent Exchange Period.

- A Participating Member may reject an ISO AFT Transaction containing a URL located in an element other than the Related Remittance Information Element, as defined in the ISO AFT Usage Guidelines, Parts A and B.

Delivery of ISO AFT Files to Indirect Clearers

- A Processing Direct Clearer acting for an Indirect Clearer with Branch(es) bearing Serviceability Code “0” must deliver, at a minimum, all ISO AFT Credit Transactions destined for that Indirect Clearer’s Serviceability Code “0” Branch(es) no later than the IC Cut-off applicable to the ISO AFT Credit Transactions.

Note: For greater clarity, nothing in this Rule prevents a Processing Direct Clearer and an Indirect Clearer from establishing a mutually agreed upon time for the delivery of transactions that is earlier than the IC Cut-off.

#### Transaction Edit, Account Validation and Rejected Transactions

- a. ISO AFT Transactions failing to pass the Transaction Edit must be rejected and delivered back to the Originating Direct Clearer in an ISO AFT File no later than the Business Day following editing of the original ISO AFT File.  The total number of

<!-- page 18 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

Rejected Transactions due on each Settlement date must be included with the appropriate totals in the Summary of ISO AFT Data Delivered (Appendix V).

- b. i. Each Direct Clearer must notify the Association of additions or revisions to validation routines and account number formats by submitting an Account Validation Input Sheet.  Direct Clearers will have the greater of 180 calendar days or the stated effectiveness date to implement the change upon circulation of the Account Validation Input Sheet by the Association.

   - ii. A Processing Direct Clearer may not reject ISO AFT Transactions destined to an Indirect Clearer for which it acts as Clearing Agent for reason of invalid account number, where the Clearing Agent has not made available the Indirect Clearer’s account number formats and validation routines for publication in the Association’s “List of Account Number Formats and Validation Criteria” in accordance with paragraph (i).

- c. i. Rejected ISO AFT Transactions, bearing a 900 Return Reason Code and the appropriate invalid data element(s), must be delivered back to the Originating Direct Clearer in accordance with the ISO AFT Usage Guidelines, Part C.

   - ii. Where an ISO AFT File contains 50 or more Rejected Transactions, the Processing Direct Clearer must immediately notify the Originating Direct Clearer.

- d. i. Credit Transactions with a Due Date more than 30 calendar days prior to the File Creation Date must be rejected.

   - ii. Debit Transactions with a Due Date more than 173 calendar days prior to the Creation Date and time element of the ISO AFT File may be rejected.

#### Resubmission of Rejected Transactions

If an ISO AFT Transaction has been rejected by a Processing Direct Clearer, it may only be resubmitted by the Originating Direct Clearer as a new transaction.

#### Prohibition against Amalgamation

Each ISO AFT Transaction received by a Processing Direct Clearer must be handled individually and may not be amalgamated with any other AFT Transaction.

#### Remittance Information

- a. Subject to subsection (b), A Participating Member that receives Remittance Information contained in an ISO AFT Transaction from another Participating Member may not remove or alter the Remittance Information.

<!-- page 19 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

- b. Where a Participating Member reasonably believes that the Remittance Information in an ISO AFT Transaction contains content the receipt or use of which poses a real risk of immediate and significant harm to the recipient, it may remove or withhold the Remittance Information provided that it:

   - i. passes along the ISO AFT Transaction to the next Instructed Agent in furtherance of posting or posts the transaction to the account of the Remittance Beneficiary, as applicable; and

   - ii. promptly provides notice, substantially in the form of Appendix II, to the next Instructed Agent or Remittance Beneficiary, as applicable, of the removal or withholding of the Remittance Information unless otherwise required by applicable law.

- c. Where a Participating Member receives a Notification of Removal, it must, as applicable, promptly pass the notification to the Participating Member holding the account of the Remittance Beneficiary or, where it is the holder of the account, provide the details of the Remittance Information removal or withholding to the Remittance Beneficiary.

Note: For further clarity, no Participating Member is required by subsection (b) to scan or otherwise examine the Remittance Information contained in any ISO AFT Transaction received from another Participating Member, or to remove or withhold any such Remittance Information. Nothing in this section detracts from the responsibility and liability obligations of an Originating Participating Member as established in subsection 2(e) of this Rule, or of a Member that Exchanges a PAD as established in section 6 of Rule H1. For procedures addressing circumstances in which an ISO AFT File or one or more ISO AFT Transactions does not pass the initial edits or cannot be posted, see sections 16, 18, 19, 28 and 29.

- The obligations set out in section 22 do not apply to transactions destined to an FI that has not registered pursuant to section 2.

- Subject to subsection 22(b), a Remittance Beneficiary’s Participating Member must provide or make available all Unstructured Remittance Information to the Remittance Beneficiary as soon as possible and no later than the Business Day following the date funds are debited from or credited to the Remittance Beneficiary’s account.

- a. Subject to subsection 22(b), a Participating Member must provide or make available the Extended Remittance Information to the Remittance Beneficiary, in accordance with an agreement between those parties, where requested in advance of the item being debited from or credited to the Remittance Beneficiary’s account.

- b. Extended Remittance Information requested in accordance with subsection (a) must be provided or made available as soon as possible and no later than the Business Day following the date the Remittance Beneficiary’s account was debited

<!-- page 20 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

or credited unless otherwise requested by the Remittance Beneficiary and agreed to by the Participating Member.

- c. The Participating Member must provide or make available the Extended Remittance Information, in accordance with its internal tracing procedures, where requested by the Remittance Beneficiary within 90 calendar days of the date the item was debited from or credited to the Remittance Beneficiary’s account.

### PART III – RETURNS & EXCEPTION PROCESSING

Time Limitation for Return

- Subject to sections 27 and 28, where an FI is returning an ISO AFT Debit Transaction or ISO AFT Credit Transaction, it must return the transaction no later than the Business Day following receipt by the first organizational unit that is able to make or act upon a decision to dishonour or refuse an Item.

Exceptions to Time Limitation: Debtor/Creditor Initiated Returns

- Each ISO AFT Debit Transaction being returned due to a Debtor’s claim for reimbursement must be returned in accordance with the time limitation set out in Rule H1.

- An ISO AFT Credit Transaction may be refused by a Creditor up to and including 90 calendar days after the date on which the transaction was processed to the Creditor’s account. Credit Transactions being refused after this time must be addressed outside of the Clearing.

#### Unposted/Dishonoured Transactions/Transactions Refused by Payor/Payee

- ISO AFT Transactions issued in accordance with the ISO AFT Usage Guidelines, Parts A, B and C, that are accepted in the AFT Initial File Edit by the Processing Direct Clearer and subsequently unposted, dishonoured or refused by a Debtor or a Creditor must be returned using the applicable Return Reason Code indicated in Standard 007.

- A Returned ISO AFT Transaction, as defined in the ISO AFT Usage Guidelines, Part C, accepted in the AFT Initial File Edit may not be returned for the purpose of Clearing and Settlement.  It must be treated as an Item in Dispute. (Refer to Rule A6.)

#### Re-presentment and Rejected Returned ISO Transactions

- An ISO AFT Debit Transaction which has been returned for the reason “Non-Sufficient Funds” (Return Reason Code 901), or “Funds Not Cleared” (Return Reason Code 908), may be re-presented on a one-time only basis. The Payment Originator may re-present an Item within 30 calendar days following the return of the original Debit Transaction.  In addition, a Pre-Authorized Debit may only be re-presented for the same amount as the original Pre-

<!-- page 21 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

Authorized Debit (i.e. may not include additional charges).  If the ISO AFT Debit Transaction is dishonoured a second time, it may not be re-presented by the Originating Participating Member.

- Despite section 31, a Processing Direct Clearer may not resubmit a Returned ISO AFT Transaction that has been rejected by the Originating Direct Clearer.

#### Re-Routing of Transactions

- Where a Participating Member undertakes the re-routing of an ISO AFT Debit Transaction or an ISO AFT Credit Transaction, any liability resulting directly from the re-routing must be borne by that FI.

- Where a Participating Member has elected to re-route an ISO AFT Debit Transaction or an ISO AFT Credit Transaction and wishes to advise the Payment Originator of corrections to Branch account information, the re-routing FI must deliver an Identification Modification Advice (IMA), as defined in the ISO AFT Usage Guidelines, Part E.

#### Reimbursement Claim

- Where a Reimbursement Claim is required for the return of an ISO AFT Debit Transaction (refer to Rule H1), the Payor’s FI must retain the Reimbursement Claim for a minimum period of 12 months from the date the Item was returned.

- In the event that a copy of the Reimbursement Claim is required, the following procedures must apply:

- a. The Originating Direct Clearer must submit a Reimbursement Claim Request Form (sample provided in Appendix III) to the Processing Direct Clearer (refer to the AFT Master Contact List) prior to the expiration of the 12 month retention timeframe.

- b. Where the Debtor’s FI is an Indirect Clearer, the Processing Direct Clearer must forward the completed Reimbursement Claim Request Form to that Indirect Clearer as soon as possible but no later than the next Business Day.

- c. The Debtor’s FI must fulfill the request within 30 calendar days of receipt by:

   - i. providing a copy of the Reimbursement Claim to the requestor; or

   - ii. if unable to do so, by reimbursing the amount of the claim, according to the instructions provided in the Reimbursement Claim Request Form.

#### Accuracy and Delivery of Returned Transactions

- A Direct Clearer initiating a Returned ISO AFT Transaction is responsible for ensuring the accuracy of every Returned ISO AFT Transaction it delivers to another Direct Clearer.  Where an incorrect debit Returned ISO AFT Transaction is delivered, the Direct Clearer that initiated

<!-- page 22 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

the Transaction must reimburse the receiving Direct Clearer for the value equal to the inaccurate Returned ISO AFT Transaction and any service or interest charges incurred.

#### Payment Reversal Transactions

Payment Reversal Transactions (as defined in the ISO AFT Usage Guidelines) may only be originated to reverse an ISO AFT transaction for the following reasons:

   - a. duplicate payment;

   - b. incorrect amount in original payment;

   - c. incorrect account number;

   - d. canceled PAD agreement; and

   - e. transaction not in accordance with PAD agreement.

- Returned ISO AFT Transactions (as defined in the ISO AFT Usage Guidelines, Part C) are not eligible for reversal using a Payment Reversal Transaction.

- Payment Reversal Transactions may not be originated to protect a Member from an insolvent Payment Originator.

- A Payment Reversal Transaction may not be rejected for the reason that the original transaction, where received in the same Exchange Period, has not yet been processed.

#### Time Frames for Payment Reversal

- Delivery of Payment Reversal Transactions must be made as soon as possible following the Exchange of the original ISO AFT Debit Transaction or ISO AFT Credit Transaction, and no later than 3 Business Days following the Settlement date.

#### Time Limit for Refusal of an ISO AFT Payment Reversal Transaction

- A customer may refuse a Payment Reversal Transaction as defined in the ISO AFT Usage Guidelines, Part D, provided that it does so within 90 calendar days subsequent to the posting date. The Payment Reversal Transaction must be returned using Return Reason Code 915 for debits or 922 for credits in accordance with Standard 007.

#### Rejected Payment Reversal Transactions

- An Originating Direct Clearer may not resubmit a Payment Reversal Transaction that has been rejected by the Processing Direct Clearer.

<!-- page 23 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### PART IV – RETENTION & TRACING

#### Message Identification Numbers Records

- Each ISO AFT Message Type delivered by the Originating Direct Clearer to the Processing Direct Clearer must bear a Message Identification number unique to that Processing Direct Clearer. Message Identification Numbers may not be repeated within a 12 month period. Each new Message Identification number must be numbered in sequence, increasing by increments of one (i.e., [previous message identification number] +1).

#### Tracing Facilities

All Direct Clearers must maintain all records necessary to respond to Trace Requests and specific supporting documentation for a minimum period of 12 months, subject to the following exceptions:

- a. a Direct Clearer may require that another Direct Clearer retain its records relating to a specific Adjustment until all tracing information has been provided;

- b. tracing records and specific supporting documentation for an Item in Dispute must be retained until the matter is resolved; and,

- c. upon request, records relating to a period during which a Direct Clearer suffered a Contingency Situation should be retained until the affected Direct Clearer advises that they may be destroyed.

Trace Requests, Tracing Limits and Tracing Procedures

- a. A Trace Request (refer to Appendix III) must be initiated by the Originating Direct Clearer to the Processing Direct Clearer at the AFT Exchange Point subject to Regional Clearing Association arrangements. The Originating Direct Clearer is not obliged to respond to an enquiry from a customer of a Processing Direct Clearer.

- b. A Processing Direct Clearer is not obliged to respond to any Trace Requests received more than 12 months after the Settlement date of the ISO AFT Transaction.

- c. A Processing Direct Clearer is not obliged to respond to any Trace Requests regarding an ISO AFT Transaction of less than $20.

- d. At the option of the Processing Direct Clearer, a Trace Request may be accepted by telephone. Adequate records of telephone requests must be kept by the Processing Direct Clearer.

- e. The Processing Direct Clearer must advise the Originating Direct Clearer of the status of the ISO AFT Transaction and action taken, within the following timeframes:

<!-- page 24 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

- i. within 2 Business Days of the date of receipt of the request, for Trace Requests with Settlement dates of up to 30 calendar days; or

- ii. within 5 Business Days of the date of the receipt of the request, for Trace Requests with Settlement dates of greater than 30 calendar days.

### PART V – SETTLEMENT PROCEDURES

#### Settlement

- a. Each Direct Clearer must maintain a summary of ISO AFT Debit Transactions and ISO AFT Credit Transactions, by ISO AFT File, and by Due Date for all ISO AFT Transactions Exchanged for a period of 1 year.

- b. Settlement may not be made for obligations arising from any transactions contained in a rejected ISO AFT File.

- c. Settlement must be effected for obligations arising from the Exchange and Clearing of Rejected ISO AFT Transactions.

- d. The Settlement date must be the Business Day following the Due Date or the Business Day following the date of Exchange for ISO AFT Transactions delivered after the Due Date.

- e. Where applicable, the rules and regulations of the Regional Clearing Association for the handling of Clearing Logs and Settling of balances will apply.

#### ACSS Entries

- a. Each Processing Direct Clearer must initiate, in the National Electronic Settlement Region and using stream identifier “AFTC”, a debit entry against each of the other Direct Clearers from which it has received credit transactions (i.e., ISO AFT Credit Transactions, Payment Reversals for ISO AFT Debit Transactions, and returned ISO AFT Credit Transactions) for Settlement in accordance with subsection 48(d). Each debit entry must specify the total volume and value of ISO AFT Transactions received from the Direct Clearer being debited.  Such debit entry must be made by 05:00 hours ET on the Settlement date, except where the Settlement date is a Business Day following a Regional or Civic Holiday, in which case entries may be made up to 09:30 hours ET on that day.

- b. Each Originating Direct Clearer must initiate, in the National Electronic Settlement Region and using stream identifier “AFTD”, a debit entry against each of the other Direct Clearers from which it has delivered Debit Transactions (i.e., ISO AFT Debit Transactions, Payment Reversals for ISO AFT Credit Transactions, and returned ISO

<!-- page 25 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

AFT Debit Transactions).  Each debit entry must specify the total volume and value of ISO AFT Transactions delivered to each Direct Clearer being debited. Such debit entry must be made by 05:00 hours ET on the Settlement date, except where the Settlement date is a Business Day following a Regional or Civic Holiday, in which case entries may be made up to 09:30 hours ET on that day.

Default

- In the event of a Default, AFT Transactions must be returned or rejected in accordance with the procedures outlined in Rules L1 (for Default of a Direct Clearer) or L2 (for Default of an Indirect Clearer).

### PART VI – DIRECT CLEARER AND CSN INCIDENTS

Direct Clearer Incidents and Notification to the Association

Each Direct Clearer encounters a “Direct Clearer Incident” if it:

- a. cannot process ISO AFT Files and an Exchange Deadline is missed;

- b. cannot send or receive ISO AFT Files and an Exchange Deadline is missed;

- c. cannot make funds available, in accordance with section 12, to the Payee’s account for Credit Transactions; or

- d. has an internal incident that is likely to impact more than one other Direct Clearer (e.g., has sent duplicate AFT Files or AFT Transactions).

Within 15 minutes of becoming aware of encountering a “Direct Clearer Incident”, the Direct Clearer must give notice to the Association by contacting the Payment Operations Centre (see Appendix VI of this Rule).

Direct Clearer Incident Emergency Conference Call Meeting(s)

- Upon the Association receiving notice from a Direct Clearer encountering a Direct Clearer Incident, it will advise the AFT representatives of each Direct Clearer and such other Persons or entities considered appropriate.  Emergency conference call meetings will be arranged as deemed necessary by the Association in consultation with the AFT representatives.

- During each emergency conference call meeting or as otherwise requested by the Association, the Direct Clearer encountering a Direct Clearer Incident must report on the following information:

<!-- page 26 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

- a. the nature of the Direct Clearer Incident, anticipated recovery time, what systems or processes are affected, and suggested schedule of update for communication; and

- b. if possible, specific details on the cause of the Direct Clearer Incident (e.g., hardware, software, procedural or personnel), what additional Payment Items (if any) are affected, the customer impact (if any), and a summary of the procedures that are being conducted to resolve the Direct Clearer Incident.

#### CSN Incident

- A “CSN Incident” will be declared if the CSN is not operational for all Direct Clearers (in any situation other than a Force Majeure Situation).

CSN Incident Emergency Conference Call Meeting(s)

- Upon the Association discovering or receiving notice of a potential CSN Incident, it will advise the AFT representatives of each Direct Clearer and such other persons or entities considered appropriate.  The Association, in consultation with the AFT representatives of each Direct Clearer, will determine the nature and extent of the incident and arrange conference call meetings as deemed necessary.

Responsibilities of Direct Clearers during a CSN Incident

- In the event the CSN is not operational for Direct Clearers, Direct Clearers must give notice to the Association within 15 minutes of becoming aware unless the Association originally identified the CSN Incident.

Responsibilities of the Association during a CSN Incident

- In the event of a CSN Incident, the Association will report on the CSN Incident during each emergency conference call meeting.  This report will include, at a minimum, the following information:

- a. the nature of the CSN Incident, anticipated recovery time, what systems or processes are affected, likely time for resolution of the CSN problem and suggested schedule of update for communication; and

- b. if possible, specific details of the cause of the CSN Incident (e.g., hardware, software, procedural or personnel), what additional Payment Items (if any) are affected, and a summary of the procedures that are being conducted to resolve the CSN Incident.

#### Responsibilities of Direct Clearers Relating to Exchange of ISO AFT Files

- In the event of a CSN Incident, Direct Clearers must delay pre-scheduled transmissions of ISO AFT Files to each Direct Clearer until such time that the network becomes operational.

<!-- page 27 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

#### Responsibilities of Indirect Clearers Relating to Exchange of ISO AFT Files

- Where an Indirect Clearer with one or more Serviceability Code “0” Branches experiences an interruption in services and cannot make funds available to the Creditor’s account in accordance with section 12, it must immediately give notice to the Association by contacting the Payment Operations Centre (see Appendix III of this Rule).

#### Disaster Recovery Site

- Each Direct Clearer must have, and maintain, two separate and distinct sites (primary site and disaster recovery site) connected to the CSN at all times, for the transmission of ISO AFT Files.

- Each Direct Clearer must test its disaster recovery site at least once per calendar year.  The tests will be coordinated by the Association on pre-determined dates.

- The Originating Direct Clearer is prepared to recreate and resubmit an ISO AFT File upon request from a Processing Direct Clearer, provided that such a request is made within 3 Business Days of the ISO AFT File Exchange.

#### Incident Reports

- Each Direct Clearer that is required to report on a Direct Clearer Incident in accordance with this Rule must complete and submit an ACSS/USBE Post Incident Report Form to the Association as soon as possible and no later than 10 Business Days of encountering a Direct Clearer Incident.

### PART VII – IDENTIFICATION MODIFICATION ADVICE PROCEDURES

#### Identification Modification Advice

- This Part outlines procedures for a Participating Member to issue an Identification Modification Advice (IMA) to a Payment Originator via the Originating Participating Member, using an automated method.

- a. The procedures outlined below are applicable to all changes to payment routing information affecting Canadian and U.S. dollar accounts.  IMA transactions are zero-dollar transactions.

- b. The procedures outlined are applicable to ISO IMA transactions as defined in the ISO AFT Usage Guidelines, Part E.

#### Participants

- a. Each Participating Member must receive IMA transactions.

<!-- page 28 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

- b. A Participating Member that elects to use an IMA to notify other Participating Member of changes to payment routing information must register with the Association as an IMA participant, in accordance with section 66.

Registration and Notification of IMA Participation

- a. Prior to delivering IMAs, a Participating Member must register with the Association at least 180 calendar days in advance of the implementation date. The registration must include the following information:

   - i. the expected implementation date of the IMA issuance, and

   - ii. the delivery frequency.

- b. The Association will notify other participants that the Participating Member is prepared, as of its implementation date, to deliver IMA Files subject to subsection (c).  The Association will notify Participating Members of all new registrations, including implementation dates, and the delivery frequency.

- c. IMA participants must Exchange and successfully process test files with a minimum of two other participants prior to initial Exchange of production files.

IMA Cessation and Reissuance

- a. In the event that an IMA participant intends to no longer issue IMAs, it must provide the Association notice of cessation as soon as practicable.

- b. A Direct Clearer must notify the Association in the event that it elects to resume issuing IMAs after having provided notice of cessation in accordance with subsection (a), above. The notice must include the following information:

   - i. the expected implementation date of the reissuance of IMAs,

   - ii. the delivery frequency, and

   - iii. whether testing will be required prior to implementation and the number of testing partners involved.

- c. The Association will notify other participants that the Direct Clearer is prepared to reissue IMAs, including implementation dates, and the delivery frequency.

Obligation of the Participating Member Originating an IMA and Inaccurate IMAs

- a. The Participating Member originating an IMA is responsible for the accuracy of the IMA.

<!-- page 29 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

- b. A Summary of IMA Transactions Delivered form must be provided by the Participating Member originating the IMA.

- c. The Participating Member originating the IMA is responsible for every IMA that it delivers and is liable for the indemnification of the Association and its Members for any direct loss, costs or damages, incurred by them as a result of an IMA that it has delivered, except where such loss, costs or damages resulted from an error by the Participating Member processing the IMA.

- d. A Payment Item that is misdirected as a result of an inaccurate IMA, may be treated as an Item in Dispute and dealt with in accordance with Rule A6.

- e. The Participating Member originating the IMA must ensure that IMAs for Canadian and US dollar accounts are delivered in separate IMA messages.

Obligation of the Participating Member Processing an IMA and Rejected Files and Transactions

- The Data Centre of the Participating Member processing an IMA must edit each IMA message received and, if unacceptable give notice to the Participating Member originating the IMA message that the IMA message is unacceptable, within 3 Business Days after receipt, along with the reason for rejection.

- Where an IMA transaction is rejected, the Participating Member processing the IMA   must give notice of rejection to the Participating Member originating the IMA within 5 Business Days after receipt of the original IMA File, along with the reason for rejection.

- In the case of IMAs for Credit Transactions, where the IMA Participating Member forwards an IMA to a Payment Originator, the IMA Processing Participating Member must ensure the Payment Originator has been made aware of the importance of accepting and acting upon the IMA in relation to Credit Transactions similar to the importance of accepting and acting upon an IMA in relation to Debit Transactions as set out in Rule H1.

#### IMA Message Identification Numbers

- Each IMA message delivered by the Participating Member originating the IMA to the Participating Member processing the IMA must bear a Message Identification Number unique to that processing Participating Member. That Message Identification Number cannot be repeated within a 12 month period. Each new Message Identification Number must be numbered sequentially (i.e., [previous Message Identification Number]+1). If the IMA Message Identification Number does not conform to the ISO AFT Usage Guidelines, the IMA message must be rejected.

<!-- page 30 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

#### Forwarding of IMAs

- The Participating Member processing the IMA must forward the IMA to the Payment Originator within 7 Business Days of receipt of the IMA from the Participating Member originating the IMA.

#### Record Retention

- The Participating Member originating the IMA must have the ability to recreate the IMA message, for a period of 7 Business Days after delivery.

#### Tracing Facilities

- Each Direct Clearer must maintain adequate tracing facilities to ensure that all Participating Members originating IMAs and all Participating Members processing IMAs are able to trace IMAs for a period of 2 years.  Traces of IMAs may not be initiated to determine whether an IMA has been acted upon.

<!-- page 31 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### APPENDIX I: ISO AFT SAMPLE EXCHANGE PARTICIPATION NOTIFICATION FORM

Name of Financial Institution: Institution Number:

This is to provide notice that the Financial Institution(s) named above hereby gives notice to the Association of its intent to commence Exchange of ISO AFT Files with Exchange Partner(s) named below.

|Name of Exchange Partner:|Institution Number:|
|---|---|
|Approximate Implementation Date:|Exchange Point:|
|Name of Exchange Partner:|Institution Number:|
|Approximate Implementation Date:|Exchange Point:|
|Name of Exchange Partner:|Institution Number:|
|Approximate Implementation Date:|Exchange Point:|

Registration Form Completed by:

|Name:|Phone:<br>Email:|
|---|---|

Date:

Please return this form to:

Canadian Payments Association Suite 800, 350 Albert Street, Ottawa, K1R 1A4 –Tel: (613) 238-4173 Email: POC@payments.ca

<!-- page 32 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### APPENDIX II: SAMPLE REMITTANCE INFORMATION REMOVAL NOTIFICATION FORM

 CAD  USD

|TO:|FROM:|
|---|---|
|NAME OF PREVIOUS/NEXT AGENT|AGENT|
|CONTACT NAME:|CONTACT NAME:|
|TELEPHONE:|TELEPHONE:|
|FAX:|FAX:|
|EMAIL:|EMAIL:|

This section to be completed from information supplied in the original transaction:

|PAYMENT ORIGINATOR NAME OR ORGANIZATION<br>IDENTIFICATION #:|AMOUNT:|
|---|---|
|GROUP MESSAGE NAME AND IDENTIFICATION NUMBER:|INTERBANK SETTLEMENT DATE:|
|END TO END IDENTIFICATION #:|DEBTOR AGENT ID:|
|TRANSACTION IDENTIFICATION #:|ACCOUNT #:|
|NAME OF DEBTOR/CREDITOR||
|FIELD CONTENT REMOVED FROM:|REASON FOR REMOVAL:|
|COMMENTS:||

COMPLETED BY: DATE:

<!-- page 33 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### APPENDIX III: ISO AFT SAMPLE TRACE REQUEST FORM

 CAD  USD

|TO:|FROM:|
|---|---|
|NAME OF INSTRUCTING AGENT|NAME OF INSTRUCTED AGENT|
|FAX:|CONTACT:|
||TELEPHONE:|
||FAX:|
||EMAIL:|

This section to be completed from information supplied by the originator:

|DEBTOR NAME OR ORGANIZATION IDENTIFICATION<br>NUMBER:|AMOUNT:|
|---|---|
|GROUP MESSAGE NAME AND IDENTIFICATION NUMBER:|INTERBANK SETTLEMENT DATE:|
|END TO END IDENTIFICATION #:|DEBTOR AGENT ID:|
|TRANSACTION IDENTIFICATION #:|ACCOUNT #:|
|NAME OF DEBTOR/CREDITOR||
|This section to be completed by processing direct clearer:|POSTING DATE:|
|COMMENTS:||
|SIGNATURE:|DATE COMPLETED:|

<!-- page 34 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### APPENDIX IV: ISO AFT SAMPLE REIMBURSEMENT CLAIM REQUEST FORM

 CAD  USD

|TO:|FROM:|
|---|---|
|NAME OF INSTRUCTING AGENT||
|ADDRESS:|ADDRESS:|
|CITY:|CITY:|
|POSTAL CODE:|POSTAL CODE:|
|EMAIL:|EMAIL:|
|TEL. NO.:|TEL. NO.:|
|FAX. NO.:|FAX. NO.:|
|SIGNATURE:|SIGNATURE:|

Transaction Details

|DEBTOR NAME:|DEBTOR ACCOUNT NUMBER:|
|---|---|
|RETURNED TRANSACTION IDENTIFICATION NUMBER:|ORIGINAL<br>INTERBANK<br>SETTLEMENT<br>DATE:|
|MESSAGE CREATION DATE AND TIME:|RETURN<br>INTERBANK<br>SETTLEMENT<br>DATE:|
|ORIGINAL END TO END IDENTIFICATION NUMBER:|RETURN REASON CODE:|
||AMOUNT:|
|DEBTOR AGENT IDENTIFICATION NUMBER:||
|REQUEST FORM COMPLETED BY:|DATE COMPLETED:|

Please provide signed claim form or, where not available, reimburse the amount of the claim to:

|ATTENTION:||
|---|---|
|ADDRESS:||
|CITY:|PROVINCE:|
|POSTAL CODE:|FAX. NO.:|
|SIGNATURE:|DATE COMPLETED:|

<!-- page 35 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### APPENDIX V: SUMMARY OF ISO AFT DATA DELIVERED

|To:|From:|||
|---|---|---|---|
|Direct Clearer B<br>Processing Direct C<br>Data Centre Locatio|learer<br>n,99999<br>Direct Clearer A<br>Originating Dire<br>Data Centre Lo|<br>ct Clearer<br>cation,99999||
|PAYMENT DETAIL|DEBIT|CREDIT||
|Date:|Number<br>of<br>Transactions<br>(Due to Amount)|Number<br>Transactions|(Due<br>From<br>Amount)|
|Message Name Ide<br>Message Creation D|ntification: Pacs.008.001.04<br>ate and Time: YYYY-MM-DDThh:mm:ss.sss|||
|June 23||99,999,999|$999,999,999.99|
|June 24||99,999,999|$999,999,999.99|
|…<br>Subtotals||99,999,999|$999,999,999.99|
|Message Name Ide<br>Message Creation D|ntification: Pacs.003.001.04<br>ate and Time: YYYY-MM-DDThh:mm:ss.sss|||
|June 23|99,999,999<br>$999,999,999.99|||
|June 34|99,999,999<br>$999,999,999.99|||
|…<br>Subtotals|99,999,999<br>$999,999,999.99|||
|Message Name Ide<br>Message Creation D|ntification: Pacs.007.001.04<br>ate and Time: YYYY-MM-DDThh:mm:ss.sss|||
|June 23|99,999,999<br>$999,999,999.99|||
|June 34|99,999,999<br>$999,999,999.99|99,999,999|$999,999,999.99|
|…<br>Subtotals|99,999,999<br>$999,999,999.99|99,999,999|$999,999,999.99|

<!-- page 36 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### APPENDIX V: SUMMARY OF ISO AFT DATA DELIVERED (CONTINUED)

|To:<br>Direct Clearer B<br>Processing Direct Cl<br>Data Centre Location|earer<br> ,99999|From:<br>Direct Clearer<br>Originating Dir<br>Data Centre Lo|A<br>ect Clearer<br>cation,99999||
|---|---|---|---|---|
|PAYMENT DETAIL||DEBIT|CREDIT||
|Date:|Number<br>of<br>Transactions|(Due to Amount)|Number<br>Transactions|(Due<br>From<br>Amount)|
|Message Name Iden<br>Message Creation D|tification: Pacs.004.0<br>ate and Time: YYYY-M|01.04<br>M-DDThh:mm:ss.sss|||
|June 23|99,999,999|$999,999,999.99|99,999,999|$999,999,999.99|
|June 34|99,999,999|$999,999,999.99|||
|…<br>Subtotals|99,999,999|$999,999,999.99|99,999,999|$999,999,999.99|
|Totals|99,999,999|$999,999,999.99|99,999,999|$999,999,999.99|
|Total<br>Rejects<br>&<br>Returns|99,999,999|$999,999,999.99|99,999,999|$999,999,999.99|

<!-- page 37 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### APPENDIX VI: PAYMENT OPERATIONS CENTRE CONTACT INFORMATION

<u>Hours of Availability</u> Payment Operations By phone or email from Sunday at 21:30 hours to Friday at Centre – 21:30 hours ET. (On hours support) Payment Operations Monitored voicemail only from Friday at 21:30 hours to Sunday Centre – at 21:30 hours ET. (Off hours support) <u>Telephone Number</u> 1-800-263-8863 <u>Email Address</u> POC@payments.ca

<!-- page 38 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### APPENDIX VII: PROCEDURES FOR THE MAINTENANCE OF AFT TRANSACTION CODES

Introduction

- This Appendix outlines procedures that are required to add and modify Transaction Codes and Return Reason Codes in Standard 007.

Annual Process for Updates to Transaction Codes

- The addition or modification to a Transaction Code or Return Reason Code by all Direct Clearers and Public Services and Procurement Canada (PSPC) must occur once per calendar year as described in sections 3 and 4, subject to the evaluation of any ad-hoc requests as described in section 5 of this Appendix.

- Requests for adding or modifying a Transaction Code or Return Reason Code must be submitted to the Association by a Direct Clearer or PSPC no later than the first Business Day of January for implementation on the first Business Day of July of the same year using the “AFT Transaction Code Application Form”.

- Where no requests for the addition or modification to a Transaction Code or a Return Reason Code are made by any Direct Clearer or PSPC by the January deadline, a request may be submitted to the Association no later than the first Business Day of April for the implementation on the first Business Day of October of the same year.

- All requests received outside of the submission deadlines must be evaluated by the E- Payments Working Group on the basis of potential volume of transactions, potential percentage of total transactions exchanged bearing the modified or additional Transaction Code, applicability of the modified or additional Transaction Code to a broad cross-section of Debtor/Creditor, and other issues related to the benefit of the modified or additional Transaction Code as may be identified by the applicant.

Requests for new Transaction Codes for financial transactions that are restricted to a limited range of Creditors or Debtors may not be considered.  Where a Transaction Code is deemed previously allocated at a generic level, the request for a new Transaction Code must be denied with the recommendation that appropriate descriptive fields, such as originator long name, Debtor Name and sundry information, be utilized instead.

#### Notification of Approved Codes

- Upon approval by the Board, Direct Clearers must be notified of the additions or modifications of AFT Transaction Codes and their effective dates.

<!-- page 39 -->

RULE F4 – RULES APPLICABLE TO AUTOMATED FUNDS TRANSFER (AFT) TRANSACTIONS EXCHANGED USING ISO 20022 MESSAGES

### PROCEDURES FOR THE MAINTENANCE OF AFT TRANSACTION AND RETURN CODES

Please return to: Canadian Payments Association Payment Operations Centre Tel: 1-800-263-8863 POC@payments.ca
