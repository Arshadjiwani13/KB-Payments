---
document_id: g02-014
title: Pay.UK — Faster Payments System Principles v11 (Jan 2026)
group: G02
group_title: Faster & Real-Time Payments
also_in:
- G11
source: Pay.UK
regulator: PAYUK
jurisdiction: GB
doc_type: overview
tier: 1A
status: in-force
effective_date: 2026-01
licence: public
source_url: https://www.wearepay.uk/wp-content/uploads/2026/02/Pay.UK-Faster-Payments-System-Principles-v-11-Jan-2026.pdf
format: pdf
page_count: 35
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 77b1a5fe0b81a5751306e245a47f545c1a8b1eb4a86bc264b332493bcb2d5d56
converter: pymupdf4llm/2.0
tags:
- g02
- gb
- overview
- payuk
- settlement
---

# Pay.UK — Faster Payments System Principles v11 (Jan 2026)

> **Publisher:** Pay.UK · **Jurisdiction:** GB · **Type:** overview · **Tier:** 1A · **Status:** in-force · **Date:** 2026-01  
> **Source:** <https://www.wearepay.uk/wp-content/uploads/2026/02/Pay.UK-Faster-Payments-System-Principles-v-11-Jan-2026.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 35 · **Original:** [g02-014-payuk-faster-payments-system-principles-v11-jan-2026.pdf](../originals/g02-014-payuk-faster-payments-system-principles-v11-jan-2026.pdf)  
> Pay.UK guide to FPS access models, processing, settlement at BoE and rule compliance; wearepay.uk returns 403 (Akamai) to scripts — URL confirmed via search

---

<!-- page 1 -->

# FASTER PAYMENTS SYSTEM PRINCIPLES

FPS information guide January  2026 – V11

<!-- page 2 -->

## Contents

|1|Doc|umentation Information|3|
|---|---|---|---|
||1.1|Version history|3|
||1.2|Document reviewers|3|
||1.3|Copyright statement|3|
||1.4|Disclaimer|4|
|2|Intr|oduction and Background|5|
|3|Wha|t is the Faster Payment System?|6|
|4|Acce|ss Options|7|
||4.1|Directly Connected Settling Participant (DCSP)|7|
||4.2|Directly Connecting Non-Settling Participant (DCNSP)|8|
||4.3|Indirect Agency|9|
|5|Pay|ment Types|10|
||5.1|Single Immediate Payment (SIPs)|10|
||5.2|Standing Order Payments (SOPs)|11|
||5.3|Forward Dated Payments (FDPs)|11|
||5.4|Return Payments|12|
||5.5|Scheme Returns Payments|12|
||5.6|Direct Corporate Access (DCA)|12|
|6|Sett|lement|13|
|7|Pub|lic Key Infrastructure (PKI)|14|
|©Pa|y.UK|Classification: Public<br>Version 11 | January 2026<br>2026|1|

<!-- page 3 -->

|8|Extended Industry Sort Code Directory (EISCD)|15|
|---|---|---|
|9|Required Elements|16|
|10|Additional Products and Services|25|
||10.1 Direct Corporate Access (DCA)|25|
||10.2 File Input Module (FIM)|25|
||10.3 Confirmation of Payee (CoP)|26|
||10.4 Reimbursement Claims Management System (RCMS)|27|
||10.5 Request to Pay (RtP)|28|
|11|FPS Direct Participant On-boarding Process|29|
|12|Fee Structure|31|
||12.1 Infrastructure Costs|32|
||12.2 Pay.UK Service Management Fee|33|
||12.3 Legal 33||
||12.4 Off-boarding|33|

<!-- page 4 -->

### 1 Documentation Information

#### 1.1 Version history

|**Version**|**Date**|**Description**|
|---|---|---|
|7.1|10/12/2020|Doc rewritten|
|7.2|22/01/2021|Updated 2021 pricing|
|7.3|01/10/2021|Updated Pay.UK Service Management Fee|
|7.4|07/03/2022|Amended wording of sections 4&5|
|7.5|11/04/2022|Gateway & technical aggregator options added to section 4.1|
|7.6|30/01/2023|Update to pricing and inclusion of Cloud Assurance requirements|
|7.7|24/08/2023|Update to DCNSP criteria to clarify the requirement to be an FCA<br>approved PSP.|
|8.0|24/042024|Update to pricing and rebrand of document to current Pay.UK branding.<br>Change of Service to System.|
|9.0|13/01/2025|Update to include 2025 fees|
|10.0|27/03/2025|Update of Payments Originated Overseas definition.|
|10.1|08/05/2025|BofE Access to Payments for Non-Bank PSPs - link to guidance updated|
|11|02/01/2026|Update to include 2026 fees|

|1.2<br>Document reviewers|
|---|

|**Version**|**Date**|**Stakeholder**|**Action**|
|---|---|---|---|
|10.0|27/03/2025|Pay.UK Chief Operating Office|P, A|

_Action: P – Producer; C – Contributor; R – Reviewer; A - Authoriser; I - Information only_

#### 1.3 Copyright statement

© Copyright in this document lies with Pay.UK Limited. All rights reserved.

The copyright in this document is owned by Pay.UK Limited. All material, concepts and ideas detailed in this document are confidential to Pay.UK. This document shall not be used, disclosed or copied in whole or in part for any purposes unless specifically approved by Pay.UK.

<!-- page 5 -->

#### 1.4 Disclaimer

This is not a formal controlling specification for Faster Payments. Where there is a discrepancy between these System Principles and any of the formal Faster Payments controlling specifications (particularly the Faster Payment Scheme Procedures, Functional Specification & Rules), the controlling specifications take precedence.

Pay.UK owns the trademark to “Faster Payments” and allows Participants to use it, provided the Scheme Procedures & Rules are adhered to.

