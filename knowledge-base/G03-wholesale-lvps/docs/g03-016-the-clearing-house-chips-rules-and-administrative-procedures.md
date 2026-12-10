---
document_id: g03-016
title: The Clearing House — CHIPS Rules and Administrative Procedures (June 2026)
group: G03
group_title: Wholesale & Large-Value Payment Systems (LVPS)
source: The Clearing House Payments Company
regulator: TCH
jurisdiction: US
doc_type: rulebook
tier: 1A
status: in-force
effective_date: '2026-06-04'
licence: public
source_url: https://www.theclearinghouse.org/-/media/New/TCH/Documents/Payment-Systems/CHIPS/CHIPS-Rules-and-Administrative-Procedures-June-4-2026.pdf
format: pdf
page_count: 56
retrieved: '2026-12-10'
retrieval_status: OK
sha256: ed8ee7276916b453b17e354db6d8da99c0d6e3ef2b8d1fd15b0a5271dc07b814
converter: pymupdf4llm/2.0
tags:
- clearing
- g03
- iso20022
- liquidity
- rulebook
- tch
- us
---

# The Clearing House — CHIPS Rules and Administrative Procedures (June 2026)

> **Publisher:** The Clearing House Payments Company · **Jurisdiction:** US · **Type:** rulebook · **Tier:** 1A · **Status:** in-force · **Date:** 2026-06-04  
> **Source:** <https://www.theclearinghouse.org/-/media/New/TCH/Documents/Payment-Systems/CHIPS/CHIPS-Rules-and-Administrative-Procedures-June-4-2026.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 56 · **Original:** [g03-016-the-clearing-house-chips-rules-and-administrative-procedures.pdf](../originals/g03-016-the-clearing-house-chips-rules-and-administrative-procedures.pdf)  
> Current CHIPS rulebook: prefunding, liquidity-saving algorithm, finality, ISO 20022

---

<!-- page 1 -->

**CHIPS**<sup>**®**</sup> **Rules and Administrative Procedures Effective June 4, 2026**

Copyright © 2026 by The Clearing House Payments Company L.L.C. All rights reserved.

<!-- page 2 -->

# **RULES GOVERNING THE CLEARING HOUSE INTERBANK PAYMENTS SYSTEM**

## **TABLE OF CONTENTS**

|Rule 1.|Definitions of Terms  …  . . . .|1|
|---|---|---|
|Rule 2.|Delivering, Storing, Releasing, and||
||Receiving Payment Messages  … |3|
|Rule 3.|Choice of Law  … |4|
|Rule 4.|Compensation  … |5|
|Rule 5.|Available Officer  … |5|
|Rule 6.|Connection to the System     … |5|
|Rule 7.|<br>Primary and Back-up Data Centers  … |<br>6|
|Rule 8.|Formats and Reports  … |7|
|Rule 9.|Account Identification Numbers; Customer Information Security;<br>Confidentiality … |<br>8|
|Rule 10.|Beneficiary Identification; Qualification<br>of Payment Messages; Indemnity upon Authorized Payment . . . .|.  11|
|Rule 11.|Monthly Assessments and Charges  … |12|
|Rule 12.|Prefunded Balance Account and Current Positions … |12|
|Rule 13.|Settlement  … |19|
|Rule 14.|Relationships Pursuant to CHIPS Prefunded<br>Balance Account Agreement … |25|
|Rule 15.|No Liability  … |28|
|Rule 16.|Fraudulent Transfers  … |29|
|Rule 17.|Emergencies  … |30|
|Rule 18.|Time Schedules  … |30|
|Rule 19.|Participant Requirements  … |31|
|Rule 20.|Audit Rights and Vendor Management  … |34|
|Rule 21.|System Inquiry and Reports   … |36|
|Rule 22.|<br>CHIPS Administrative Procedures  … |<br>36|
|Rule 23.|Final Clearing Guideline  … |36|
||Administrative Procedures  … |37|

<!-- page 3 -->

## _(As Amended Through June 4, 2026)_

The Clearing House Interbank Payments System, designed to facilitate payments among its Participants, will receive and transmit payment messages pertaining to the transfer of funds among such Participants in accordance with the rules and regulations that the Board of Managing Directors of The Clearing House Payments Company L.L.C., or the CHIPS Business Committee, as the Board’s designee, shall from time to time prescribe. Any change in functional services shall also be approved by the Board of Managing Directors of The Clearing House Payments Company L.L.C., or the CHIPS Business Committee, as the Board’s designee.

## **1. DEFINITIONS OF TERMS.**

(a) For the purpose of these Rules, the terms listed below have the following

meanings:

(1) AVERAGE DAILY CHIPS USAGE: the daily average number of payment messages sent and received by a Participant.

(2) MANAGING BOARD: the Board of Managing Directors of the

Clearing House.

(3) CHIEF EXECUTIVE OFFICER: the Chief Executive Officer of the Clearing House or his or her designee.

(4) CHIPS OR SYSTEM: Clearing House Interbank Payments System. (5) CHIPS MESSAGE: an electronic message, including a payment message, in the format adopted under Rule 8 that is transmitted between CHIPS and a Participant or between Participants.

(6) CHIPS PREFUNDED BALANCE ACCOUNT OR PREFUNDED BALANCE ACCOUNT: a special deposit account established at the Federal Reserve Bank of New York for the joint benefit of all Funding Participants to hold balances pursuant to the CHIPS Prefunded Balance Account Agreement.

(7) CHIPS PREFUNDED BALANCE ACCOUNT AGREEMENT: an agreement between the Clearing House as agent on behalf of all Funding Participants and the Federal Reserve Bank of New York under which the CHIPS prefunded balance account is established at the Federal Reserve Bank of New York.

(8) CLEARING HOUSE: The Clearing House Payments Company L.L.C. (9) FUNDING PARTICIPANT: a Participant that has become a party to the CHIPS Prefunded Balance Account Agreement.

(10) NONFUNDING PARTICIPANT: a Participant that is not a Funding Participant and that has designated a Funding Participant pursuant to Rule 12(a)(1). (11) PARTICIPANT: an entity that may deliver and receive payment messages through CHIPS.

(12) PAYMENT MESSAGE: an electronic message in the format adopted under Rule 8 that, when released by CHIPS, instructs a Receiving Participant to pay, or cause another bank to pay, a fixed amount of money to a beneficiary, which may be the Receiving Participant itself, the Sending Participant itself, or a third party.

<!-- page 4 -->

(13) RECEIVING PARTICIPANT: a Participant to which a payment message is addressed.

(14) SENDING PARTICIPANT: a Participant that has delivered a payment message to CHIPS for release.

(15) TIME AS DIRECTED BY THE CHIEF EXECUTIVE OFFICER: unless otherwise specified in these Rules, a time that may be later or earlier or a time period that may be longer or shorter as directed by the Chief Executive Officer.

- (b) Other definitions applying to these Rules and the place in which they appear

are:

|(1)|AGENCIES|Rule|9(b)(1)|
|---|---|---|---|
|(2)|BILATERAL NET BALANCE|Rule|13(b)(2)|
|(3)<br>|CLOSING POSITION|Rule<br>|13(c)(2)<br>|
|(4)<br>|CLOSING POSITION REQUIREMENT<br>|Rule<br>|13(c)(2)<br>|
|(5)|COMBINED POSITION|Rule|12(d)(1)|
|(6)|CURRENT POSITIONS|Rule|13(b)(1)|
|(7)|CURRENT PRIMARY POSITION|Rule|12(b)(2)|
|(8)<br>|CURRENT SUPPLEMENTAL POSITION<br>|Rule<br>|12(c)(2)<br>|
|(9)|DATACENTER|Rule|7(b)|
|(10)|DEFAULTWITHDRAWABLE AMOUNT|Rule|12(f)(1)(A)|
|(11)|EXPANDEDWITHDRAWABLEAMOUNT|Rule|12(f)(1)(B)|
|(12)|OPENING POSITION|Rule|12(b)(1)(A)|
|(13)|FINAL POSITION|Rule|12(d)(2)|
|(14)<br>|FRBNY|Rule<br>|12(a)(1)<br>|
|(15)|FUNDS TRANSFER|Rule|3(c)|
|(16)|INITIALEND-OF-DAYBALANCEREPORT|Rule|13(c)(2)|
|(17)|INITIAL SUPPLEMENTAL POSITION|Rule|12(c)(1)|
|(18)|MAXIMUM CURRENT PRIMARY  POSITION|Rule|12(e)(1)|
|(19)|MINIMUM COMBINED POSITION|Rule|12(e)(3)|
|(20)|MINIMUM CURRENT PRIMARY POSITION|Rule|12(e)(1)|
|(21)|MINIMUM CURRENT SUPPLEMENTAL POSITIO|NRule|12(e)(2)|
|(22)|MULTILATERAL NET BALANCE|Rule|13(b)(3)|
|(23)|NONPRIORITY PAYMENT MESSAGE|Rule|2(b)|
|(24)|OPENING POSITION EFFECTIVE PERIODRule|12(b)(1|)(A)|
|(25)|OPENING PRIMARY POSITION|Rule|12(b)(1)(D)|
|(26)|PREFERRED PAYMENT MESSAGE|Rule|2(b)|
|(27)|PRIORITY PAYMENT MESSAGE|Rule|2(b)|
|(28)|RESERVED SUPPLEMENTAL POSITION|Rule|12(c)(3)|
|(29)|SUPPLEMENTAL TRANSFER|Rule|12(c)(1)|
|(30)|URGENT PAYMENT MESSAGE|Rule|2(b)|

<!-- page 5 -->

(c) Certain terms used in these Rules have the meaning given to them in the Appendix Governing Electronic Access to CHIPS, as amended from time to time:

- (1) ELECTRONIC ACCESS METHOD (2) SERVICE PROVIDER

(3) TCH TECHNICAL SPECIFICATIONS

## **2. DELIVERING, STORING, RELEASING, AND RECEIVING PAYMENT MESSAGES.**

- (a) DELIVERING AND DELETING PAYMENT MESSAGES.

A Participant may deliver a payment message to CHIPS for storage and release in accordance with these Rules.  A Participant may delete a stored payment message until the System has closed for the delivery of payment messages unless CHIPS has released the payment message to the Receiving Participant.  After a payment message has been released by CHIPS, it cannot be deleted by the Sending Participant.  Before its release, the Chief Executive Officer may delete from storage any payment message delivered by any Participant or that is in storage to be sent to any Participant.

- (b) PRIORITY PAYMENT MESSAGES.

A Participant may designate a payment message as an “urgent payment message” or as a “preferred payment message.”  A payment message that has been designated as an urgent payment message or a preferred payment message is a “priority payment message,” and a payment message that has not been so designated is a “nonpriority payment message.”  A designation may occur when the Participant delivers the payment message to the Clearing House or while the payment message is held in storage.  With respect to a stored payment message, a Participant may instruct the Clearing House to add, change, or remove a priority designation from a payment message at any time up to the time that the payment message has been released.  The Clearing House will act on a Participant’s instruction to add, change, or remove a priority designation with respect to a stored payment message if it receives the instruction within a reasonable time before the payment message has been released.  Designation, change, or removal of a designation as provided for in this Rule 2(b) must be accomplished using the formats prescribed under Rule 8.

(c) RELEASING PAYMENT MESSAGES. (1) CHIPS will control the release of each payment message to any Receiving Participant in accordance with procedures described in Rule 13.  When a payment message has been released by CHIPS it is deemed to have been sent by the Sending Participant and received by the Receiving Participant.

<!-- page 6 -->

(2) Unless otherwise directed by the Chief Executive Officer, the Clearing House

(A) will not release any payment message from a Participant as a Sending Participant on any day until the Participant has transferred, directly or indirectly, funds in the amount of its initial opening position requirement to the prefunded balance account; and

(B) will not release any payment message to a Participant as a Receiving Participant on any day until the Participant has transferred, directly or indirectly, funds in the amount of its initial opening position requirement to the prefunded balance account, and, as a Sending Participant, has begun to deliver payment messages to the Clearing House.

- (d) OBLIGATION OF SENDING PARTICIPANT TO PAY RECEIVING PARTICIPANT.

A Sending Participant does not become obligated to pay the amount of a payment message to the Receiving Participant until CHIPS has released the payment message to the Receiving Participant.  Release of a payment message by CHIPS to the Receiving Participant creates an obligation of the Sending Participant to pay the Receiving Participant the amount of the payment message, and, simultaneously when the payment message is released, this obligation is netted to the extent provided for in Rule 13 and settled in accordance with Rule 13.  The completion of settlement of any payment message in accordance with Rule 13 constitutes a final settlement of that payment message and a final discharge and payment of the Sending Participant’s obligation to pay the amount of that payment message to the Receiving Participant.

## **3. CHOICE OF LAW.**

(a)  The rights and obligations of a Participant as Sending or Receiving Participant to a Payment Message shall be governed by these Rules and by the laws of the State of New York, including Article 4-A of the New York Uniform Commercial Code, regardless of whether the payment message is part of a funds transfer that is a remittance transfer governed by section 919 of the Electronic Fund Transfer Act, 15 U.S.C. § 1693o-1.

(b)  The rights and obligations of all other parties to a funds transfer of which a Payment Message is a part, shall be governed, to the greatest extent permitted by law, by these Rules and the law of the State of New York, including Article 4-A of the New York Uniform Commercial Code.  In the case of a funds transfer that is a remittance transfer that is governed by section 919 of the Electronic Fund Transfer Act, 15 U.S.C. § 1693o-1, or a successor provision as amended from time to time, shall be governed by New York law, including Article 4A of the Uniform Commercial Code, except in

<!-- page 7 -->

the case of an inconsistency between New York law and the Electronic Fund Transfer Act, in which case the Electronic Fund Transfer Act shall govern.

(c) For purposes of this rule, a “funds transfer” means the series of transactions, beginning with the originator’s payment order, made for the purpose of making payment to the beneficiary of the order and includes any payment order issued by the originator’s bank or an intermediary bank intended to carry out the originator’s payment order.

## **4. COMPENSATION.**

Settlement of claims for compensation between Participants arising out of Payment Messages shall be governed by the Rules on Interbank Compensation established by the Clearing House.