<!-- page 6 -->

### 2 Introduction and Background

This document is a guide for Payment Service Providers (PSPs) that are interested in offering Faster Payments to their customers. It describes participation in the Faster Payments System (FPS), types of payments supported, required elements for all types of payments, features specific to each type of payment and the costs associated with becoming a Direct Participant<sup>1</sup> of Faster Payments.

Obligations defined in this document apply equally to Directly Connected Settling Participants (DCSPs), Directly Connected Non-Settling Participants (DCNSPs) and Indirect Agencies, unless otherwise explicitly stated.

The On-boarding end-to-end process is expected to take between 9 and 12 months. The On-boarding process is broken down into the following phases:

- Discovery

- Definition and Planning

- Documentation and Approvals

   - Procedure, Design, Build and Certification

   - Bank of England Set-up

- Pre-Go Live

- Go Live

Some of the phases may run in parallel and the actual sequence of the activities will be finalised during the Definition and Planning phase.

For further information about Faster Payments, please contact Access@wearepay.uk or visit  Faster <u>Payment System - Pay.UK (wearepay.uk)</u>

> 1 The term ‘Direct Participant’ is a reference to and encompasses Directly Connected Settling Participants (DCSPs) and Directly Connected Non-Settling Participants (DCNSPs) unless otherwise explicitly stated.

<!-- page 7 -->

### 3 What is the Faster Payment System?

The Faster Payments System (FPS) is the UK’s 24*7 Real Time Payment System and is one of the most advanced systems of its type in the world. Launched in 2008, FPS enables anyone with a UK bank account to send money to (almost) any other UK account, enabling customers to transfer money, and pay a bill, a business or another person almost instantaneously, 24 hours a day, seven days a week.

<!-- page 8 -->

### 4 Access Options

There are a number of ways to connect to Faster Payments either Directly or Indirectly.

Whilst there is no fee to join FPS itself, a Direct Participant (DCSP or DCNSP) must commit to paying the fees charged by our supplier to support the technical implementation, testing and on-going connectivity with the FPS Central Infrastructure (FPS CI) as well as any fees for Off-boarding.

#### 4.1 Directly Connected Settling Participant (DCSP)

DCSPs are Payment Service Providers (PSPs) which connect directly to the FPS CI. A key requirement is that the PSP has Reserve / Settlement Account(s) at the Bank of England to facilitate the settlement of Faster Payments.

To become a DCSP you will be required to:

- Be an Authorised PSP under the Payment Services Regulations (PSRs) (2017), as updated from time to time*;

- Have access to Sterling settlement facilities at the Bank of England;

- Be able to comply with the technical and operational requirements of FPS (either by building a gateway to connect to the FPS Central infrastructure or using a third party technical aggregator)

- Have, or be eligible to hold, at least one unique Sort Code;

- Comply with FPS Rules, assurance and attestation requirements.

- Commit to pay any legal costs incurred by Pay.UK with regard to your participation;

- Validly execute and remain party to all Pay.UK legal agreements; and

- Provide a legal opinion confirming that the FPS Scheme agreements and legal frameworks are legally binding and enforceable on you (applicable for overseas entities only).

* Please note for Non-bank PSP’s this may require additional regulatory engagement with the FCA to determine eligibility for settlement facilities at the Bank of England. For more information please visit <u>Access to UK payment systems for non-bank payment service providers | Bank of England</u>

<!-- page 9 -->

#### 4.2 Directly Connecting Non-Settling Participant (DCNSP)

A DCNSP connects directly to the FPS CI but is sponsored by a DCSP who authorises all Faster Payment debits and credits to and from the DCNSP in near real time. The sponsoring DCSP also manages settlement for the DCNSP.

To become a DCNSP in Faster Payments the DCNSP will require:

- To join and be sponsored by a DCSP offering sponsorship services.

   - The sponsoring DCSP provides a real-time authorisation on the DCNSP’s availability of funds in order to complete the requested payment. The sponsoring DCSP also receives a real-time authorisation before the acceptance of any credit destined for the DCNSP.

   - The sponsoring DCSP will manage Bank of England settlement on behalf of the DCNSP.

- Comply with the same obligations for sending and receiving payments as DCSPs (excluding the requirement for settlement facilities at the Bank of England)<sup>2</sup>

> 2 These obligations are listed under section 4.1 and include the requirement to be an authorised PSP under the Payment Services Regulations (PSRs) (2017), as updated from time to time.

<!-- page 10 -->

#### 4.3 Indirect Agency

An Indirect Agency is not directly connected to the FPS CI. An Indirect Agency sends and receives payments via a DCSP or DCNSP on its behalf or on behalf of its customers.

Listed below are a number of considerations associated with sending and / or receiving Faster Payments as an Indirect Agency.

- Should direct connectivity to the FPS CI not be preferential or commercially viable, Faster Payments can be sent and / or received via a DCSP that offers Indirect Agency services.

- The connectivity, channel, and user interface that the sponsoring DCSP offers for sending and receiving Faster Payments is competitive.

- DCSPs are responsible for maintaining the Extended Industry Sort Code Directory (EISCD) entries for Indirect Agencies, including those for Indirect Agencies sponsored by a DCNSP.

<!-- page 11 -->

### 5 Payment Types

FPS encompasses several types of payment:

#### 5.1 Single Immediate Payment (SIPs)

Single Immediate Payments (SIPs) are a synchronous payment method which is used for ‘attended’ payments initiated by customers using channels such as internet, mobile, telephone banking or open banking, where the customer wants the payment to be effected immediately. The paying customer must be advised of the fate of the payment in near-real-time, at the time of payment submission.