## **5. AVAILABLE OFFICER.**

From the time the System opens until final prefunding, netting, and release have been completed, an officer authorized to act on behalf of the Participant with respect to its obligations and operations on CHIPS shall be available for immediate contact by the Clearing House.  A Participant may designate one or more officers to be available _._ At least one designated officer must have the authority to make binding commitments for the Participant with respect to the unreleased Payment Messages it has delivered to the System and to ensure that the Participant pays its opening position requirement and its closing position requirement in a timely fashion.  Each Participant must provide the Clearing House with the name, address, and business and emergency telephone numbers of each designated officer and of any alternate for such officer, specifying the period of time when the officer and alternate have each been assigned to be available.  At least one designated officer shall both be present and available in the United States of America and be able to provide prompt access to the other designated officers who have been assigned.

## **6. CONNECTION TO THE SYSTEM.**

(a) ELECTRONIC ACCESS METHOD.

A Participant’s connection to the System must consist of an Electronic Access Method of a type approved by the Chief Executive Officer.  The circuit and router that TCH provides to a Participant in order to connect to the System must terminate at a location of the Participant or its Service Provider in the United States of America, including its territories<sup>1</sup> .

> `1 The inclusion of U.S. territories for purposes of a Participant’s Electronic Access Method to the system under Rule 6 and the location of its data centers under Rule 7 is without prejudice to the Clearing`

<!-- page 8 -->

- (b) STAFFING AT ELECTRONIC ACCESS METHOD. The office in which the primary Electronic Access Method is located must

- be staffed by personnel fully qualified and authorized at all times to take appropriate action on behalf of the Participant with respect to the connection.

- (c) CHANGE TO ELECTRONIC ACCESS METHOD. Any Participant wishing to change its Electronic Access Method must

- obtain the approval of the Chief Executive Officer.

- (d) FUNCTIONS RELATED TO CHIPS.

- A Participant may use its Electronic Access Method to perform certain

- functions related to CHIPS that are specified in the TCH Technical Specifications.

- (e) REQUIREMENTS FOR ELECTRONIC ACCESS METHOD. Each Participant is subject to and agrees to comply with the Appendix

- Governing Electronic Access to CHIPS, as amended from time to time.

## **7. PRIMARY AND BACK-UP DATA CENTERs.**

- (a) ELECTRONIC ACCESS METHOD STANDARDS.

- Documents describing the standards and communication protocols (and

- other functional requirements) for a Participant’s Electronic Access Method will be furnished by the Clearing House to any Participant that connects to the System. Each Participant must comply with, and its Electronic Access Method must function in accordance with, such standards and protocols.  No Electronic Access Method will be implemented unless it has been approved by the Chief Executive Officer.

- (b) ADEQUACY OF DATA CENTERS. Each Participant must maintain, or contract with a service provider to

- provide, adequate primary and back-up data centers used for CHIPS payment processing (“data centers”). A back-up data center must be able to emulate fully the primary data center with respect to functions and capacity and must afford the same level of message authentication security as the primary computer.  The back-up data center should not be located in the same power grid as the primary data center. Back-up data center facilities should meet relevant second-level contingency standards adopted by the Clearing House.

```
House’s ability to require that a Participant’s office in the United
States under Rule 19(a) be in the United States and not its
territories.
```

<!-- page 9 -->

- (c) LOCATION OF DATA CENTERS.

   - (1) Any primary or back-up data center linked to the System may be located only in the United States, including its territories, or in a country in which, as determined by the Chief Executive Officer, there are (i) adequate arrangements for on-site review by the Clearing House of a Participant's data center, (ii) adequate access to digital telecommunications facilities, (iii) adequate arrangements for necessary security devices and procedures, including use of encryption standards, (iv) adequate assurances that operation of the System will not be subject to interruption or interference by internal or external political developments; and (v) no greater risks of unauthorized intercepts or unauthorized data manipulations than in the United States. The Chief Executive Officer shall make such determinations upon written request of a Participant seeking to establish a data center outside the United States, taking into consideration the factors specified in this Rule.  This request for a determination may be made at the same time a Participant presents a proposed plan for a change in location as described in (c)(2) of this Rule.

   - (2) Both primary and back-up data centers must be operated by personnel fully qualified and authorized at all times to take appropriate action on behalf of the Participant with respect to the operation of such data centers.

   - (3) The location of a primary or back-up data center shall not be a valid reason for requesting an extension of CHIPS cutoff.

- (d) EXPENSES OF DATA CENTERS.

The Clearing House shall not be responsible for any expense incurred by a Participant in establishing any primary or back-up data center connected to the System under this rule.

## **8. FORMATS AND REPORTS.**

(a)   Documents describing the specifications of message formats, system capabilities, and reports will be furnished from time to time by the Clearing House to each Participant.  These specifications are established to implement these Rules and are subject to the approval of the Chief Executive Officer.

- (c) ISO 20022 Terminology

(1) Terminology used in the ISO 20022 format shall have no legal effect on the status or nature of funds transfers of which a Payment Message is a part ( such funds transfers a “CHIPS-related Funds Transfer”) or the relationship between

<!-- page 10 -->

Participants or between any other parties to a CHIPS-related Funds Transfer.    For example, and without limitation, the ISO 20022 terms “agent,” “creditor,” and “debtor” do not create an agency, creditor, or debtor relationship between parties to a CHIPS-related Funds Transfer.

(2) The parties to a CHIPS-related Funds Transfer are the originator (“debtor”), originator bank (“debtor agent”), any intermediary banks (“instructing agent”, “instructed agent”, “previous instructing agent” and “intermediary agent”), the beneficiary bank (“creditor agent”) and the beneficiary (“creditor”).

(3) Natural or legal persons may be identified in an ISO 20022-formatted Payment Message that are not parties to a CHIPS-related Funds Transfer, such as “initiating party”, “ultimate debtor” and “ultimate creditor”.  Any rights or obligations that such non-parties may have in relation to a party to CHIPS-related Funds Transfer are determined by law other than the CHIPS Rules and Administrative Procedures.

(4)  To the extent that there is any inconsistency between the CHIPS ISO 20022 message usage guidelines, other technical CHIPS documentation related to the ISO 20022 format and the CHIPS Rules and Administrative Procedures, the CHIPS Rules and Administrative Procedures shall govern.

## **9. ACCOUNT IDENTIFICATION NUMBERS; CUSTOMER INFORMATION SECURITY; CONFIDENTIALITY**

(a) ACCOUNT IDENTIFICATION NUMBERS.

The Clearing House will maintain a CHIPS Name and Address File listing accounts that are active on the System and have been assigned a CHIPS Universal Identification Number (“UID”).  Each Participant must supply to the Clearing House the name, address, and internal account number of each account that the Participant expects to be listed in the CHIPS Name and Address File, except that no Participant may provide to the Clearing House for listing in the CHIPS Name and Address File the account of any individual that is used primarily for personal, family, or household purposes (“consumer account”).  Any Participant that, despite the prohibition in the preceding sentence, provides information on a consumer account for listing in the CHIPS Name and Address File agrees to indemnify the Clearing House and hold it harmless against any cost, charge, expense (including costs of investigation and attorneys’ fees and expenses), liability, damage, loss, judgment, fine, penalty, interest, and amount paid in settlement that the Clearing House may incur as a result of listing the consumer account in the CHIPS Name and Address File.  Information in the CHIPS Name and Address File is available to Participants and to the public to qualify payment messages in accordance with applicable provisions of these Rules and the CHIPS Administrative Procedures. Deletions of accounts and changes in previously supplied information about these accounts must be reported promptly to the Clearing House. The Clearing House may determine reasonable criteria for determining when a UID is not active on the

<!-- page 11 -->

system and may remove the UID from the Name and Address File without notice to the Participant(s) associated with the UID. Any such criteria will be specified in technical documentation for the Name and Address File.

- (b) CUSTOMER INFORMATION SECURITY. (1) The Clearing House shall take appropriate measures designed to

- meet the objectives of the _Interagency Guidelines Establishing Information Security Standards_ issued by the Office of the Comptroller of the Currency, the Board of Governors of the Federal Reserve System, the Federal Deposit Insurance Corporation, and the National Credit Union Administration (collectively, “the Agencies”), as amended from time to time.   These will include appropriate measures designed to (i) ensure the security and confidentiality of any information of a customer of a Participant obtained by the Clearing House as a result of its processing any payment message; (ii) protect against any anticipated threats or hazards to the security or integrity of such information; and (iii) protect against unauthorized access to or use of such information that could result in substantial harm to any such customer; and (iv) ensure the proper disposal of such information.

(2) The Clearing House shall take appropriate measures designed to meet the objectives of the _Interagency Guidance on Response Programs for Unauthorized Access to Customer Information and Customer Notice_ (“ _Response Guidance_ ”) issued by the Agencies, as amended from time to time. These will include appropriate actions to address incidents of unauthorized access to information of a customer of a Participant obtained by the Clearing House as a result of its processing any payment message, including notification of the Participant as soon as possible after any such incident, to enable the Participant to expedite the response program it has established pursuant to the _Response Guidance_ .

- (c)       CONFIDENTIALITY.

   - (1)     For purposes of this Rule, “Confidential Information” shall include: any and all information disclosed by the Clearing House to a Participant or by a Participant to the Clearing House in the course of CHIPS-related business and that

(A)   is not generally known or is (i) marked “confidential” or “proprietary” at or before the time of disclosure thereof, if disclosed in tangible form, or (ii) if disclosed orally, designated confidential or proprietary at or before the time of disclosure thereof and is identified in reasonable detail and confirmed as such in a writing delivered to the receiving party within thirty days of the date of such oral disclosure; and

<!-- page 12 -->

- (B) relates to the business or operations of  the disclosing party, including Payment Messages.

(2) For purposes of this Rule, “Confidential Information” does not include information that

- (A) at the time it is disclosed, is in or, after disclosure, becomes a part of, the public domain, other than as a result of a breach of this Rule;

- (B) is available to the receiving party from any source (other than the disclosing party) that is in lawful possession of the information and is not under a contractual, legal, or fiduciary obligation that would require the information to be kept confidential;

- (C) is known to the recipient prior to the disclosing party’s disclosure thereof, as can be established by written documentation or other evidence of the receiving party;

- (D) was independently developed by the receiving party without reference to the Confidential Information; or

- (E) is aggregated and anonymized by the Clearing House (or its affiliate or service provider) such that the information cannot be reasonably re-associated with the disclosing Participant or its customers.

(3) All Confidential Information shall remain the property of the disclosing party.  The receiving party shall not disclose, nor shall it permit any others to disclose, to any unaffiliated third party, or otherwise use, or permit any unaffiliated third parties to use, any Confidential Information for any purpose other than the purpose for which the disclosure was made without the prior written consent of the disclosing party; provided, that, the Clearing House (or its affiliates and service providers) may use Confidential Information in connection with the Clearing House’s provision of services to its customers or to prepare aggregated, anonymized data, analysis, reports or other compilations of information for research, policy, or public information purposes.  The degree of care required of the receiving party regarding the prevention of disclosure of the Confidential Information shall be at least the degree of care the receiving party uses to protect its own similar Confidential Information and trade secrets, but in no event shall the receiving party exercise less than reasonable care.

<!-- page 13 -->

(4)  The receiving party may disclose Confidential Information without prior notice to or consent of the disclosing party in response to (i) subpoenas, civil investigation demands, and similar investigative summonses compelling information about funds transfers through CHIPS, (ii) disclosures requested or required by a government agency with supervisory authority over the receiving party, and (iii) orders of any court or government agency with authority or jurisdiction over the receiving party.

## **10. BENEFICIARY IDENTIFICATION; QUALIFICATION OF PAYMENT MESSAGES; INDEMNITY UPON AUTHORIZED PAYMENT.**

(a) BENEFICIARY IDENTIFICATION. A payment message must identify a beneficiary in accordance with the message formats adopted pursuant to Rule 8.  If a Receiving Participant receives a payment message that has no information identifying a beneficiary or other party to be paid or credited by the Receiving Participant, the Receiving Participant is authorized to credit or pay itself as the beneficiary of the payment message.

- (b) QUALIFICATION OF PAYMENT MESSAGES.

In order to expedite the automated processing of payment messages, Participants are strongly encouraged to fully or partially qualify payment messages in accordance with the message formats adopted pursuant to Rule 8 and with the procedures provided in the CHIPS Administrative Procedures.  If a Receiving Participant receives a fully qualified payment message or a partially qualified payment message, the Receiving Participant is authorized to credit an account of or pay the party in accordance with the CHIPS Administrative Procedures.

- (c) INDEMNITY UPON AUTHORIZED PAYMENT.

Upon crediting an account or paying a party as authorized by this Rule 10 and the CHIPS Administrative Procedures, a Receiving Participant shall be indemnified and held harmless by the Sending Participant from and against any and all claims, demands, losses, liabilities, or expenses (including all reasonable legal fees, costs, and disbursements of counsel) arising from any claim that (i) the party paid or credited was not the party intended to be paid or credited by the Sending Participant or any prior party issuing transfer instructions for the funds transfer or (ii) the party paid or credited was not the party that was identified by name, address, account number, or any other identification information in any other portion of the payment message.  Notwithstanding the foregoing, the Sending Participant shall not be liable for consequential damages unless such damages would be imposed on the Sending Participant in the absence of this Rule 10 (c).

<!-- page 14 -->

## **11. MONTHLY ASSESSMENTS AND CHARGES.**

Each Participant shall pay a monthly assessment to be based on the number of CHIPS messages sent or received by that Participant during the preceding month, subject to a minimum assessment established from time to time by the Clearing House.  The types of CHIPS messages, including payment messages and nonvalue messages, for which charges are to be assessed, the amount of the charge for each message or for messages in excess of an indicated number, and the amount of the minimum assessment shall be as established by the Clearing House from time to time. In addition, each Participant, on a monthly basis, shall reimburse the Clearing House for expenses incurred by the Clearing House to provide telecommunication equipment and services to the Participant, and shall pay the Clearing House for the use of the Clearing House computer facilities for testing at an hourly rate to be established by the Clearing House from time to time.  The Clearing House may also charge a fee for reporting services provided to a Participant pursuant to Rule 21.

## **12. PREFUNDED BALANCE ACCOUNT AND CURRENT POSITIONS.**

- (a) PREFUNDED BALANCE ACCOUNT.

(1) Each Funding Participant must submit, in a form acceptable to the Chief Executive Officer, a letter, pursuant to which it becomes a party to the CHIPS Prefunded Balance Account Agreement under which the CHIPS prefunded balance account is established at the Federal Reserve Bank of New York (“FRBNY”).

(2)       A Participant may, and if it is not eligible to open its own account at a Federal Reserve Bank must, designate as its Funding Participant another Participant that is eligible to open an account at a Federal Reserve Bank.

(A) A Participant designated as Funding Participant must acknowledge the designation and agree in writing to act as Funding Participant pursuant to these Rules.

(B) Between the time that Participants may begin to transfer funds in the amount of their opening position requirements to the prefunded balance account pursuant to Rule 12(b)(1)(B) and the time that the Clearing House has completed the transfer of the final positions pursuant to Rule 13(c)(3)(A)(ii) or (B)(iii), no Funding Participant may cease acting as Funding Participant for any Participant for which it has been designated Funding Participant, and no Participant may, without the permission of the Chief Executive Officer, revoke the authority of its Funding Participant to act as its Funding Participant.

<!-- page 15 -->

(C) A Non-Funding Participant and its Funding Participant must have appropriate communication and financial arrangements in place to enable prompt funding of the Participant’s opening position and closing position requirements each day.

(D) In the event the CEO directs under Rule 17(d) that funding and payout activities will be conducted through the National Settlement Service, a Funding Participant that provides funding for a Non-Funding Participant will also serve as Settler under Operating Circular 12 for the Non-Funding Participant for each of the National Settlement Service files the Clearing House submits to carry out funding and payout during the emergency. Alternatively, a Participant whose funding is provided by another Participant during normal CHIPS operations may choose to fund for itself under circumstances in which the National Settlement Service will be used for funding and payout activities by becoming a party to the CHIPS Prefunded Balance Account, as described in subsection (a)(1) of this Rule.

(3) FRBNY shall hold all funds deposited in the CHIPS prefunded balance account for the joint benefit of all the Funding Participants and payable exclusively in accordance with the instructions of the Clearing House as agent on behalf of all Funding Participants.

(4) Pursuant to the CHIPS Prefunded Account Agreement, records in the System are not records of FRBNY, and FRBNY will not take any action during the day to adjust its records in connection with payment messages released by CHIPS.

(5) No Participant shall have a separate, individual claim against FRBNY at any time for any balance or any part of the balance in the prefunded balance account, and FRBNY shall have no obligation to pay any amount except any amount then in the prefunded balance account and except in accordance with the instructions of the Clearing House as agent on behalf of all Funding Participants under the CHIPS Prefunded Balance Account Agreement.

(b) PRIMARY PREFUNDING.

(1) OPENING PRIMARY POSITION.

(A) At intervals determined by the Chief Executive Officer, but no less frequently than once each month, the Clearing House will calculate for each Participant its “opening position” in accordance with a formula that is reasonably designed to facilitate the release methodology described in Rule 13(a).  The Clearing House shall have exclusive discretion in the design and operation of this formula, and no Participant shall have any claim against the Clearing House based on the design or operation of the formula.  A

<!-- page 16 -->

Participant may request and the Clearing House in its sole discretion may agree that the Participant’s opening position will be set at a predetermined amount that is higher than the amounts previously calculated by the formula (“predetermined opening position”).  The Clearing House shall transmit to each Participant a report showing the opening position as calculated by the formula and the period during which the opening position will be effective (“opening position effective period”).  If a Participant has a predetermined opening position that is lower than the opening position shown in the report, the opening position shown in the report shall be the Participant’s opening position for the opening position effective period.

(B) Each day, each Participant must arrange to have funds in the amount of its opening position for either the current or immediately preceding opening position effective period transferred finally and irrevocably to the prefunded balance account.  These funds transfers may be sent directly by the Participant itself or indirectly through another financial institution that has an account at a Federal Reserve Bank.  These transfers must be completed by the deadlines established in Administrative Procedure No. 12.

(C) If a Participant transfers to the prefunded balance account funds in excess of its opening position for the current opening position effective period, the Clearing House will promptly return to the Participant (or the financial institution that sent the funds transfer to the prefunded balance account on the Participant’s behalf) an amount sufficient to reduce the Participant’s opening primary position to the opening position for the current opening position effective period.  Any amount so returned will not be included in the calculation of the Participant’s opening primary position as defined in Rule 12(b)(1)(D) or be used in the calculation of the maximum current primary position as defined in Rule 12(e)(1).

(D) Upon receipt of advices from FRBNY, the Clearing House will make a record in the System of the amount that each Participant has transferred, directly or indirectly, to the prefunded balance account (a Participant’s “opening primary position”).

(2) CURRENT PRIMARY POSITION. Following the recording of a Participant’s opening primary position and continuously throughout the day, the Clearing House will record entries on the System to adjust a Participant’s opening primary position to reflect all decreases and increases in a Participant’s opening primary position that are recorded through the operation of Rule 13.  The intraday record of each Participant’s opening primary position, as adjusted to reflect all decreases and increases recorded

<!-- page 17 -->

through the operation of Rule 13(b) and Rule 13(c), is referred to herein as the Participant’s "current primary position."

(c) SUPPLEMENTAL PREFUNDING. (1) INITIAL SUPPLEMENTAL POSITION. At any time following the transfer of its opening position requirement but before the System has closed for the delivery of payment messages, a Participant may directly or indirectly transfer additional funds to the prefunded balance account (such transfer shall be hereafter referred to as the Participant’s “supplemental transfer”).  Upon receipt of an advice of credit from FRBNY, the Clearing House will make a record in the System of the supplemental transfer as the Participant’s “initial supplemental position.”  If a Participant has not made a supplemental transfer to the CHIPS prefunded balance account but receives one or more payment messages settled in whole or in part by a reduction in the Sending Participant’s initial or current supplemental position, the Clearing House will record the corresponding increase in the Receiving Participant’s supplemental position resulting from the settlement of the first such payment message as the Receiving Participant’s initial supplemental position.

(2) CURRENT SUPPLEMENTAL POSITION. Following the recording of a Participant’s initial supplemental position and continuously throughout the day, the Clearing House will record entries in the System to adjust the Participant’s initial supplemental position to reflect all increases and decreases in its initial supplemental position that are recorded through the operation of Rule 13, through the receipt of additional supplemental transfers to the prefunded balance account by or on behalf of the Participant, or through a withdrawal in accordance with Rule 12(f)(1).  The intraday record of each Participant’s initial supplemental position, as adjusted to reflect all increases and decreases referred to in this paragraph is referred to herein as the Participant’s “current supplemental position.”

(3) RESERVED SUPPLEMENTAL POSITION. A Participant may, by using a format prescribed under Rule 8, designate at any time during CHIPS operating hours some portion or all of the current supplemental position attributable to it that is equal to the sum of all supplemental transfers it has made under Rule 12(c)(1) less the amount of any withdrawals in accordance with Rule 12(f)(1)(A) (“reserve-eligible supplemental position”) as its reserved supplemental position to be used exclusively for the settlement of the Participant’s payment messages that have been designated as priority payment messages under Rule 2(b).  Alternatively, a Participant may, using procedures established by the Clearing House, elect that its reserve-eligible supplemental position be automatically and continuously reserved in an amount equal to the Participant’s unreleased payment messages that have been designated as urgent  under Rule 2(b) or, if such supplemental position

<!-- page 18 -->

is less than the amount of the Participant’s unreleased, urgent payment messages, then such supplemental position be entirely reserved.  Such reserved supplemental position shall be used exclusively for the settlement of the Participant’s urgent payment messages.

(d) COMBINED AND FINAL POSITIONS. (1) The sum of each Participant’s current primary position and its current supplemental position is referred to in these rules as its “combined position.”

(2) Each Participant’s combined position as adjusted to reflect all decreases and increases recorded through the operation of Rule 13(c)(3)(A) or Rule 13(c)(3)(B) is referred to in these rules as the Participant’s “final position.”

(e) POSITION LIMITS.

(1) MINIMUM AND MAXIMUM CURRENT PRIMARY POSITIONS. No payment message will be released if the decreases to be recorded for the Sending Participant or the increases to be recorded for the Receiving Participant through the operation of Rule 13 would cause the current primary position of the Sending Participant or the Receiving Participant to be less than zero (“minimum current primary position”) or, except during the end-of-day closing procedure provided for in Rule 13(c), would cause the current position of the Sending Participant or the Receiving Participant to exceed a multiple of its opening primary position, including any deposits to the prefunded balance account representing the difference between the Participant’s opening position requirement and its opening position for the current opening position effective period (“maximum current  primary position”).  The Clearing House may adjust the multiple of the primary opening position that is used to determine a Participant’s maximum current primary position from time to time, including during a day, to increase the number or value of payment messages that the system can release and settle.

(2) MINIMUM CURRENT SUPPLEMENTAL POSITIONS. No payment message will be released if the decreases to be recorded for the Sending Participant through the operation of Rule 13(b) would cause its current supplemental position to be less than zero (“minimum current supplemental position”).

(3) MINIMUM COMBINED POSITION. No payment message will be released if the decreases to be recorded for the Sending Participant through the operation of Rule 13(c) _(1)_ would cause its combined position to be less than zero (“minimum combined position”).

(f) WITHDRAWALS FROM THE PREFUNDED BALANCE ACCOUNT; FUNDING PARTICIPANTS’ OBLIGATION.

<!-- page 19 -->

(1) WITHDRAWALS FROM THE CURRENT SUPPLEMENTAL POSITION.

(A) A Participant may request the Clearing House as agent for all of the Funding Participants to transfer funds from the prefunded balance account to that Participant in an amount up to the lesser of (i) the Participant’s current supplemental position, or (ii) the sum of all supplemental transfers it has made up to the time of its request less any amount that has already been transferred to the Participant under this section (its “default withdrawable amount”).

(B) A Participant may request and the Clearing House in its sole discretion may agree to allow the Participant to be enabled to transfers funds from the prefunded balance account to that Participant in an amount up to the Participant’s current supplemental position (its “expanded withdrawable amount”). If the Clearing House in its sole discretion determines that (i) a Participant that is enabled for the expanded withdrawable amount is not managing its payment activity and liquidity consistently with system guidelines, it may disable the previously enabled Participant such that the Participant will be limited to the Participant’s default withdrawable amount, or (ii) the enablement of expanded withdrawable amounts is negatively impacting the safe and efficient operation of CHIPS, it may restrict the time period in the CHIPS day during which enabled Participants may request withdrawal of their expanded withdrawable amounts or temporarily or permanently limit all Participants to the default withdrawable amount. The Clearing House may limit all or some enabled Participants to the default withdrawable amount on an intraday basis, if it determines in its sole discretion that such action is needed to ensure the safe and efficient operation of CHIPS, including in the event of a Participant failure.

(C) A request to withdraw either a default withdrawable amount or an expanded withdrawable amount must be in a form and delivered in a manner prescribed by the Clearing House in accordance with Rule 8.  The Clearing House is authorized to act on such a request if it receives and has an opportunity to act on the request before the commencement of the end-of-day closing procedure described in Rule 13(d).  If the request is for an amount that is greater than the Participant’s default withdrawable amount or expanded withdrawable amount, as applicable to the Participant at the time the Clearing House receives the instruction, the Clearing House will notify the Participant that the request is invalid.

(2) NO OTHER WITHDRAWALS. Except as provided for under Rule 12(f)(1), no Participant has any right to demand funds from the

<!-- page 20 -->

prefunded balance account and the Clearing House will not act on any request from a Participant to withdraw funds from the prefunded balance account.

(3) FUNDING PARTICIPANTS’ OBLIGATION. (A) The obligation to pay the withdrawable amount provided for under Rule 12(f)(1) is owed by all Funding Participants jointly, becomes due and payable only upon receipt by the Clearing House of a request for a withdrawal that meets the requirements of Rule 12(f)(1), and is payable solely by the instruction of the Clearing House as agent on behalf of all Funding Participants and solely from the balance in the CHIPS prefunded balance account.

(B) A Participant’s current combined position, less its withdrawable amount, at any point in time represents the amount that is to become due to that Participant following the close of business on that day contingent on the event that no additional payment messages to or from that Participant are released and settled.  The obligation to pay this amount, when and if it becomes due, is owed by all Funding Participants jointly and is payable solely by the instruction of the Clearing House as agent on behalf of all Funding Participants and solely from the balance in the CHIPS prefunded balance account.

## **13. SETTLEMENT.**

- (a) RELEASE METHODOLOGY.

(1) CHIPS will use a methodology for controlling the release of payment messages that has the following characteristics:

(A) The methodology will be reasonably designed to ensure that:

(i) no Participant’s current primary position is either less than its minimum current primary position or, except during the end-of-day closing procedures provided for in Rule 13(c), more than its maximum current primary position;

(ii) the sum of the current primary positions of all Participants remains the same following the release as it was before the release;

(iii) no Participant’s current supplemental position is less than its minimum current supplemental position;

```
18
```

<!-- page 21 -->

(iv) the sum of the current supplemental positions of all Participants remains the same following the release as it was before the release;

(v) no Participant’s combined position is less than its minimum combined position; and

(vi) if a Participant has designated a portion of its current supplemental position as its reserved supplemental position under Rule 12(c)(3), CHIPS will not use the reserved supplemental position to settle:

(I) nonpriority payment messages; or (II) preferred payment messages if the Participant has any unreleased urgent payment messages

(B) The methodology will also be reasonably designed to release:

(i) urgent payment messages before preferred payment messages and preferred payment messages before nonpriority payment messages; and

(ii) payment messages that share the same priority designation in the order in which they were received, although these sequences may be varied depending on the mix of payment messages in each priority designation and the current positions of the Sending and Receiving Participants or to increase the number or value of payment messages that can be released and settled before the close of the System for delivery of payment messages