|**Feature of Payment Type**|**Detail**|
|---|---|
|Confirmation of Payment|The Receiving Participant will provide confirmation (via the FPS CI)<br>within seconds to the Sending Participant that the payment has been<br>received and whether it has been successfully executed or not.|
||Where the Paying Customer is ‘in attendance’ (e.g. making a SIP via<br>internet or mobile banking), the Sending Participant will advise them of<br>the payment’s fate within 15 seconds. See ‘Availability of funds to the|
||Beneficiary’<br>on<br>page<br>14.|
||Where one or two DCNSPs are included in the processing of a SIP, the<br>maximum time for confirmation of payment to the Paying Customer is<br>unchanged.|
||For fraud management or money laundering detection purposes, a<br>small percentage of such payments may be held pending investigation<br>by the Sending or Receiving Participant, prior to submission to the FPS<br>CI (or rejection back to the customer). Sending Participants will make<br>information available to their customers as above, indicating that the<br>payment has not yet been made.|
|Payment Re-Tries|The Paying Customer must ensure that funds are available for the<br>payment before it is made, or have made alternative arrangements with<br>its PSP (e.g. overdraft facility). Participants may allow SIPs to be subject<br>to their re-try processes to give the Paying Customer the opportunity to<br>pay in sufficient funds. How this is executed is competitive.|
|Time when Payment is<br>made|A Sending Participant may submit a SIP at any time, 24/7. This includes<br>weekends and Bank Holidays.|

<!-- page 12 -->

#### 5.2 Standing Order Payments (SOPs)

Standing Order Payments (SOPs) are an Asynchronous payment method which allows for regular automated payments of a specified amount to a named beneficiary to be made. SOPs are not submitted to the FPS CI until the date on which the payment is to be made.

|**Feature of Payment Type**|**Detail**|
|---|---|
|Cancellation|A Sending Participant may cancel a SOP on request from the Paying<br>Customer before the payment is sent to the FPS CI. This is competitive.|
|Date of Execution|SOPs can only be executed on weekdays, excluding Public Holidays in<br>England and Wales. If the payment date falls on a weekend or Public<br>Holiday, it is held back by the sending PSP until the next working day.|
|Payment Re-Tries|In the event that the Paying Customer has insufficient funds when the<br>Sending Participant initially processes its SOP run, the Sending<br>Participant will re-try the SOP later in the day (as required by the<br>Financial Conduct Authority (FCA)) to give the Paying Customer the<br>opportunity to pay in sufficient funds.|
|Time when Payment is<br>made|Sending Participants are required to process at least 90% of their SOPs<br>between midnight and 06:00. Customers should anticipate receiving<br>funds by the start of the working day, except where the Sending<br>Participant cannot send due to a lack of funds, in which case the re-try<br>process applies.|

#### 5.3 Forward Dated Payments (FDPs)

Forward Dated Payments (FDPs) are an Asynchronous payment method which allows for one-off payments set up by a customer for execution at a later time, often when the customer is not in attendance. FDPs are not submitted to the FPS CI until the date on which the payment is to be made.

|**Feature of Payment Type**|**Detail**|
|---|---|
|Batch Input|Batch input is available within many business e-banking packages and<br>Sending Participants may extend this to FDPs. This is a competitive<br>matter for Sending Participants.|
|Cancellation|A Sending Participant may cancel an FDP on request from the Paying<br>Customer before the payment is sent to the FPS CI. This is competitive.|

<!-- page 13 -->

|Forward Dating Limits|The ability and the maximum allowed date and / or time of execution<br>that can be specified is competitive. The payment is not submitted to<br>the FPS CI until the time at which the payment is to be made. The FPS<br>CI does not offer payment warehousing.|
|---|---|
|Payment Re-tries|In the event that the Paying Customer has insufficient funds when the<br>Sending Participant initially processes its FDP run, the Sending<br>Participant will re-try the FDP later in the day (as required by the<br>Financial Conduct Authority (FCA)) to give the Paying Customer the<br>opportunity to pay in covering funds.|
|Time when Payment is<br>made|It is competitive as to what time(s) Sending Participants submit FDPs to<br>the FPS CI. However, if a Sending Participant is a SOP submitter the<br>expectation is that FDPs are sent following the completion of the SOP<br>run.|

#### 5.4 Return Payments

Return Payments are funds that were initially accepted but, following acceptance, it is not possible to make the funds available to the Beneficiary Customer e.g. the payment is found to have been made fraudulently, or has failed Anti-Money Laundering (AML) checks, and the funds should be returned. A ‘Return Payment’ may then be sent to return the funds - this is a new payment that references the original payment, and where possible should be sent via FPS.

Return Payments must only be sent within 1-3 working days of the original payment, depending on the response sent by the Direct Participant Receiver to that payment.

#### 5.5 Scheme Returns Payments

Scheme Return Payments can only be sent by the FPS CI. These payments are sent to return funds for asynchronous payments (FDP, SOP or DCA) that a DCSP or DCNSP has received but rejected.

#### 5.6 Direct Corporate Access (DCA)

Direct Corporate Access (DCA) payments are those initiated in files sent to the FPS CI using Secure-IP (the FPS variant of Bacstel-IP) and the DCA Module at Vocalink. Further information on DCA can be found on page 24.

<!-- page 14 -->

### 6 Settlement

FPS is a Financial Market Infrastructure (FMI) that exchanges payments in real-time 24*7, with Deferred Net Settlement (DNS) normally performed three times daily (banking days) by way of Central Bank funds with the Bank of England. This requires each DCSP to hold a Reserve / Settlement Account(s) with the Bank of England, which is used to perform settlement.