(2) The methodology may release a payment message as soon as it has been delivered by the Sending Participant or hold it in storage for release at a later time.

(3) The methodology may include individual release of payment messages, bilateral netting and release of payment messages, multilateral netting and release of Payment messages, or any combination of these.

(4) From time to time the methodology used by CHIPS may be adjusted as part of continuing efforts by the Clearing House to increase the number or value of payment messages that can be released and settled before the close of the System for delivery of payment messages.

(5) The Clearing House shall have exclusive discretion in the choice and operation of the methodology, and no Participant shall have any claim against the Clearing House based on the choice or operation of the methodology.

(b) INTRADAY SETTLEMENT PROCEDURES.

<!-- page 22 -->

Payment messages released before the close of the System for the delivery of payment messages will be settled in accordance with this Rule 13(b).  Payment messages released after the close of the System for the delivery of payment messages will be settled in accordance with Rule 13(c).

(1) INDIVIDUAL RELEASE. If a payment message is released individually, CHIPS will decrease the Sending Participant’s current primary position or current supplemental position or both (a Participant’s “current positions”) by amounts that total the amount of the payment message and increase the Receiving Participant’s current positions by amounts that are equal to the decreases in the Sending Participant’s corresponding current positions.  The release of the payment message and the recording of these entries shall be deemed to be effective simultaneously.  Settlement with respect to the payment message is complete when the System has recorded the decreases in the Sending Participant's current positions and the increases in the Receiving Participant’s current positions.  Completion of settlement constitutes final settlement of that payment message and final discharge and payment of the Sending Participant’s obligation to pay the amount of the payment message to the Receiving Participant.

(2) BILATERAL NETTING AND RELEASE.  If a payment message is released in a batch that consists of one or more payment messages from a Participant (“First Participant”) as a Sending Participant to another Participant (“Second Participant”) as a Receiving Participant and one or more payment messages from the Second Participant as a Sending Participant to the First Participant as a Receiving Participant, the obligation of the First Participant to pay the Second Participant for the amount of any payment messages in the batch that the First Participant is sending to the Second Participant will be netted by setting off and applying the obligation of the Second Participant to pay the First Participant for the amount of any payment messages in the batch that it is sending to the First Participant. The balance remaining from this netting is referred to as the “bilateral net balance.”  The current positions of each Participant with payment messages in the batch will be decreased by amounts that total the amount of each payment message in the batch for which it is the Sending Participant and, for each payment message for which it is the Receiving Participant, increased by amounts that are equal to the decreases in the Sending Participant’s corresponding current positions.  As a result of these entries, the current positions of the Participant whose bilateral net balance is positive will be increased by an amount equal to the amount of the bilateral net balance and the current positions of the Participant whose bilateral net balance is negative will be decreased by the amount of the bilateral net balance.  The release of these payment messages, the netting of these obligations, and the recording of these entries shall be deemed to be effective simultaneously.  Settlement with respect to all payment messages

<!-- page 23 -->

in the batch is complete when the System has recorded the decreases and increases of the amounts of the payment messages in the batch to the current positions of the Participants.  Completion of settlement constitutes final settlement of all payment messages in the batch and final discharge and payment of the obligations of each Participant as a Sending Participant to pay the amount of each payment message in the batch that is released to the other Participant as a Receiving Participant.

(3) MULTILATERAL NETTING AND RELEASE.  If a payment message is released in a batch that includes payment messages to or from three or more Participants, the obligation of each Participant to pay the amount of each payment message sent by it as a Sending Participant in the batch to another Participant as a Receiving Participant will be netted by setting off and applying against the Sending Participant’s obligation the right of the Sending Participant to receive payment from the Receiving Participant of the amount of any other payment message sent to the Sending Participant by the Receiving Participant in the batch.  The balance resulting from this netting equals the bilateral net balance between each pair of Participants.  The bilateral net balance of obligations owed by each Sending Participant to each Receiving Participant with respect to payment messages in the batch will be netted by setting off and applying against that balance the bilateral net balance of obligations owed to the Sending Participant by other Participants who have payment messages sent through CHIPS in the batch.  The balances resulting from this netting are referred to as the “multilateral net balances.”  The current positions of each Participant with payment messages in the batch will be decreased by amounts that total the amount of each payment message in the batch for which it is the Sending Participant and increased in respect of payment messages for which it is the Receiving Participant by amounts that are equal to the decreases in the Sending Participant’s corresponding current positions.  As a result of these entries, the current positions of a Participant whose multilateral net balance is positive will be increased by the amount of its multilateral net balance and the current positions of a Participant whose multilateral net balance is negative will be decreased by the amount of its multilateral net balance. The release of these payment messages, the netting of these obligations, and the recording of these entries shall be deemed to be effective simultaneously.  Settlement with respect to all payment messages in the batch is complete when the System has recorded the decreases and increases of the amounts of the payment messages in the batch to the current positions of the Participants.  Completion of settlement constitutes final settlement of all payment messages in the batch and final discharge and payment of the obligation of each Participant as a Sending Participant to pay the amount of each payment message in the batch that is released to another Participant as a Receiving Participant.

<!-- page 24 -->

(c) END-OF-DAY CLOSING PROCEDURE.

(1) INITIAL CLOSING, NETTING, AND RELEASE.  Immediately following the close of the System for the delivery of payment messages, CHIPS will net, set off, and release as many of the payment messages that remain in storage as possible using the procedures described in Rule 13(b), except that CHIPS will combine the current primary position and the current supplemental position of each Participant into the Participant’s combined position and will apply no limits to the Participant’s combined position other than the minimum combined position.  Settlement with respect to all payment messages released as part of this procedure is complete when the System has recorded the decreases and increases to the current combined positions.  Completion of settlement constitutes final settlement of all payment messages released as part of this procedure and final discharge and payment of the obligation of a Participant as a Sending Participant to pay the amount of each payment message released as part of this procedure to another Participant as a Receiving Participant.

(2) CALCULATION OF CLOSING POSITIONS.  If any payment messages remain in storage following the procedures described in Rule 13(c)(1), CHIPS will calculate a multilateral net balance for all Participants based on the payment messages in storage without actually releasing any of those payment messages.  The resulting multilateral net balance for each Participant will be combined with that Participant’s current combined position to calculate the amount referred to herein as the Participant’s “closing position.”  If a Participant’s closing position is a negative number, it is the Participant’s “closing position requirement.”  Immediately following this calculation, the Clearing House will prepare and send to each Participant an "Initial End-of-Day Balance Report” showing its closing position.  The Initial End-of-Day Balance Report of each Funding Participant shall also show the closing position of each Participant for which it has been designated Funding Participant.

(3) FINAL PREFUNDING, NETTING, AND RELEASE. Each Participant with a closing position requirement will be given 30 minutes from the time that the Clearing House sent the Initial End-of-Day Balance Reports to pay the amount of its closing position requirement by transferring funds finally and irrevocably to the prefunded balance account in the amount of its closing position requirement.  These funds transfers may be sent directly by the Participant itself or indirectly through another financial institution that has an account at a Federal Reserve Bank.

(A) FULL FINAL PREFUNDING.

(i) If each of the transfers referred to in the first sentence of Rule 13(c)(3), above, are made, all of the payment messages that remain in storage will be netted, set

<!-- page 25 -->

off, and released using the procedures described in Rule 13(b)(3) except that CHIPS will combine the current primary position and the current supplemental position of each Participant into the Participant’s combined position and will apply no limits to the Participant’s combined position other than the minimum combined position.  The release of these payment messages, the netting of these obligations, and the recording of these entries shall be deemed to be effective simultaneously.  Settlement with respect to all payment messages released as part of this procedure is complete when the System has recorded the decreases and increases to the current combined positions.  Completion of settlement constitutes final settlement of all payment messages released as part of this procedure and final discharge and payment of the obligations of a Participant as a Sending Participant to pay the amount of each payment message released as part of this procedure to another Participant as a Receiving Participant.  A Participant’s current combined position resulting from the release of any payment messages and recording of the entries made pursuant to this procedure is the Participant’s final position.

(ii) Immediately after the release of all payment messages remaining in storage, the Clearing House will transfer from the prefunded balance account to the account of each Funding Participant whose final position is greater than zero funds in the amount of its final position and to each Funding Participant that has been designated by a Nonfunding Participant whose final position is greater than zero funds in the amount of the Nonfunding Participant’s final position.  The total of the funds transfers made to the Participants under this Rule 13(c)(3)(A)(ii) shall equal the balance in the prefunded balance account.

(B)

PARTIAL FINAL PREFUNDING.

(i) If one or more of the transfers referred to in the first sentence of Rule 13(c)(3), above, has not been made within 30 minutes of the time that the Clearing House sent the Initial End-of Day Balance Reports or within such time as directed by the Chief Executive Officer, or is made in an amount that is less than the closing position requirement of the Participant for which it was made, the current combined position of each Participant whose closing position requirement has been paid completely or partially will be increased by the amount so paid, and the Clearing House will

```
23
```

<!-- page 26 -->

net, set off, and release as many of the payment messages that remain in storage as is possible using the procedures described in Rule 13(b), except that CHIPS will combine the current primary position and the current supplemental position of each Participant into the Participant’s combined position and will apply no limits to the Participant’s combined position other than the minimum combined position, and taking account of the additions to the current combined positions.  Settlement with respect to all payment messages released as part of this procedure is complete when the System has recorded the decreases and increases to the current combined positions.  Completion of settlement constitutes final settlement of all payment messages released as part of this procedure and final discharge and payment of the obligations of a Participant as a Sending Participant to pay the amount of each payment message released as part of this procedure to another Participant as a Receiving Participant.  A Participant’s current combined position resulting from the release of any payment messages and recording of the entries made pursuant to this procedure is the Participant’s final position.

(ii) Any payment message remaining in storage following the netting, set-off, and release of any payment messages as provided for in this Rule 13(c)(3)(B) shall expire as of the time of the calculation of the final positions, and the Clearing House shall notify the Sending Participant of the expiration under Rule 13(d).  Expiration of a payment message shall be effective as the cancellation of the payment message by the Sending Participant.

(iii) After all payment messages have been released or have expired, the Clearing House will transfer from the prefunded balance account to the account of each Funding Participant whose final position is greater than zero funds in the amount of its final position and to each Funding Participant that has been designated by a Nonfunding Participant whose final position is greater than zero funds in the amount of the Nonfunding Participant’s final position. The total amount of the funds transfers made to the Participants under this Rule 13(c)(3)(B)(iii) shall equal the balance in the prefunded balance account.

(d) NOTICE OF UNRELEASED PAYMENT MESSAGES.

<!-- page 27 -->

The Clearing House shall promptly notify the Sending Participant identifying any payment message that has not been released because it has expired under Rule 13(c)(3)(B)(ii) or any payment message that will not be released because it has been deleted from storage by the Chief Executive Officer pursuant to Rule 2(a).

## **14. RELATIONSHIPS PURSUANT TO CHIPS PREFUNDED BALANCE ACCOUNT AGREEMENT.**

- (a) CHIPS PREFUNDED BALANCE ACCOUNT AGREEMENT.

On September 28, 2000, the Clearing House and the Federal Reserve Bank of New York entered into a CHIPS Prefunded Balance Account Agreement, which, among other things, requires each Funding Participant to indemnify and hold harmless FRBNY from any Claim (as defined in the CHIPS Prefunded Balance Account Agreement).  In the CHIPS Prefunded Balance Account Agreement, each Funding Participant’s pro rata responsibility for a Claim equals the proportion of the average daily CHIPS usage of that Funding Participant and all Participants for which it has been designated as Funding Participant to the average daily CHIPS usage of all Participants.

- (b) CONTINGENCY BANK.

From time to time the Clearing House will designate a Funding Participant to receive the transfer of funds from the prefunded balance account in accordance with the CHIPS Prefunded Balance Account Agreement, if funds remain in the account after 6:45 p.m. or such other times as may be agreed to by the Clearing House and the Federal Reserve Bank of New York from time to time.  This Funding Participant is hereinafter referred to as the “Contingency Bank”<sup>2</sup> .  In accordance with the CHIPS Prefunded Balance Account Agreement and the Custody Agreement referred to below, the Contingency Bank, as custodian, will hold funds as a special deposit on its books in the name of the Clearing House for the joint benefit of all the Funding Participants.  The Contingency Bank and the Clearing House, acting as agent for all the Funding Participants, will enter into a custody agreement (the “Custody Agreement”) with such changes as may be agreed upon from time to time by the Contingency Bank and the Clearing House, acting in its sole discretion, but with notice to the Funding Participants within five business days after any such change is effected.  Each Funding Participant hereby authorizes the Clearing House to act as such Funding Participant’s agent in entering into the Custody Agreement and any changes thereto, and in observing the terms thereof and performing the obligations of the Clearing House thereunder.  Any investment of such funds shall be for the account of the owners of such funds and at the sole

> `2 In the Prefunded Balance Account Agreement the Contingency Bank is referred to as the 6:45 p.m. bank.`

<!-- page 28 -->

risk of such owners.  For purposes of this Rule 14(b), the “owners” of the funds shall be those Funding Participants that would receive the funds in accordance with these Rules.

(c) INDEMNITY OF CONTINGENCY BANK. Each Participant jointly and severally agrees to indemnify and to hold harmless the Contingency Bank from any loss, liability, or expense suffered by the Contingency Bank arising from its acts or omissions in connection with the receipt, holding, investment, or disbursement of such funds in accordance with the Custody Agreement (including, but not limited to, reasonable attorneys’ fees and expenses of litigation) except for losses, liabilities, and expenses arising from the willful failure of the Contingency Bank to comply with the terms of the Custody Agreement.  Any loss, liability, or expense suffered by the Contingency Bank is referred to herein as a "loss."

(d) DEFENSE OF ACTIONS.

The Prefunded Balance Account Agreement authorizes Funding Participants to undertake the defense of actions brought against FRBNY if certain conditions are met.  If the defense of any such action is undertaken, the Managing Board is hereby authorized to require all Funding Participants to provide FRBNY with the indemnity referred to in the Prefunded Balance Account Agreement.  Any indemnity required to be given by all Funding Participants pursuant to this Rule 14 (d) is herein referred to as an “indemnity.”

(e) PAYMENT OF CLAIMS AND INDEMNITIES; CONTRIBUTIONS. If a Funding Participant makes any payment to FRBNY as a result of a Claim or in respect of an indemnity or a Participant makes a payment to the Contingency Bank in respect of a loss (including, without limitation, in each such case, a payment resulting from the failure of another Participant to make a similar payment), each other Participant (a “Contributing Participant”) shall pay to the Participant making the payment (the “Paying Participant”) promptly on demand that portion of the Paying Participant’s payment that is equal to the proportion of the average daily CHIPS usage of the Contributing Participant to the average daily CHIPS usage of all Participants.  If one or more Participants fails to make such payments as are required by the first sentence of this Rule 14(e) (each, a “Defaulting Participant”), the obligations thereunder of the Contributing Participants to the Paying Participant shall be determined without regard to the average daily CHIPS usage of the one or more Defaulting Participants.  Each Defaulting Participant shall be liable to each other Participant, including the Funding Participant, in the amount by which such other Participant’s payment was increased as a result of the Defaulting Participant’s failure to make payment, plus interest thereon for each day of such failure at a rate equal to one percent above the effective rate for federal

<!-- page 29 -->

funds as published on a daily basis by FRBNY for such day.  In the event that any such payments are to be made pursuant to this Rule 14(e) to a Paying Participant, the Clearing House will attempt to calculate the net obligation of each Participant to each other Participant with the objective of limiting the actual number of payments made.  For purposes of the Rule 14(e), “average daily CHIPS usage” means the average daily CHIPS usage during the 30-calendar day period preceding the date on which a Claim (as referred to in Rule 14(a)) or a loss (as referred to in Rule 14(c)) or an acknowledged Claim covered by an indemnity (as referred to in Rule 14(d)) is alleged to have accrued or occurred.

## (f) SET OFF.

A Participant including a Funding Participant may obtain any amount owing to it from a Participant, including a Funding Participant pursuant to this Rule 14 by charging the Participant’s account on its books.

## (g) CONSENT.

Each Participant hereby consents to the provisions of Appendix A of the Prefunded Balance Account Agreement, including, without limitation, the furnishing by a Funding Participant of the debit or credit position of the Participant to FRBNY.

## **15. NO LIABILITY.**

## (a) GENERAL RULE.

Except as provided in Rule 16, the Clearing House shall have no liability whatsoever to any Participant or any other person for any loss, liability, or expense suffered by such Participant or person arising from the Clearing House’s acts or omissions in connection with the System (a “loss”), including, without limitation, a loss resulting directly or indirectly from a failure to store, release, authenticate, or otherwise process a payment message or administrative message; from the design or operation of the formula for calculating the opening position described in Rule 12(b)(1); from the choice or operation of the release methodology described in Rule 13(a); from an error caused by the System; from a Participant’s use of a Service Provider; or from the release of a Participant’s internal account numbers contained on the CHIPS Name and Address File.  If, notwithstanding the first sentence of  this Rule 15, the Clearing House is found liable for a loss or an action or proceeding is brought alleging that the Clearing House should be liable for a loss, each Participant (including any Participant suffering or alleging a loss) agrees (in the proportion set forth below) to indemnify and to hold harmless the Clearing House from any loss arising from such finding, action, or proceeding (including, but not limited to, attorneys’ fees and expenses of litigation).  Pursuant to its indemnity, each Participant shall pay to the Clearing House promptly on demand that portion of the Clearing House’s loss that is equal to the proportion of the average daily CHIPS

<!-- page 30 -->

usage as described in Rule 15(b)) of such Participant to the average daily CHIPS usage of all Participants.  If one or more Participants fail to make any such payment (each a “Defaulting Participant”), the obligations hereunder of the remaining Participants shall be determined without regard to the average daily CHIPS usage of the one or more Defaulting Participants.  Each Defaulting Participant shall be liable to each other Participant in the amount by which such other Participant’s payment or payment obligation was increased as a result of the Defaulting Participant’s failure to make payment, plus interest thereon for each day of such failure at a rate equal to one percent above the effective rate for federal funds as published on a daily by FRBNY for such day.

## (b) TIME PERIOD FOR MEASURING AVERAGE DAILY CHIPS USAGE.

The time period for measuring average daily CHIPS usage in Rule 15(a) shall be the 30 calendar days preceding the date on which the Clearing House has determined a loss occurred.

## **16. FRAUDULENT TRANSFERS.**

## (a) BANK ORIGIN.

Any loss incurred due to a fraudulent transfer originating at a Participant shall be borne by such Participant.

## (b) SYSTEM ORIGIN.

The Clearing House will use commercially reasonable efforts to procure a standard financial institution bond and a computer crime policy to cover its operations.   In the event of an occurrence that the Clearing House considers in its sole discretion is the type that should be covered by the financial institution bond and/or the computer crime policy, the Clearing House may, in its sole discretion, submit a proof of loss to the appropriate carrier. Upon request from the Clearing House, each Participant shall fully and timely cooperate in the Clearing House’s preparation and submission of any proof of loss to the appropriate carrier.  In the event the Clearing House receives payment on the proof of loss, the Clearing House will transfer some or all of such payment to any Participant(s) sharing in such loss in a proportion deemed appropriate by the Clearing House’s Managing Board. Any loss incurred by a Participant that is not paid (i) because the Clearing House received payment on the proof of loss and the loss exceeds the amount that the Clearing House’s Managing Board allocated to the Participant, or (ii) for any other reason shall be borne pro rata by each Participant based on its average daily CHIPS usage for the 30-calendar day period preceding the proof of loss to the appropriate carrier.

<!-- page 31 -->

The Clearing House assumes no obligation to undertake any legal action against any carrier in the event payment under the proof of loss is denied, in whole or in part.

Nothing in this Rule 16(b) waives or modifies the limitation of liability set forth in Rule 15, nor is the rule intended to create any liability on the part of the Clearing House where none otherwise exists, except to the extent of a payment on a proof of loss under the computer crime insurance or financial institution bond coverage described in this section.  Any liability of the Clearing House under this Rule 16(b) is strictly limited to the amount paid by the relevant insurance carrier on a proof of loss.

## **17. EMERGENCIES.**

In the event of an emergency, including, but not limited to, severance of communications between the Clearing House computer and one or more Participants, failure or disruption of the System’s computer operations, or any other emergency, transactions and the operations of CHIPS shall be handled in accordance with the decisions of the Chief Executive Officer.  Without limiting the discretion of the Chief Executive Officer, he may:

   - (a) extend the hours of operation of the System;

   - (b) extend the time for completing the final prefunding, netting, and

- release;

(c) obtain payment of a Participant’s closing position requirement under Rule 13 by directing FRBNY to debit the Participant’s account on its books (or to cause another Reserve Bank to debit the Participant’s account on such other Reserve Bank’s books) in the amount of the Participant’s closing position requirement and crediting the amount to the prefunded balance account;

(d) upon determining that the Fedwire Funds® Service or the FedLine® access channels are unavailable to support CHIPS, direct that prefunding, supplemental funding, prefunding of closing position requirements, and transfer of funds in the amount of positive final positions under Rules 12 and 13 shall be carried out through the National Settlement Service and the terms of Operating Circular 12, as applicable to the circumstances and as described in Administrative Procedure 6, until the Fedwire Funds Service or Fedline access channels are restored.  For the avoidance of doubt, for purposes of this emergency authority the National Settlement Service includes the service’s business continuity procedures;

(e) upon determining that CHIPS has suffered a data loss or data corruption that prevents it from determining final positions under Rule 13, invoke emergency ledger restoration procedures as described in Administrative Procedure 9;

(f) upon determining that CHIPS has suffered a data loss, data corruption, or other cybersecurity event that causes the sum of final positions under Rule 13 to

<!-- page 32 -->

be different than the balance in the prefunded balance account, invoke emergency out of balance correction procedures under Administrative Procedure 9A.

(g) disconnect any Participant or several or all from CHIPS pending resolution of the problem;

(h) direct such other action as he may deem necessary. Unless the Chief Executive Officer shall direct otherwise, Participants shall also follow the procedures set forth in the CHIPS Administrative Procedures that apply upon the occurrence of certain events.

## **18. TIME SCHEDULES.**

The hours stated for performance by the Clearing House are for guidance only and may be varied from time to time by the Chief Executive Officer for any reason whatsoever.

## **19. PARTICIPANT REQUIREMENTS.**

- (a) GENERAL REQUIREMENTS.

   - (1) A depository institution may become a Participant if:

   - (A) it carries on the business of a depository institution

   - from an office located in the United States of America,

(B) the office in the United States of America is subject to regulation by a federal or state depository-institution regulatory authority,

(C) it is a “financial institution” within the meaning of § 402(9) of the Federal Deposit Insurance Corporation Improvement Act of 1991, 12 U.S.C. § 4402(9),

(D) it shall transmit payment messages to and receive payment messages from the System only through an Electronic Access Method that meets the requirements of Rule 6, and

(E) it shall maintain primary and back-up data centers required by Rule 7.

For purposes of this subdivision, the term “depository institution” includes a “depository institution” as defined in section  402(6) of the Federal Deposit Insurance Corporation Improvement Act of 1991, 12 U.S.C. § 4402(6); a private banker licensed under Article IV of the New York Banking Law; and a foreign bank within the meaning of § 1(b) of the International Banking Act of 1978, 12 U.S.C. § 3101.

(2) Each Participant must have access to sources of credit and liquidity sufficient to enable it to pay promptly each day its opening position requirement and its closing position requirement and must be able to manage its operations in a manner that will not delay or complicate the prompt and efficient operation of the System.  The Clearing House may evaluate a Participant’s or an applicant’s access to sources of credit and

<!-- page 33 -->

liquidity by reference to a rating of the Participant or applicant by a recognized ratings agency selected by the Chief Executive Officer.

(b) FOREIGN BANK PARTICIPATION. If a branch or agency of a foreign bank that meets the applicable requirements of Rule l9(a) applies to become a Participant the foreign bank must also agree that the obligations incurred by the branch or agency pursuant to and in accordance with these Rules are the legal, valid, and binding obligations of the foreign bank as well as the branch or agency in the United States and are enforceable against the foreign bank, acting through its principal office, as well as the branch or agency.

(c) TERMINATION OR SUSPENSION. A Participant’s status as a Participant or a Funding Participant may be terminated or suspended at any time by the Chief Executive Officer.  Such termination or suspension shall be effective unless and until it is countermanded by action of the Managing Board.

(d) CHANGE OF NAME, FORM OF ORGANIZATION, OR CONTROL. A Participant must inform the Chief Executive Officer, in writing on its letterhead, signed by a senior officer, of any proposed change in its name, form of organization, charter, insured or uninsured status, or in the direct or indirect control of such Participant, at least 31 days before the change becomes effective, unless the change is due to the resolution of the Participant by the FDIC or other government resolution authority in which case notice must be given as soon as practicable.  For purposes of this Rule 19, "control" of a Participant changes if:

(1) a person acquires control of the Participant or its parent within the meaning of § 2(a)(2)(A) or (B) of the Bank Holding Company Act, 12 U.S.C. § 1841 (a)(2)(A) or (B), with the Participant being deemed a bank and the person (whether an individual, corporation, or other entity) acquiring control being deemed a company for purposes of such section;

(2) the Participant or its parent merges or consolidates with another bank or company and the shareholders of the Participant or its parent own less than 60 per cent of the surviving or resulting bank or company;

(3) the Participant must file a notice with the Board of Governors of the Federal Reserve System pursuant to § 211.24(a)(4)(i) of Regulation K, 12 C.F.R. §  211.24(a)(4)(i); or

(4) the Managing Board or the Chief Executive Officer determines that a person has acquired a controlling influence over the Participant or its parent.

(e) RE-EVALUATION IN CHANGE OF CONTROL SITUATIONS.

<!-- page 34 -->

Upon receiving a notice from a Participant of a proposed change in its direct or indirect control, the Chief Executive Officer will cause the Participant’s continued status on CHIPS (and, if relevant, status as a Funding Participant) to be evaluated by the Clearing House.

(f) SUSPENSION FOR FAILURE TO PROVIDE NOTICE OF CHANGE IN CONTROL. Failure to inform the Chief Executive Officer of a change in name, direct or indirect control _,_ or form of organization in accordance with Rule 19(d) may result in the Participant’s termination or suspension from the System by the Chief Executive Officer.

- (g) DOCUMENTS AND INFORMATION REQUIRED.

At his discretion, the Chief Executive Officer may require such documents and information as he may deem necessary or desirable from a Participant in connection with any such change in name, form of organization, charter, insured or uninsured status, or direct or indirect control.

- (h) MANDATORY TESTS AND CONTINGENCY CAPABILITIES.

(1) At his discretion, the Chief Executive Officer may, upon reasonable notice, require Participants to (i) participate in such tests involving the System at such times as he may deem necessary or desirable and (ii) take timely actions, such as installing software updates, to ensure the confidentiality, integrity, and availability of the System. If a Participant fails to comply with any such requirement, it may be suspended from the System by the Chief Executive Officer.

(2)  Each Participant must have reasonable contingency capabilities with respect to its CHIPS operations, including the ability to fund its primary opening position and any final prefunding requirement in a timely manner based on information available through the CHIPS internet channel or provided in a verbal communication from a representative of the Clearing House to a contact that the Participant has designated as a contact for funding-related matters.

(i) FUNDING PARTICIPANT CRITERIA. (1) To be eligible as a Funding Participant, a Participant must meet the following criteria:

- (A) The Participant must meet the criteria established in the

- CHIPS Prefunded Balance Account Agreement, i.e., it must be a foreign bank, Edge or agreement corporation, or depository institution and have an account on the books of a Federal Reserve Bank.

(B) The Participant must be able to send and receive “online” funds transfers on Fedwire.

If a Participant meets the above criteria and wishes to apply to become a Funding Participant, the Participant shall submit an executed agreement in

<!-- page 35 -->

the form required by the CHIPS Prefunded Balance Account Agreement to FRBNY and forward a copy to the Clearing House.