Each DCSP is responsible for setting its own Net Sender Cap (NSC). The NSC acts as a control mechanism to limit the credit exposure each Participant brings to the system. The NSC should be set at a level that more than covers the anticipated maximum intra-cycle debit position for that Participant, recognising that the flow of funds in and out of each Participant may vary during each settlement cycle.

In order to eliminate settlement risk (in accordance with CPMI-IOSCO Principles), each DCSP is also required to hold a cash sum equal to the value of the NSC in a separate Pre-Funded Account (PFA) .

For example, if Participant A has a £50m NSC for its Faster Payments obligation, it will need to hold a minimum of £50m in cash on its PFA as well as having the funds available within the Settlement Account. In normal operation, the PFA will remain untouched, as after each Settlement Cycle, the Participant should settle any obligations by using their Reserves/Settlement Account.

This Pre-Funded Settlement Model ensures that, should any Participant encounter difficulties meeting its settlement obligations, Pay.UK can instruct the Bank of England to use the cash held on that Participant’s PFA to complete settlement whilst ensuring no other Participant is impacted.

In that circumstance, Pay.UK would reduce the Participant’s NSC before the Bank of England debit the PFA to reflect the debit amount, only increasing the NSC if the Participant replenishes their PFA with additional cash.

This means that each DCSP is responsible for its own settlement obligations whilst protecting all other Participants as well as ensuring the underlying Faster Payments and associated settlement of those payments can be met.

Further information on Bank of England Settlement is available on its website.

<!-- page 15 -->

### 7 Public Key Infrastructure (PKI)

Public key cryptography enables users to securely communicate on a public network and reliably verify the identity of a user via digital signatures.

PKI is a system for the creation, storage, and distribution of digital signatures which are used to verify that a particular public key belongs to a certain entity. The PKI creates digital certificates which map public keys to entities, securely stores these certificates in a central repository and revokes them if needed.

PKI is used:

- To access the Faster Payments User Interface (FPS UI) to download mandatory reports, such as settlement journals, and undertake ad-hoc enquiries on individual Faster Payments;

- To sign Faster Payments Direct Corporate Access (DCA) and File Input Module (FIM) files;

- Within the Bacstel-IP service to sign files of direct credits and direct debits;

- To control access to the Bacs Payment Services Website (PSW); and

- To control access to other services such as the Current Account Switch Service (CASS).

Pay.UK has set up a wholly owned subsidiary UTSP Limited (trading since May 2017) as one of the leading providers of secure and competitively priced end-to-end PKI solutions to banking and financial institutions in the UK wishing to join Pay.UK schemes (such as Faster Payments and Bacs).

Should you need any further information on services offered by UTSP, please email <u>UTSP@wearepay.uk.</u>

<!-- page 16 -->

### 8 Extended Industry Sort Code Directory (EISCD)

It is mandatory that Participants ensure that sorting code reference data held on their payment related databases and applications is updated with fresh sorting code data on a weekly basis from the most recent EISCD.

<!-- page 17 -->

### 9 Required Elements

Required elements of FPS that are common to all payment types and delivery mechanisms are detailed below.

|**Feature of**|**Requirements of Participants**|
|---|---|
|**Proposition**|**Direct**<br>**Indirect**|
|Account<br>Availability<br>– Send &<br>Receive|Participants are obliged to be able to send and receive FPS for all money transfer<br>accounts. This includes, but is not limited to:<br>All accounts normally used for making and receiving payments, such as current<br>accounts;<br>Savings Accounts<br>Mortgage and Loan Accounts where specific Account Rules may apply; and<br>Individual Savings Accounts (ISAs)<br>Third Party Accounts, such as credit card accounts and utilities.|
|Account<br>Statement|Details of the credit must be applied to the account statement. As a minimum, this<br>must include the date of posting; amount; the Remitter’s Name; and any Reference<br>Information provided within tag 120 of the ISO8583 message.|
||The provision of additional information – e.g. End to End Reference (tag 62 of the<br>ISO8583 message); Remittance Information (tag 121 of the ISO8583 message);<br>currency conversion information; delivery method, etc., is competitive.|
||Where additional information relating to the payment is provided, the Receiving<br>Participant must be able to provide it to their customer either proactively or on<br>request.|

<!-- page 18 -->

Availability of For each Faster Payment received, the DCSP / Funds to the DCNSP must respond with one of the following, Beneficiary within a few seconds, as defined in the FPS Procedures and Technical Specifications:

This is competitive and no minimum FPS availability service level shall apply.

- Unqualified Acceptance (UA);

- Qualified Acceptance (QA), with a Qualifier Code; or

- Rejection with a Rejection Code.

UA indicates that funds will be available to the Beneficiary Customer in Near Real Time but, when necessary, the funds could take longer to be applied within the Availability Window. There is a customer expectation that such payments are credited and the funds made available immediately.

QA indicates that although the payment has passed initial error checking (see ‘Error Checking – Receiving Participant’ on page 16), the funds may not be available to the Beneficiary Customer in Near Real Time or within the Availability Window. The FPS allows a number of Qualifier Codes which can specify the timescale that funds will be made available:

- On the same day;

- On the next calendar day;

- On the next working day;

- At an unspecified time and date within Payment Services Directive (PSD) guidelines; and

- After the next working day within PSD guidelines.

There are restrictions as to the proportion of payments that can be given a QA.

<!-- page 19 -->