(2) If a Funding Participant fails to pay promptly its opening or closing position requirement, the Chief Executive Officer may cause the status of the Participant on the System to be reviewed and may order the Participant to cease acting as a Funding Participant.

(3) Without prejudice to the Clearing House’s ability to terminate or suspend a Participant under Rule 19(c), if a funding arrangement between a Non-Funding Participant and a Funding Participant is not enabling prompt funding of the Non-Participant’s opening position and closing position requirement, the Clearing House may review the funding arrangement and may require the Non-Funding Participant to make alternate funding arrangements.

- (j) COMPLIANCE WITH SANCTIONS LAWS

The U.S. Treasury Department’s Office of Foreign Assets Control (OFAC) administers economic sanctions that may require rejecting or blocking, and reporting, of transactions involving interests of target countries, entities and persons.  Each Participant is responsible for establishing an OFAC compliance program that is risk-based and includes screening of the Participant’s customers and screening of Payment Messages against OFAC published lists of sanctioned countries, entities and persons.

## **20. AUDIT RIGHTS AND VENDOR MANAGEMENT**

- **(a)** GENERAL AUDIT RIGHTS OF PARTICIPANTS

   - (1) The Clearing House will cooperate with Participants and assist Participants in meeting their responsibilities to regulatory authorities to conduct audits on the Clearing House as operator of CHIPS.  The Clearing House will regularly make available to Participants such materials as are reasonably relevant to a Participant’s regulatory obligations to audit third parties.

   - (2) In addition to the information made available by the Clearing House above, the Clearing House will host, no less than two times per year, CHIPS Audit Review Sessions.  Each Participant may attend any or all of the CHIPS Audit Review Sessions. To the extent a Participant requires any additional audits, such audits shall be conducted in accordance with Rule 20 (b).

- **(b)** INDIVIDUAL AUDIT RIGHTS

<!-- page 36 -->

In the event that any Participant reasonably requires information or audits beyond the information and audits provided above, including the CHIPS Audit Review Sessions, TCH will cooperate with such Participant in facilitating such additional reasonable audits as the Participant may require, subject to the following requirements.

   - (1) The Participant shall notify the Clearing House in writing that the Participant or its designee requests to conduct an audit at least thirty (30) days in advance of the date that the Participant requests the audit begin, and shall specify the scope of the information sought and the specific purpose of the audit.  The audit shall be conducted during normal business hours for the facility at which the audit is to occur and shall be coordinated with the Clearing House to minimize disruption to the Clearing House’s business operations.

   - (2) All individual Participant audits shall relate to CHIPS, shall be reasonable in scope and duration, and shall not last more than three business days.

   - (3) The individual audit shall be performed by the Participant’s employees or a mutually agreed upon third party approved by the Clearing House, which approval shall not be unreasonably delayed, conditioned, or withheld, it being understood that the Participant (and its representatives and third parties involved in any audit) may be required to execute the Clearing House’s standard confidentiality agreement in advance of performing any audit.

   - (4) The Participant shall be responsible for its own expenses incurred in connection with any such audit, and the Participant shall reimburse the Clearing House for any costs or expenses incurred by the Clearing House (including internal costs and expenses) in preparing for and supporting the Participant’s audit.

- **(c)** OTHER VENDOR MANAGEMENT REQUESTS

   - (1) In addition to the audit rights provided in this Rule, the Clearing House will cooperate with  reasonable  requests for information and materials to assist Participants with their vendor management obligations. The Clearing House in its sole discretion will determine the method for providing such information and materials to Participants.

   - (2) To the extent a Participant’s vendor management requests, whether for information, materials or any other form of inquiry or request, requires the Clearing House to expend material internal or external resources, as

<!-- page 37 -->

determined in the Clearing House’s sole discretion, such Participant shall be responsible for reimbursing the Clearing House in accordance with a standard reimbursement rate and methodology determined by the Clearing House.

## **21. SYSTEM INQUIRY AND REPORTS.**

- (a) SYSTEM INQUIRY.  A Participant may obtain from the System information regarding the aggregate value of payment messages sent by and sent to any other Participants (i) as of the time of the inquiry for the current business day and (ii) as of the close of business of the immediately preceding business day.  A Participant may obtain from the System information regarding each unreleased payment message that has been delivered to the System for release to the inquiring Participant as of the time of the inquiry.  Inquiries and responses under this rule shall conform to the format specifications adopted under Rule 8.

- (b) REPORTS. In addition to standard, daily reports generated to effectuate daily CHIPS activity, The Clearing House may provide reporting services that (i) analyze aggregate CHIPS activity; (ii) summarize or analyze a Participant’s CHIPS activity; or (iii) compare a Participant’s CHIPS activity to aggregated and anonymous CHIPS activity of other Participants.

## **22. CHIPS ADMINISTRATIVE PROCEDURES.**

The CHIPS Administrative Procedures, as may from time to time be in effect, are deemed to be incorporated herein and to be a part of these Rules.

## **23.  FINAL CLEARING GUIDELINES.**

The Clearing House will establish guidelines to monitor the total value of all payment messages delivered to CHIPS for storage and release that remain unreleased following the initial closing, netting, and release described in Rule 13(c)(1).  Such guidelines will be established using the procedure described in Administrative Procedure No. 14.  The Clearing House will monitor compliance with these guidelines on a daily basis.  At the request of the Chief Executive Officer each Participant must furnish information to the Clearing House describing the circumstances that resulted in the value of CHIPS payment messages exceeding a guideline.

<!-- page 38 -->

## **ADMINISTRATIVE PROCEDURES CLEARING HOUSE INTERBANK PAYMENTS SYSTEM (CHIPS)**

_(As Amended Through June 4, 2026)_

**INDEX**

Administrative Procedure No. 1 Administrative Procedure No. 2 Administrative Procedure No. 3 Administrative Procedure No. 3A

Administrative Procedure No. 4

Administrative Procedure No. 5

Administrative Procedure No. 6

Administrative Procedure No. 7

Administrative Procedure No. 8

Administrative Procedure No. 9 Administrative Procedure No. 9A Administrative Procedure No. 10

Administrative Procedure No. 11

Administrative Procedure No. 12 Administrative Procedure No. 13 Administrative Procedure No. 14

Administrative Procedure No. 15

Use of System Following a Breakdown Errors Other than System Caused Return of Funds Use of System to Request or Provide Additional Instructions; Service

Messages Emergency Procedures; Designated Receiver Qualification of Payment Messages; Authorization to Pay Identified Party Contingency National Settlement Service Arrangement

Payment Instructions Requesting “Phone, Wire, or Cable Advice” via CHIPS Guidance for Requesting Emergency Extensions of CHIPS Cutoff Emergency Ledger Restoration Emergency Correction of Out of Balance Alternate Communication of Released Payments

Arrangements between Non-Funding Participants and Funding Participants Hours of Operation Alternate Routing of CHIPS Payments Procedure for Establishing Final Clearing Guidelines

Amendments to the CHIPS Rules and Administrative Procedures

```
36
```

<!-- page 39 -->

## **No. 1**

## **Use of the System Following a Breakdown**

Whenever the System becomes operational after a breakdown, it shall be the duty of all Participants in using the System after such breakdown to ensure that the CHIPS facilities are utilized in accordance with any special procedures set forth in the _CHIPS Systems and Operations Manual_ or as otherwise required from time to time by the Clearing House.

## **No. 2**

## **Errors Other than System**

All types of errors not covered by CHIPS Rule 15 are to be referred to the appropriate rules prevalent in the New York marketplace on adjustment of payments made in error; provided, that any two Participants may by written agreement adopt inter se any alternative compensation rules which may apply to claims relating to such errors arising after and while such agreement is in effect.

## **No. 3**

## **Return of Funds**

Whenever the System is used for the return of funds, such return, regardless of dollar amount, should be qualified by using the appropriate Universal Identification number in the appropriate receiving party field.  When funds are being returned on the day of receipt, the Participant returning the funds should use Universal Identification number 200111 (Same-Day Return of Funds); when the funds are being returned on a subsequent day, the Participant returning the funds should use Universal Identification Number 302333 (Previous-Day Return of Funds). A payment message returning funds should also contain the following information about the original, unapplied payment message:

- (1) Payment sequence number;

- (2) Date (required only for a previous day’s return of funds); (3) Name of the Sending Participant’s customer; and (4) Reason for return.

**No. 3A**

## **Use of the System to Provide Additional Instructions**

Participants have the option of using the System to request or provide additional information or instructions regarding released payment messages.  CHIPS has established structured computer formats for administrative messages known as service messages to expedite and simplify these communications. Some service messages will include offers of indemnity pursuant to applicable compensation rules.  Service messages do not physically alter the record of the original payment message in the CHIPS data base, but request the recipient of the service message to take additional action regarding the related payment

<!-- page 40 -->

message. Each Participant must maintain information linking service messages to payment messages.

**No. 4**

## **Emergency Procedures; Designated Receiver**

(a) _Emergency Procedures._ If the Chief Executive Officer declares that the System is closed because of an operational failure or some other emergency, a Participant (herein “sending participant”) that wishes to send a payment order to another Participant (herein “receiving participant”) may send the payment order by Fedwire to the receiving participant’s Designated Receiver as listed in the current “Schedule of Designated Receivers" published from time to time by the Clearing House. The Designated Receiver (if other than the Participant itself) will notify the receiving participant that it has received a payment order for it. The availability of this arrangement shall not preclude the sending and the receiving participants from making other arrangements for transferring funds during the emergency which are mutually satisfactory to them.

- (b) _Designated Receiver._ (1) A Designated Receiver may be (i) the Participant itself, (ii) the Funding Participant designated under Rule

- 12(a)(1), or (iii) any other Participant.

Each Participant must select a Designated Receiver and, if it selects a Designated Receiver other than itself, provide the Clearing House with a letter from the selected Designated Receiver in which the Designated Receiver acknowledges that it agrees to perform the obligations of a Designated Receiver for that Participant under this Procedure.  The Clearing House will publish the designations received from Participants in the “Schedule of Designated Receivers. **”**

(2) A Participant may select a new Designated Receiver by giving 30 days' advance written notice to the Chief Executive Officer. A Participant may not select a new Designated Receiver more than twice in any 12-month period.

(3) A Designated Receiver may cease acting as Designated Receiver for a Participant by giving 30 days' advance written notice to the Chief Executive Officer. Upon receipt of this notice, the Chief Executive Officer will notify the affected Participant, who will be required to select another Designated Receiver in accordance with paragraph (b)(l) of this Administrative Procedure No. 4. A Participant that is listed in the “Schedule of Designated Receivers” as Designated Receiver for another Participant shall continue

<!-- page 41 -->

to be the other Participant’s Designated Receiver until the new designation is published in a subsequent “Schedule of Designated Receivers.”

## **No. 5**

**Qualification of Payment Messages; Authorization to Pay Identified Party**

(a) _Fully Qualified Payment Messages._ A “fully qualified” payment message is a payment message in which the Sending Participant has identified the party who is to be paid by, or whose account is to be credited at, the Receiving Participant by supplying, in the appropriate “CHIPS Lookup” field, one of the following:

(1) A CHIPS Universal Identification number (“UID”) as assigned under CHIPS Rule 9; or

(2) A SWIFT Address (“SWIFT ID”) or a Bank Identification Code    (“BIC”) as assigned by the Society for Worldwide Interbank Financial Telecommunication (“S.W.I.F.T.”); or

(3) An internal account number as assigned by the Receiving Participant.

If a fully qualified payment message is sent, the Receiving Participant is authorized to credit the account identified in the “CHIPS Lookup” field.

(b) _Partially Qualified Payment Message._ A “partially qualified” payment message is a payment message that is not a fully qualified payment message but that identifies an account number to be credited at the Receiving Participant by both (i) an appropriate field tag as provided in the message formats adopted pursuant to CHIPS Rule 8 and (ii) the identifier component “D” in the case of a number identifying an internal account number at the Receiving Participant or the identifier component “B” in the case of a SWIFT ID or a BIC. A Receiving Participant that receives a partially qualified payment message is authorized to credit the account at the Receiving Participant identified by the account number regardless of any other information contained in the payment message that may identify the party to be credited.

(c) _Unqualified Payment Message._ An “unqualified” payment message is a payment message that is not a fully qualified payment message or a partially qualified payment message.

(d) _Inability to Apply Funds as Authorized._ If a Receiving Participant cannot apply the funds in accordance with CHIPS Rule 10 or this Administrative Procedure No. 5, it should act in accordance with CHIPS Administrative Procedure No. 3.

<!-- page 42 -->

(e) _Release of Information._ The use of fully qualified payment messages and partially qualified payment messages and of the CHIPS Name and Address File is encouraged to facilitate increased automation of payment processing.  In order to enable Sending Participants to fully or partially qualify payment messages more readily, each Participant authorizes the Clearing House to release the internal account numbers and other related information supplied by the Participant for the CHIPS Name and Address File to any other Participant. In addition, each Participant authorizes the Clearing House to make publicly available on a web site or by other means that the Clearing House considers appropriate, information from the Name and Address File, including the name, address, and UID of each account that is assigned a UID, and for banks that are listed in the Name and Address File, the name of each Participant that has advised the Clearing House that it can be attached to the UID (i.e., that it has an account relationship with the listed bank), excluding, however, the internal account number or similar form of access number or access code of any party listed in the Name and Address File.  At its option, and as it deems appropriate, the Clearing House may update and distribute the CHIPS Name and Address File, or any part thereof, to Participants on microfiche, magnetic tape, hard copy, or any other medium.  Each Participant receiving another Participant’s internal account numbers appearing on the CHIPS Name and Address File is required (i) to provide adequate security measures in order to maintain the confidentiality of such internal account numbers appearing on the CHIPS Name and Address file, (ii) not to disclose or use any such internal account numbers appearing on the CHIPS Name and Address file for any purpose other than to qualify payment messages as contemplated by the CHIPS Rules and Administrative Procedures or as required by law, and (iii) to indemnify and hold harmless the Clearing House and each Participant supplying any such internal account numbers from any loss (including attorneys’ fees and expenses of litigation) resulting from the breach of clauses (i) or (ii) above.