|Availability|Participants must be available to receive and|The Sponsoring Participant will|
|---|---|---|
|to Receive<br>Payments|respond to all types of payments 24*7 without<br>exception.<br>In the event of an incident affecting normal<br>processing or during planned systems<br>maintenance, stand-in processing should be<br>employed to allow other Participants to continue<br>sending Faster Payments to the stricken party.<br>The afflicted Participant should respond with a<br>QA response.<br>Participants should schedule any planned<br>systems maintenance activity at times where<br>payment volumes are likely to be minimal, to<br>minimise the impact across the industry.<br>Also refer to ‘Availability of funds to the<br>Beneficiary’ on page 14.|<br>provide responses on your<br>behalf.<br>The nature of the interface<br>between DCSPs and Indirect<br>Agencies for receiving payments<br>is competitive. However, where<br>the interface supports a real-time<br>response from the Indirect<br>Agency, the Participant is<br>responsible for ensuring that the<br>payment response time, as<br>perceived by the FPS CI, is within<br>the provisions defined in the FPS<br>Scheme Rules.|
|Bank Error<br>Recover<br>(BER)|If a DCSP or DCNSP sends a large number of<br>payments in error, they may choose to make use<br>of FPS Procedures to send a BER file to the<br>Receiving Participant(s) that received the (BER)<br>payments in error.<br>The DCSP or DCNSP may invoke BER on behalf of<br>an Indirect Agency it sponsors.|The Sponsoring Participant is<br>able to invoke BER on the PSP’s<br>behalf.|
|Beneficiary<br>Account<br>Details|The Sender must quote the Beneficiary’s Sort Cod<br>all payments.|e, Account Number and Name for|
|Cloud Policy<br>and Code of<br>Conduct|Pay.UK operates a controlled environment that se<br>operational disruption by imposing certain obliga<br>policies and rules. These obligations include requi<br>demonstrate appropriate governance and oversig<br>operations that connect to our infrastructure.<br>Pay.UK accepts usage of cloud services in FPS and<br>impact on resilience or systemic risk, subject to co<br>Risk Policy and Cloud Code of Conduct|eks to manage systemic risks from<br>tions upon customers through<br>rements for customers to<br>ht of their own technology and<br>Bacs where there is no negative<br>mpliance with the Pay.UK Cloud|
|Credit<br>Payment<br>Recovery<br>(CPR)|The CPR process may be used to attempt<br>to recover payments sent to the wrong<br>account due to customer error or bank<br>error.<br>Indir<br>or us<br>Reco|ect Agencies may join CPR directly<br>e this service indirectly via their<br>very Sponsoring Participant.|
|Currency|£ Sterling only||

<!-- page 20 -->

|Customer<br>Charges|<br>It is competitive whether a PSP chooses to apply any charge for sending or receiving<br>a payment.|
|---|---|
|Customer<br>Messaging|<br>The Sending Participant should ensure that for Synchronous payments receiving an<br>Unqualified Accept, the message displayed to the sending customer focuses on the<br>principle that the vast majority of payments are available in Near Real Time.<br>Any reference to longer timescales for funds to become available in the message is<br>exceptional.<br>The wording provided to the customer by the Sending Participant is competitive.|
|Delivery<br>Channel<br>Offered to<br>Customers|<br>The delivery channel and any value-added<br>service to send or receive Faster Payments<br>is competitive but is as a minimum<br>telephone and / or online banking.<br>The availability of a delivery channel<br>offered to customers is competitive but it<br>is expected that 24*7 is seen as the norm.<br>Indirect Agencies may be restricted by<br>the Delivery Channel their Sponsoring<br>Participant provides.|
|Error<br>Checking–<br>Sending<br>Participant|<br>The FPS proposition relies on the Sending Customer carefully checking that they<br>have the correct Sort Code and Account Number prior to payment submission.<br>The Confirmation of Payee (CoP) overlay service, with its account name validation<br>step, may be promoted as an improved way of making payments.<br>The level of error checking applied by the Sending Participant before submission to<br>the FPS CI, is competitive.|

<!-- page 21 -->

|Error<br>Checking–<br>Receiving<br>Participant|<br>The level of error checking is not subject to<br>mandatory rules. However, the following<br>guidelines should be applied for the<br>majority of payments.<br>When a Receiving Participant responds<br>with an Unqualified Accept (UA), as a<br>minimum, it is expected to have checked<br>whether:<br>-<br>the ‘Beneficiary Customer Account<br>Number’ (tag 35 of the ISO8583<br>message) quoted in the payment<br>exists and can accept credits at the<br>specified Sort Code (even if the<br>account is not held with the<br>Receiving Participant), or;<br>-<br>a building society roll number (or<br>other identifier of an account at a<br>bank or building society) quoted<br>within the Reference Information,<br>can identify the account and<br>whether the account is able to<br>accept the Faster Payment credit<br>(even if the account is not held<br>with the Receiving Participant,<br>DCNSP or Third-Party Beneficiary),<br>or;<br>-<br>an account reference to identify<br>the true individual customer<br>account (e.g. a credit card number)<br>quoted within the Reference<br>Information (tag 120 of the<br>ISO8583 message) exists and is<br>open.<br>When a Receiving Participant responds<br>with a Qualified Accept (QA) and the<br>‘Beneficiary Customer Account Number’<br>quoted in the payment is held with an<br>Indirect Agency, it is expected to check<br>that it can credit the account of that<br>Indirect Agency in its books.|<br>The Sponsoring Participant will provide<br>responses on behalf of the Indirect<br>Agency.|
|---|---|---|
|Faster<br>Payments<br>Brand|<br> <br>Pay.UK owns the trademark to “Faster Paym<br>provided the Scheme Procedures & Rules ar|ents” and allows PSPs to use it,<br>e adhered to.|

<!-- page 22 -->

|Fate of<br>Payment|Sending Participants must inform their cust<br>receiving a Qualified Accept, Unqualified Ac<br>Receiving Participant.|omer of the status of the payment after<br>cept or Reject response from the|
|---|---|---|
|Fraud|The FPS does not mandate fraud checking;<br>should undertake suitable fraud checks in li<br>you should follow the prevailing legislative<br>Know Your Customer (KYC) process.|both the sending and receiving PSP<br>ne with their own policies. At all times,<br>requirements regarding AML and the|
|Limits –<br>Individual<br>Payment<br>Amount|The FPS CI imposes a limit on the<br>maximum value of an individual payment.<br>Any payment exceeding this limit will be<br>rejected by the FPS CI. The current FPS<br>limit is available on the FPS website.<br>PSPs may set lower transaction limits –<br>this is in the competitive space.|<br>Indirect Agencies may be restricted by<br>the maximum transaction amount their<br>Sponsoring Participant allows.|
|Major<br>Incident Data<br>Exchange<br>Process<br>(MIDEP)|MIDEP will be invoked in the event of a<br>possible data integrity problem within the<br>Central Infrastructure. Participants will be<br>required to submit files to Vocalink for the<br>duration of the incident period to support<br>reconciliation.|The Sponsoring Participant will provide<br>responses on behalf of the Indirect<br>Agency.|

<!-- page 23 -->

<!-- Start of picture text -->
Paying  The Paying Customer must ensure that funds are available for the payment before it<br>Customer  is made, or have made alternative arrangements with its PSP (e.g. overdraft facility).<br>Funds  Sending Participants may allow Faster Payments to be subject to their re-try<br>processes. How this is executed is competitive.<br><!-- End of picture text -->

<!-- page 24 -->

Payment Each payment can include Reference Information for up to 18-characters within tag Information 120 of the ISO8583 message. The provision of additional information, such as the following, is competitive:

- 31-character End to End Reference for Payer Customer within tag 62 of the ISO8583 message;

- 140 characters of Remittance Information within tag 121 of the ISO8583 message.

When included, the Receiving PSP must be able to provide this information to their customer either proactively or on request.

Payment Payments received will appear in funds available totals (e.g. via a balance enquiry at Notification an ATM, online banking, etc.). to It is a competitive–based decision whether to provide additional notification Beneficiary services (e.g. real-time output of payment details, SMS or email notifications, etc.).

Payments A Payment Originating Overseas (also known by its acronym ‘POO’) is a payment Originating originally drawn on an account held outside the UK. Both the sending and receiving Overseas PSP should conduct Sanctions screening in line with their own policy. At all times, PSPs should follow the prevailing legislative requirements regarding AML and KYC. The ‘Originating Credit Institution’ field (tag 42 of the ISO8583 message) must be a BIC (Bank Identifier Code), not a Sort Code. This is the only method whereby the Receiving PSP identifies a payment as being a POO. Failure to correctly populate this field could result in the Receiving Participant being in breach of AML and / or KYC legislation.

<!-- page 25 -->

|Redirections|<br>Where a customer has switched PSP using<br>the Current Account Switch Service<br>(CASS), details of their old and new<br>account will be lodged on a redirection<br>table for a period defined by CASS. The<br>FPS CI refers every Faster Payment to this<br>table, and automatically redirects any<br>payment referencing an old account. Each<br>redirection is advised to the Sending<br>Participant, who is then responsible for<br>updating its customers’ SOP or Bill<br>Payment mandate within the permitted<br>timescale, or in the case of corporate or<br>Agency customers, informing them so that<br>they can update their records. The Scheme<br>will monitor the PSP’s compliance.|<br>The Sponsoring Participant is<br>responsible for providing the<br>notification but the Indirect Agency is<br>responsible for updating their records<br>within the permitted timescale.|
|---|---|---|
|Returns|If, following acceptance, it is not possible to<br>Beneficiary Customer (e.g. the payment is fo<br>has failed an AML check), the funds should b<br>then be sent returning the funds – this is a n<br>payment, and where possible should be sen|make the funds available to the<br>und to have been made fraudulently, or<br>e returned. A ‘Return Payment’ may<br>ew payment that references the original<br>t via FPS.|
|Revocability|<br>A payment cannot be revoked or recalled on|ce it has been sent to the FPS CI.|

2 The regulation has been in force since 26 June 2017 and its full legislative title is ‘The Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017 (MLR 2017)’.

<!-- page 26 -->

### 10 Additional Products and Services

#### 10.1 Direct Corporate Access (DCA)

DCSPs and DCNSPs may sponsor corporates that connect directly to the FPS CI to submit files of Bacs STD18 payments using Secure-IP (the FPS variant of Bacstel-IP) and the DCA module at Vocalink. DCA is not suitable for PSPs to submit payments on behalf of their customers.

#### 10.2 File Input Module (FIM)

FIM is a file-based solution to submit Faster Payments directly to the FPS CI as ISO8583 messages. FIM is a ‘send only’ service and does not support the receipt of Faster Payments.

<!-- page 27 -->

#### 10.3 Confirmation of Payee (CoP)

CoP allows a payer to check that the name (including a personal / business account indicator) they give for a new payee is the same as the account name / type held by the payee’s PSP.

An organisation can join CoP either directly or through an Aggregator.

##### **<u>Direct model</u>**

- Be FCA or NCA regulated and authorised to perform payment service activities.

- Be an account holding PSP that has customers (personal or business) reachable by a sort code and account number.

- Not own their own sort code but offer accounts addressable by Secondary Reference Data (SRD). Be named by PSR on the SD17

- Other criteria include organisation named by PSR on the SD17 i.e. who own their own sort code in the EISCD.

##### **<u>Aggregator model</u>**

Details of how to onboard via our new Aggregator model are now available. For further information on either onboarding method, to be shared, please contact us at access@wearepay.uk.

The diagram below shows how the model will be connected. It does not show an exhaustive list of connections.

<!-- page 28 -->

#### 10.4 Reimbursement Claims Management System (RCMS)