## **No. 6**

## **Contingency National Settlement Service Arrangement**

- (a) General

   - If the Fedwire Funds® Service or Fedline® access channels are unable to support CHIPS activity, the CEO may direct that the National Settlement Service (NSS) will be used in lieu of the Fedwire Funds Service to carry out (i) initial, supplemental, and final prefunding and (ii) transfer of funds in the amount of positive final positions under Rules 12 and 13, as applicable under the circumstances and as deemed appropriate by the CEO.  Upon such direction the Clearing House, as NSS agent of each CHIPS Participant, will submit NSS files to the Federal Reserve Bank of New York as described in this Administrative Procedure.

<!-- page 43 -->

- (b) CHIPS Funding

   - Files that carry out funding will debit the Federal Reserve account of Participants or their Funding Participant for their opening position requirement, supplemental funding, and closing position requirement, as applicable, and credit the prefunded balance account for the total amount that was debited from Participant accounts. Upon receiving confirmation from the Federal Reserve Bank of New York that an NSS file has successfully processed, the Clearing House shall make records in the system for each Participant whose Federal Reserve Account was debited as if the Clearing House had received a Fedwire Funds service advice of credit for the amount of their prefunding.

   - (i) A Participant whose funding is provided by another Participant during normal CHIPS operations may indicate to the Clearing House, using forms or procedures specified by the Clearing House, that it will fund for itself when NSS is being used for funding and payout activities under this procedure.  Such a Participant must also have previously agreed to the terms of the CHIPS Prefunded Balance Account Agreement. For purposes of this administrative procedure such a Participant will be referred to as an “NSSOnly Funding Participant” and will be treated as a Funding Participant.

   - (ii) Each Participant will indicate to the Clearing House, using forms or procedures specified by the Clearing House, whether it wants its opening position requirement to be in the overnight initial funding file (expected to be approximately 9 p.m.) or the morning initial funding file (expected to be approximately 8 a.m.) in the event the Fedwire Funds® service is unable to support initial prefunding. Notwithstanding a Participant’s preference to provide its opening position requirement in the overnight initial funding file or the morning initial funding file, the time at which the Participant’s opening position requirement is funded through an NSS file will be subject to the circumstances and timing of the Fedwire Funds® service disruption. Each Participant’s opening position requirement, or, as applicable, its predetermined opening position, as reflected in the most recent report the Clearing House provided under Rule 12(b)(1)(A), will be the amount debited from their or their Funding Participant’s Federal Reserve account.

   - (iii)If a Participant elects to provide supplemental funding, it (or its Funding Participant) will instruct the Clearing House as to the amount of supplemental funding it wishes to provide, using the procedures described in subsection (d) of this procedure.  The instructed amount will be debited from the Participant or its Funding Participant’s Federal Reserve account.

   - (iv)Each Participant’s closing position requirement (if any) and the amount that will be debited from their or, subject to subsection (f), their Funding Participant’s Federal Reserve account, will be debited in the amount stated in the Initial End-of-Day Balance Report under Rule 13(c)(2).

<!-- page 44 -->

- (c) End of Day Pay Out

   - Files that transfer funds in the amount of positive final positions will debit the prefunded balance account for the entire amount of the balance in the account and credit the Federal Reserve account of Participants or their Funding Participant in the amount of their individual, positive final position (if any) as stated in their End of Day Balance Report under Rule 13(c)(2).

- (d) Procedures for instructing supplemental funding.

   - (i) If supplemental funding will be carried out through the contingency NSS arrangement, the Clearing House will send an operations bulletin to all Participants informing them that the Clearing House will send a supplemental funding file and the time by which instructions for supplemental funding must be received and confirmed in order for a Participant to provide supplemental funding.  Generally, Participants will have an hour between the time the operations bulletin is sent and the deadline by which supplemental funding instructions must be received and confirmed.

   - (ii) The Clearing House will only accept instructions for supplemental funding for a Non-funding Participant from the Non-funding Participant’s Funding Participant.

   - (iii)Participants that wish to provide supplemental funding for themselves or a Non-funding Participant for which they fund must send an email to an email address designated in the operations bulletin with the amount of their supplemental funding and the CHIPS Participant identification number of the Participant whose ledger position should be credited for the supplemental funding.  The email must be sent from a person whom the Participant has previously identified to the Clearing House as authorized to provide such instructions and must copy at least one other contact that has been previously identified to the Clearing House as a person authorized to provide instructions.  The Clearing House will confirm the instruction by sending a responding email with copy to all persons who were copied in the instructing email.

   - (iv) The Clearing House will not act on a supplemental funding instruction if (i) the instructing email is received after the deadline provided in the operations bulletin for instructing supplemental funding; (ii) the instructing email is received from a person whom the Participant has not previously identified as authorized to provide supplemental funding instructions<sup>3</sup> ; (iii) the instructing email does not copy at least one other contact that has been previously identified as a person authorized to instruct supplemental

> `3 The Clearing House will not disclose who a Participant’s authorized contacts are to a person who attempts to instruct supplemental funding and is not authorized to do so.`

<!-- page 45 -->

funding; or (iv) any person that has been previously identified as authorized to instruct supplemental funding sends an email prior to the deadline provided in the operations bulletin that cancels or attempts to amend the supplemental funding instruction.

- (e) Disclosures regarding supplemental funding

   - (i) No withdrawal of supplemental position.  The Clearing House will not support withdrawals of supplemental position, as described in Rule 12(f)(1), when it is using the NSS contingency arrangement.

   - (ii) Risk of error.    Due to the manual creation of NSS supplemental funding files based on email instructions as described in subsection (d), the Clearing House may make an error in the file that results in a debit to a Participant’s (or its Funding Participant’s) Federal Reserve account that is greater or lesser than the amount of supplemental funding the Participant (or its Funding Participant) instructed and a corresponding entry on the CHIPS ledger that results in greater or lesser supplemental position than the Participant (or its Funding Participant) intended. Participants have no obligation to provide supplemental funding and should consider the risk of potential error by the Clearing House when determining whether to provide supplemental funding when the NSS contingency arrangement is in use.

- (f) Procedures for Funding Participants to Decline Final Prefunding for their Nonfunding Participants.

   - (i) If a Non-funding Participant has a closing position requirement, the Funding Participant that provides funding for the Non-Funding Participant will have 30 minutes from the time CHIPS sends out the Initial End-of-Day Balance Report to decline to provide funding in the amount of the NonFunding Participant’s closing position requirement in the NSS final funding file (“decline final funding for its Non-funding Participant”).

   - (ii) If the Funding Participant wishes to decline final funding for its NonFunding Participant, it must do so by verbal instruction from a person previously identified to the Clearing House, using forms or procedures specified by the Clearing House, as authorized to decline final funding for its Non-funding Participant.  The Funding Participant is responsible for calling a customer support representative of the Clearing House to provide its instruction and the Clearing House will also attempt to contact a Funding Participant’s authorized person by phone call, if an authorized person has not called the Clearing House 15 minutes after the Initial End-of-Day Balance Report has been sent to the Funding Participant.

   - (iii) If the Clearing House does not receive a verbal instruction from a Funding Participant’s authorized person to decline final funding for its Non-funding Participant within 30 minutes from the time CHIPS sends out the Initial End-of-Day Balance Report, then the NSS Final Funding File will debit the

<!-- page 46 -->

Funding Participant’s Federal Reserve account in the amount of its Nonfunding Participant’s closing position requirement.

   - (iv) If an authorized person for the Funding Participant provides a verbal instruction to the Clearing House to decline final funding for its NonFunding Participant within 30 minutes from the time CHIPS sends out the Initial End-of-Day Balance Report, then the NSS Final Funding File will not debit the Funding Participant’s Federal Reserve account in the amount of its Non-funding Participant’s closing position requirement and the Clearing House will follow its partial final prefunding procedures in Rule 13. The Clearing House has no duty to inform the Non-funding Participant if its Funding Participant declines final funding for the Non-Participant.

   - (v) For the avoidance of doubt, an NSS Only Funding Participant will provide its own funding during use of the NSS arrangement, including any closing position requirement. Hence, the procedure described in this subsection (f) will not be applicable if an NSS Only Funding Participant has a closing position requirement.

- (g) Schedule for NSS files

   - The schedule below sets forth the expected times that the Clearing House would send NSS files.  Depending upon the circumstances of the incident, the Clearing House may determine to send a different number of files or send files at different times than as described below.  The times and numbers of NSS files will be communicated to Participants in operation bulletins during the incident.

|Opening<br>Position<br>(Initial Funding File)|Requirement|Outage exists at 9pm. One NSS<br>initial funding file as close to 9pm as<br>possible but generally no later than<br>10 p.m.  If the Fedwire Funds Service<br>is still unavailable at 8 a.m., a second<br>NSS initial funding file soon after 8<br>a.m.|
|---|---|---|
|||Alternatively, the Fedwire Funds<br>Service opens at 9 p.m. but has an<br>outage after 9 p.m. and before 9 a.m.<br>Assuming that initial funding by the<br>CHIPS participants that are active<br>overnight has already occurred, one<br>NSS file for funding at 8 a.m. that<br>would include all CHIPS participants<br>that had not completed initial funding<br>at the time of disruption.  If initial<br>funding by CHIPS participant that|

<!-- page 47 -->

||are active overnight has not already<br>occurred, schedule will be the same<br>as if the outage exists at 9 p.m.|
|---|---|
|Supplemental Funding File|Two supplemental funding NSS files;<br>one at approximately 10 a.m. and a<br>second file at approximately 4 p.m.<br>However, depending on the timing<br>and circumstances of the incident, the<br>Clearing House may submit the<br>afternoon supplemental funding NSS<br>file earlier in the day.|
|Closing Position Requirement (Final<br>Funding File)|One NSS file shortly following the<br>close of CHIPS.|
|Transfer of Final Positive Position<br>(Final Payout File)|One NSS file shortly following the<br>completionof thefinal fundingfile.|

- (h) Review of CHIPS position following NSS files. The Clearing House will send an operations bulletin upon the successful completion of each NSS funding file. Participants should check their CHIPS ledger position(s) and/or their Federal Reserve accounts following each NSS file and inform the Clearing House through the phone number or email address provided in the operations bulletin if there has been an error in the amount funded or paid out by the NSS file.

**No. 7**

**Payment Instructions Requesting “Phone, Wire, or Cable Advice” via CHIPS**

A Sending Participant that sends a payment message containing instructions to advise the beneficiary by telephone, wire, or cable that does not adhere to the message formats adopted pursuant to CHIPS Rule 8 indemnifies and agrees to hold harmless a Receiving Participant from and against all claims, demands, losses, liabilities, or expenses (including reasonable legal fees, costs, and disbursements of counsel) suffered by the Receiving Participant as a result of its failure to advise the beneficiary in accordance with the instructions, but the Sending Participant shall not be liable for consequential damages to the Receiving Participant unless such damages would be imposed in the absence of this indemnity.

## **No. 8**

## **Guidance for Requesting Emergency Extensions of CHIPS Cutoff**

Extensions will not be granted except in unusual circumstances. A request by a Participant for an extension of CHIPS cutoff past the time specified in Administrative Procedure No. 12 must be telephoned to the Chief Executive Officer by a senior official of

<!-- page 48 -->

the requesting Participant (Vice President or above). Any Participant may continue to store and release payment messages during the extension period.

No request for an extension will be considered unless the requesting Participant can give assurances that:

(1) Internal computer systems affecting Electronic Access Methods are, or have been for an extended period, inoperative or inaccessible.  The location of a primary or back-up computer shall not be a valid reason for requesting an extension of CHIPS cutoff.

(2) There is a reasonable probability that the operating problem can be corrected if CHIPS is extended.

(3) Senior management has carefully considered the request, weighed the effect of an extension against the value of the payment messages that otherwise would remain unsent, and concluded that an extension is necessary for the benefit of all of the Participants on the System and not just necessary for the benefit of the requesting Participant. In this connection, the Participant will be asked to state the estimated number of payment messages yet to be processed, the estimated dollar value of the payment messages, and the estimated time needed to complete the outstanding payment messages. In arriving at a judgment that an extension is required for the benefit of all Participants, consideration should be given to whether the dollar amount unpaid could greatly increase the volatility in the federal funds market or hamper another Participant’s ability to make settlement.

Participants are expected to so order their CHIPS activity that the normal day’s work load will not artificially peak immediately preceding the time the System closes. Participants should know well before cutoff time that they can complete sending their payment messages before the scheduled cutoff. The System will monitor the number of payment messages released and their dollar amount prior to 9:00 A.M. and the number of extensions requested.

Any serious systems problem having the potential to generate a request for an extension must be reported immediately and as early in the day as possible to the Clearing House. Early notification will permit Clearing House personnel to suggest remedial action and will mark the length of time a Participant has experienced operating difficulties.

The Chief Executive Officer shall have the sole authority to extend the cutoff time for the System. He must advise the Federal Reserve Bank of New York, at the earliest time possible, of an intention to extend and of any delay this might cause in making settlement over the Fedwire.

```
46
```

<!-- page 49 -->

## **Emergency Ledger Restoration**

- (a) Upon determining that CHIPS has suffered a data loss or data corruption that prevents it from determining final positions under Rule 13, the CEO may invoke emergency ledger restoration set forth in this procedure. If the procedures are invoked, the Clearing House will provide an operations bulletin or other communication informing all Participants that they must provide information for each Receive Notification message they received from CHIPS during a specified time period (such information the “Released Payment Data” and such period the “Restoration Period”), the deadline for providing the information (the “Deadline”), and the manner and format by which the information must be provided.

   - i. During the emergency event the Clearing House will consult with the CHIPS Business Committee in establishing the Deadline and take into consideration the degree of effort required by Participants to provide the Released Payment Data, the extent to which Participants are familiar with the manner and format of providing the Released Payment Data, and the length of the Restoration Period.

- (b) For purposes of these emergency ledger restoration procedures, CHIPS Payment Messages that were released during the Restoration Period are not released for purposes of Rules 12 and 13 unless they are provided to the Clearing House in the Released Payment Data by the Deadline.  A Receiving Participant has no claim against any or all Funding Participants as the joint owners of the Prefunded Balance Account for any part of the balance of the account that equates to the amount of a payment that was not released for purposes of Rules 12 and 13.