The Authorised Push Payment Reimbursement (APPR) policy is underpinned by the Reimbursement Claims Management System (RCMS) which offers a whole of market solution enabling the payments industry to meet their legal obligations in respect of the PSR’s Special Directive (SD) 20. The RCMS enables PSPs to process consumer APP scam claims, and complete their mandated compliance monitoring reporting.

Currently RCMS offers two products; RCMS Core and RCMS Core+Claims:

For further information on RCMS, please contact us at FraudHelpdesk@wearepay.uk.

<!-- page 29 -->

#### 10.5 Request to Pay (RtP)

Request to Pay is a messaging Framework created to be overlaid on top of existing payments infrastructure to reduce businesses reconciliation costs and give consumers more financial control, flexibility and greater choice in how they pay.

This is what it allows your customers do:

The Framework is a set of API Standards and Rules which define how an FCA authorised or PSR regulated organisation can provide the Request to Pay Service to their customers. If you are interested in getting involved, details can be found at www.requesttopay.co.uk. Alongside documentation, you will also find videos on this site explaining Request to Pay, and a sandbox which you can experiment with and experience it first-hand.

Or contact us at info@requesttopay.co.uk

<!-- page 30 -->

### 11 FPS Direct Participant On-boarding Process

||**Review Public**<br>**Documentation**|**Sign NDA**|**Discovery Workshops**|
|---|---|---|---|
|**Discovery**|Review the<br>documentation on the<br>Pay.UK website (inc.<br>submission of discovery<br>application form to<br>include cloud<br>dependencies, please<br>refer to section 10,_Cloud_<br>_and Code of Conduct_)|Contact<br>Access@wearepay.ukfor<br>Pay.UK’s NDA, sign and<br>return to Pay.UK|Attend workshops with<br>Pay.UK and Vocalink to<br>understand full<br>requirements of<br>becoming an FPS<br>Participant|
||**Proposition**|**Planning Meeting**|**Submit Project Kick off**<br>**Document**|
|**Definition and**<br>**Planning**|Define Customer and<br>Business proposition<br>including volume<br>forecasts|Undertake meetings with<br>relevant parties e.g. BoE,<br>Financial Conduct<br>Authority (FCA),<br>Prudential<br>Regulation Authority<br>(PRA), potential suppliers|Submit Letter of Intent,<br>Business Case (inc.<br>Cloud dependencies)<br>and Project Plan to<br>support your request to<br>become an FPS<br>Participant|
||**Letter of Intent Decision**|**Complete Assurance**<br>**Process**|**Complete Pay.UK Legal**<br>**Documents**|
|**Documentation**<br>**and Approvals**|Pay.UK’s Decision Makers<br>will formally accept or<br>reject your request. You<br>will be notified in writing<br>of the decision as well as<br>any additional<br>requirements relating to<br>cloud if applicable (i.e.<br>cloud risk assessment)|Undertake and submit the<br>Assurance Statement,<br>(inc. Cloud information)<br>and Bacs Trust Service<br>Code of Conduct (TSCoC)|Review, sign and return<br>the Legal Documents<br>required for you to<br>become an FPS<br>Participant|
||**Develop Systems and**<br>**Process**|**Complete Paperwork**|**Certification Testing**|
|**Procure,**<br>**Design, Build**<br>**and Approval**|Create, develop and<br>implement systems and<br>processes to comply with<br>the FPS Service|Complete the required<br>BRD forms|Undertake Functional,<br>Non-Functional, Failure<br>Scenarios & MIDEP<br>Testing with Vocalink,<br>test results will be<br>reviewed and signed off<br>by Pay.UK|

<!-- page 31 -->

||**Initial Project Kick Off**|**Certification Testing**|**Fund BoE Accounts**|
|---|---|---|---|
|**Bank of**<br>**England Setup**<br>**(Settlement**<br>**Participation**<br>**Only)**|Understand what your<br>Settlement requirements<br>are for the type of<br>business you operate i.e.<br>Bank / Non-Bank PSP,<br>Own Funds / Client Funds|Undertake BoE User<br>Acceptance Testing in<br>conjunction with Pay.UK<br>and Vocalink|Fund and De-fund your<br>BoE accounts in both the<br>test and live<br>environments|
||**Plan for Go Live**|**Agree Live Comms Plan**|**Go/No Go Checkpoint**|
|**Pre-go Live**|Finalise Go Live<br>Implementation Plan<br>Share Key Contacts|Agree any messages for<br>Press Release or Website<br>updates|Decision Makers<br>Approval Group (DMAG)<br>for formal approval from<br>Pay.UK<br>Call with all parties<br>involved in project to<br>jointly agree a Go or No-<br>Go Decision|
||**Live Set-up**|**First Transaction**|**First Settlement**|
|**Go Live**|Set up the BRD to<br>promote Sort Codes to<br>EISCD<br>On Friday, Log On to all<br>PPGs and remain in a<br>suspended state over the<br>weekend.|On Monday, before 1pm,<br>send or receive a<br>transaction to generate a<br>non-zero settlement<br>position.|On Monday, you will be<br>included in settlement<br>for the first time.|

<!-- page 32 -->

### 12 Fee Structure

All Direct Participants (DCSPs and DCNSPs) contribute to the costs of running Faster Payments based upon a monthly connectivity charge and a fee per Faster Payment(s) sent and received through the system. There are no discounts or premiums for large or small volumes and these costs do not include the Participant’s own technology, liquidity and operational costs.

This information is meant only as a guide, whereby Pay.UK does not take responsibility for pricing or fees that are managed outside of its organisation, therefore these are subject to change.

The below fees are reviewed on an annual basis and are subject to change in accordance with the FPS Rules.