- (c) The Clearing House may issue technical specifications for the format in which the Released Payment Data must be provided, including any required data fields.

- (d) The Clearing House will determine a final position for each Participant based on (i) the last known combined position of each Participant as stored in CHIPS records prior to the Restoration Period, (ii) records of Fedwire<sup>®</sup> Funds payments sent to and from the prefunded balance account during the Restoration Period based on records generated by the Fedwire Funds Service or obtained from the Federal Reserve Banks<sup>4</sup> , and (iii) the Released Payment Data the Clearing House receives from Participants by the Deadline.  The Clearing House will not consider any other information in its determination of final positions.

> `4 In the event that the National Settlement Service (see Administrative Procedure 6) was used during the Restoration Period, the Clearing House will consider records created by the National Settlement Service.`

<!-- page 50 -->

- (e) The final positions determined for each Participant under these emergency ledger restoration procedures will determine the amount (if any) that will be paid to each Participant as provided in Rule 13(c)(3).  The Clearing House’s determination of final positions under this procedure does not limit a Receiving Participant’s right under section 4-A-402 of the New York Uniform Commercial Code to receive payment from a Sending Participant for a Payment Message it received from CHIPS that was not released for purposes of Rules 12 and 13.

- (f) The Clearing House will provide one or more reports to each Participant detailing the CHIPS messages it included in its calculation of final positions under subsection (e).

## **No. 9A**

## **Emergency Correction of Out of Balance**

- (a) This procedure is designed to enable the Clearing House to pay out funds from the prefunded balance account to Participants when the balance in the account is not equal to the sum of final positions due to emergency circumstances. Nothing in this procedure (i) changes legal rights and obligations of Participants under Article 4-A of the New York Uniform Commercial Code or other applicable law with respect to payments they sent or received through CHIPS, or (ii) relieves the Clearing House of liability for matters that it would be liable for under the CHIPS Rules.

- (b) If the sum of final positions for all Participants that the Clearing House calculates under Rule 13(c)(3) or subsection (e) of Administrative Procedure 9 does not equal the balance in the prefunded balance account, the following procedures will be used to address the difference between the sum of final positions and the account.

   - i. If the balance in the prefunded balance account is greater than the sum of final positions, the Clearing House will use available records to attribute the difference to (i) supplemental funding that a Participant sent to the prefunded balance account but was not credited to a Participant’s supplemental position, and/ or (ii) a withdrawal of supplemental funding that was debited from a Participant’s supplemental position but not paid out from the prefunded balance account. Based upon this attribution the Clearing House will adjust the final positions of the Participants to reflect the supplemental funding that was not credited or paid out.

   - ii. If the balance in the prefunded balance account is less than the sum of final positions and the Clearing House has records that enable it to attribute any or all of the difference to Payment Messages that CHIPS released that, notwithstanding Rule 13(a)(1)(A), caused the primary, supplemental, or combined position of one or more Sending Participants to be less than zero,

<!-- page 51 -->

each such Sending Participant must send funds to the prefunded balance account (directly or through its Funding Participant) in the amount by which the difference can be attributed to its negative position.

   - iii. The Clearing House will provide records and reports to evidence its attribution of any difference in the balance in the prefunded balance account and the sum of final positions to Participants whose final positions are adjusted under subsection (b)(i) or that are required to provide additional funding under subsection (b)(ii).

   - iv. Unless the Clearing House is otherwise directed by its Managing Board to work with those Participants whose final positions cannot be fully paid from the balance in the prefunded account to find a different means of addressing the matter, if the balance in the prefunded balance account is less than the sum of final positions and the Clearing House is unable to attribute any or all of the difference to Payment Messages that CHIPS released, the amount of the difference that cannot be attributed will be apportioned among all Participants in the same manner as a loss that the Clearing House is held liable for under Rule 15.  Each Participant (directly or through its Funding Participant) must pay into the account the Participant’s apportioned share of the difference.

   - v. Any amounts paid into the prefunded balance account pursuant to subsection (b)(ii) or (b)(iv) of this procedure will be used to complete pay out from the account to Participants that have a final position that is greater than zero.

   - vi. The Clearing House will establish and communicate a deadline for paying an amount owed under subsection (b)(ii) or (b)(iv) of this procedure. In establishing the deadline the Clearing House will consider the circumstances of the emergency and the need for Participants to review the records and reports provided under subsection (b)(iii). If one or more Participants fails to pay an amount owed under subsection (b)(ii) or (b)(iv) of this procedure by the deadline (each such Participant, a “Nonpaying Participant”), the total of the unpaid amount will be apportioned among each Participant other than the Nonpaying Participants as if the amount was a loss under Rule 15 and all other Participants will have claims against the Nonpaying Participants as described in Rule 15 for Defaulting Participants.

- (c) If the Clearing House is unable to address the difference between the balance in the prefunded account and the sum of final positions prior to the close of the Fedwire Funds third party window on the Fedwire Funds day that the emergency occurred, then the balance in the prefunded balance account will be either transferred to the Contingency Bank, as provided in Rule 14(b), or held in the prefunded balance

<!-- page 52 -->

account or another account at the Federal Reserve Bank of New York, as provided in section 6 of the CHIPS Prefunded Balance Account Agreement until the balance can be paid out in accordance with the CHIPS Rules and these procedures.

**No. 10**

## **Alternate Communication of Released Payments**

If, after the end of day procedures are performed, the Clearing House is notified by a Participant or determines, that the Participant was unable to receive notifications<sup>5</sup> from the CHIPS system of payment messages that the system released to the Participant or released for the Participant due to the unavailability of the Participant’s usual communication channel for such information, the Clearing House will make available copies of the notifications through CHIPS Web, as specified in CHIPS technical documentation. If a Participant has not set up access to CHIPS Web, TCH will make the information available through an alternate secure electronic communication channel.<sup>`6`</sup>

If the Participant has notified the Clearing House that it was unable to receive information about released payment messages, the Participant shall identify which released payment messages the Clearing House must provide information about. So long as the Clearing House follows the direction of the Participant with respect to the information that must be made available, the Clearing House shall fulfill any obligation it has to deliver information about released payment messages.

If the Participant has not notified the Clearing House and the Clearing House has determined that the Participant was unable to receive notifications through its usual communication channel, the Clearing House shall seek to contact the Participant to determine which released payment messages the Clearing House must provide information about. If the Clearing House is unable to contact the Participant, the Clearing House will send information about all payment messages released to it or released for it from the time at which the Participant’s usual communication channel was last available.

A Participant may also request that the Clearing House provide information about payment messages released to it or released for it for reasons other than the unavailability of the Participant’s usual communication channel.

Participants are encouraged to set up access to CHIPS Web for alternate communication of released payments and other contingency purposes.

> `5 The CHIPS system notifies a Participant of payments released to it by` <u>`sending Receive Notifications (pacs.008, pacs.009, or pacs.004). The system notifies a Participant of payments released for it by sending a Resolver Notice (pacs.002 with Response Code 31).`</u>

```
6 Currently TCH uses secure email as its alternate secure electronic
communication channel.
```

<!-- page 53 -->

The Clearing House may require Participants to test their ability to receive alternate communication of released payments as provided in this procedure.

Participants must have procedures in place to appropriately manage the risk of duplicate payment processing that arises from receiving information about released payment messages through the alternate communication channel.

For the avoidance of doubt, the Clearing House’s acts or omissions under this Administrative Procedure are acts or omissions in connection with the System and fall under Rule 15.

**No. 11**

## **Arrangements between Non-Funding Participants and Funding Participants**

_(a) Change of Funding Participant._ Except as otherwise authorized by the Chief Executive Officer, a Participant may

- (i) designate a new Funding Participant only once in any 180-day period and only upon giving at least 30 days’ advance written notice to the Chief Executive Officer; and

(ii) cease acting as a Funding Participant for a Non-Funding Participant only upon giving at least 30 days’ advance written notice to the Chief Executive Officer.

(b) _Funding Delays._ In the event a Non-Funding Participant’s funding of its opening position or closing position requirement is delayed, the Non-Funding Participant’s Funding Participant will serve as the Clearing House’s primary point of contact.  The Clearing House’s operations staff will contact the Funding Participant to find out why funding is delayed and determine what actions are being taken to fund.

**No. 12**

## **Hours of Operation**

(a) _Opening Hours._ Subject to CHIPS Rule 18, the System will open for the delivery, storage, release, and receipt of payment messages at 9:00 P.M. for payment messages with a value date of the next banking day.  Participants may begin to transfer funds in the amount of their opening position requirements beginning at 9:00 P.M. for the next banking day. These transfers should be completed no later than 9:00 A.M. each banking day.

(b) _Orderly Flow of Payment Messages._ Participants are expected to so order their CHIPS activity that the flow of payment messages through the System will not be impeded and payment messages delivered by other Participants can be released by CHIPS on a timely basis.  Unless all Participants connect to the System on a timely basis and begin delivering payment messages as payments messages are received, the release methodology of CHIPS Rule 13(a) may unfairly delay and restrain a Participant that has delivered payment messages from having its payment

<!-- page 54 -->

messages released promptly and orderly before the scheduled cutoff time.  To reduce the likelihood of these delays, the following general guidelines are established: Each Participant should deliver a volume of payment messages before 12:00 noon each day equal to (i) 70 per cent in number and (ii) 60 per cent in dollar amount of the total payment messages delivered by it that day.  The Clearing House will monitor compliance with these guidelines by each Participant.  Each Participant must furnish information to the Clearing House at the request of the Chief Executive Officer describing the circumstances that cause any failure to meet these guidelines. Upon review of such circumstances, TCH may determine that the Participant’s failure to meet the guidelines is acceptable because such failure is due to the Participant’s geographic location, low volume of payments, or other reasonable circumstance and is not negatively impacting the flow of payment messages through the System.

(c) _Closing Hours._ Except for extensions granted under CHIPS Rule 17 or otherwise in accordance with the CHIPS Rules and Administrative Procedures, the System will close for the delivery by Participants of payment messages at 6:00 P.M.

**No. 13**

## **Alternate Routing of CHIPS Payments**

Participation in CHIPS does not relieve any Participant of the obligation, in the normal course, to receive payments through other means from other Participants after the close of CHIPS.  Participants must be in a position to receive payments by Fedwire or other means prior to the cutoff established for such method of payment.

**No. 14**

## **Procedure for Establishing Final Clearing Guideline**

There is a system-level guideline established to monitor the total value of payment messages that remain unreleased each day after the initial closing, netting, and release described in Rule 13(c)(1) (Total Value of Unreleased Payment Messages).  When the Total Value of Unreleased Payment Messages exceeds one per cent of the total value of all payment messages released during the day, each Participant who sent payment messages to CHIPS that (i) remain unreleased after the initial closing, netting, and release described in Rule 13(c)(1) and (ii) together constitute ten per cent or more of the Total Value of Unreleased Payment Messages must furnish information to the Clearing House at the request of the Chief Executive Officer describing the circumstances that resulted in the Total Value of Unreleased Payment Messages exceeding the guideline.  The Clearing House will monitor compliance with this guideline on a daily basis and report this activity to the CHIPS Business Committee at the quarterly meetings.

**No. 15**

## **Amendments to the CHIPS Rules and Administrative Procedures**

<!-- page 55 -->

This Administrative Procedure describes how changes to the CHIPS Rules and Administrative Procedures are made and how participants can take part in that process.

(a) RULEMAKING AUTHORITY _._ (1) Section 3.4 of The Limited Liability Company Agreement of The Clearing House Payments Company L.L.C. (LLC Agreement) provides that The Clearing House’s Managing Board “shall have authority to establish, amend, repeal or restate from time to time the rules and regulations under which any Payment System will be conducted.”   By-law 3.9 of The Clearing House’s by-laws provides that the Managing Board may establish one or more “business committees” relating to each of The Clearing House’s payment systems and other lines of business, and section 3.4 of the LLC Agreement authorizes the Managing Board to delegate its authority make, amend, or repeal the rules governing a payment system to the business committee that relates to the relevant payment system.

(2) The Managing Board has established the CHIPS Business Committee and approved a charter to govern that committee, which states in part that the committee’s responsibilities include establishing, amending, repealing, or restating any of the CHIPS Rules and Administrative Procedures.  Thus the CHIPS Business Committee has authority to change the CHIPS Rules and Administrative Procedures.

(b) PARTICIPANT OPPORTUNITIES FOR INPUT. The Clearing House strongly encourages participants to become actively engaged in the process of improving CHIPS, and welcomes any suggestions for changes to the CHIPS Rules and Administrative Procedures.  Participants should send suggestions for changes to the CHIPS Rules or Administrative Procedures to the CHIPS Product Manager.

(c) EVALUATION OF SUGGESTED CHANGES. Suggested changes to the CHIPS Rules and Administrative Procedures are evaluated by Clearing House staff and may be referred to a subcommittee of the CHIPS Business Committee.  If the proposed change is judged to have merit, the staff will forward the proposal to the CHIPS Business Committee. The decision of whether to approve the proposal ultimately rests with the Business Committee.

(d) IMPLEMENTATION PERIOD.

(1) A key consideration regarding the implementation of any new rule is when it will take effect.  There can be no hard and fast rules for this.  Some changes, for example, those mandated by regulation or to correct a serious risk issue that has arisen, must be done immediately; others, especially those that require changes in bank operations or technology, must be given a longer lead time to allow the participants to comply with the change.

<!-- page 56 -->

(2) As a general rule, if a change will require participants to change their operating procedures or technology, the change will take place no sooner than one year after the change is announced to allow participants to make the required alterations and test the changes during one or more of the quarterly CHIPS tests. In any case, the implementation date will be announced when notice of the change is announced to participants.

(e) INFORMING PARTICIPANTS OF RULES CHANGES.  Once a change to the CHIPS Rules and Administrative Procedures has been approved, a notice will be sent to all participants by broadcast E-mail.  The announcement will also direct participants to the location on the CHIPS web site where the amended Rules and Administrative Procedures will be posted.