|**Fee**||**Charge**|**Amount**|**Payable By**|
|---|---|---|---|---|
|||**Frequency**|||
||**24*7 Vocalink Service Desk**|||All Direct Participants and|
||**Costs Support &**<br>**Maintenance Fee**|Monthly|£1,011|all Technical Aggregators|
|**Infrastructure**|**Telecommunication Fee**<br>**Telecommunications Set Up**|Monthly<br>T&M Basis|£11,138<br>£ Time and<br>Materials|Fees are payable by the<br>Direct Participant or<br>Technical Aggregator. This<br>is dependent on who<br>operates and maintains the<br>direct connection to the FPS|
|||||CI at Vocalink.|
||**Vocalink On-onboarding**<br>**Support**|One off|£74,773.50 ex<br>VAT<sup>3</sup>|All Direct Participants|
||**Vocalink Migration Support**|One off|£14,000<br>ex VAT|All Direct Participants<br>requiring Migration Support|
||**Transaction Fee (Indicative,**<br>**see description below)**|Monthly|£0.01042<br>per transaction|All Directly Connected<br>Settling Participants|
|**Pay.UK Service**<br>**01/01/26 – 31/1**|**Management Fee for**<br>**2/26**|Monthly|£0.00506<br>per transaction|All Directly Connected<br>Settling Participants|
|**Legal – Register**|**ing the Deed of Charge**|One off|£2000 ex VAT|All Direct Participants|

All prices are for illustrative purposes and could be subject to change.

> 3 Vocalink On-boarding Support for Cloud Technology: Participants who utilise cloud technology within their Payments Value Chain, will be required to undertake additional Non-Functional testing. For an onboarding participant this is likely to result in an additional week of Non-Functional testing. Effort for this additional week of testing support will be charged on a Time and Material basis (maximum costs up to £8,000).

<!-- page 33 -->

#### 12.1 Infrastructure Costs

Technical connection to the FPS CI must be achieved via an MPLS+ connection that is arranged by Vocalink, who in turn organises this via British Telecom OpenReach, with the set-up costs and monthly maintenance costs as follows:

##### **Telecommunications Set-up – £ Time & Materials (T&M) Basis**

Vocalink and BT will typically charge the setting up of lines on a time and materials basis. This ensures that all types of MPLS establishment can be covered as each applying PSP / Aggregator will have differing requirements to set up the lines (e.g. this could depend on data centre location, whether roads need to be dug up for cabling etc.).

##### **Telecommunications Monthly Fee – £11,138 per month**

Once the lines have been established there will be an on-going maintenance charge billed on a monthly basis (this is again payable by either the PSP / Aggregator dependent upon the gateway configuration).

##### **Vocalink On-boarding Support - £74,773.50 (one-off fee)** see footnote 1 above

Vocalink charge a fixed fee for the On-Boarding activities for a brand-new Faster Payments Participant i.e. one without Bank Code and Sort code(s) migration activities.

This price is subject to change and is dependent on requirement and resource implications. Any additional support will incur extra charges but these will first be agreed in advance prior to any work being undertaken.

##### **Vocalink Migration Support - £14,000 (one-off fee)**

For new DCSPs who are currently an Indirect Agency, Direct Agency or DCNSP and require Bank Code and Sort Code(s) migration activities, a fee of £14,000 (excluding VAT) is chargeable for one migration rehearsal and completion of the migration activities. This fee is in addition to the £74,773.50 (excluding VAT) On-boarding fee above.

This price is subject to change and is dependent on requirement and resource implications. Any additional support will incur extra charges, but these will first be agreed in advance prior to any work being undertaken.

##### **24*7 Vocalink Service Desk Support and Maintenance – £1.011 per month**

This is a monthly fee payable by all Direct Participants and Technical Aggregators for the on-going support of the 24*7 Vocalink Service Desk as well as related maintenance services (i.e. maintenance releases, incident management provision, etc.).

<!-- page 34 -->

##### **Transaction Fee (Indicative) - £0.01042**

Transactions are charged monthly by Vocalink based on a Participant’s volume of Faster Payments sent and received via the FPS CI.

Each month, a Participant’s inbound and outbound Faster Payments are added together. This figure is divided by two and then multiplied by this Fee.

The Fee is calculated on annual volume predictions and the overall cost for processing this number of Faster Payments. The overall cost is divided by 12 (for a monthly figure), plus a £38k per calendar month standing charge, and this combined monthly cost is then divided by the total number of Faster Payments in that month. Therefore, the Fee will vary each month and the price documented here is indicative only.

#### 12.2 Pay.UK Service Management Fee

The Pay.UK Service Management Fee is also known as the ‘Pay Per Click’ Fee.

Each month, a Participant’s inbound and outbound Faster Payments are added together. This figure is divided by two and then multiplied by this Fee.

#### 12.3 Legal

There may be instances where a legal opinion is required. These charges are on a T&M basis and will be advised during the process of on-boarding. When agreements are duly completed and signed, Pay.UK requires the applying PSP to register certain documents at Companies House (e.g. Deed of Charge) which is undertaken by Pay.UK at a charge of approximately £2,000but will be confirmed at the time of the request.

#### 12.4 Off-boarding

In the event that an existing Participant requests to withdraw from FPS (as per the FPS Rules), there will be a fee to withdraw the Participant from the FPS CI. The cost to off-board will be confirmed at the time of the request but is expected to be around £15,295 excluding VAT.

<!-- page 35 -->

###### **Further Information**

For further information, please contact:

<u>access@wearepay.uk</u>

2026 © Copyright in this document lies with Pay.UK Limited. All rights reserved.

The copyright in this document is owned by Pay.UK Limited. All material, concepts and ideas detailed in this document are confidential to Pay.UK.

This document shall not be used, disclosed or copied in whole or in part for any purposes unless specifically approved by Pay.UK.
