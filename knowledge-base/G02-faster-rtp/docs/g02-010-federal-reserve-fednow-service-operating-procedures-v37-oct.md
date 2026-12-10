---
document_id: g02-010
title: Federal Reserve — FedNow Service Operating Procedures v3.7 (Oct 2026)
group: G02
group_title: Faster & Real-Time Payments
also_in:
- G10
- G14
source: Federal Reserve Financial Services
regulator: FRB
jurisdiction: US
doc_type: guideline
tier: 1A
status: in-force
effective_date: 2026-10
licence: public
source_url: https://www.frbservices.org/wp-content/uploads/101326-fednow-service-operating-procedures.pdf
format: pdf
page_count: 127
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 41dcac79c1b7b44b956bddd9166dbc75cd209e9d84daeced3ff1fda05d32abe8
converter: pymupdf4llm/2.0
tags:
- fednow
- fraud
- frb
- g02
- guideline
- iso20022
- liquidity
- us
---

# Federal Reserve — FedNow Service Operating Procedures v3.7 (Oct 2026)

> **Publisher:** Federal Reserve Financial Services · **Jurisdiction:** US · **Type:** guideline · **Tier:** 1A · **Status:** in-force · **Date:** 2026-10  
> **Source:** <https://www.frbservices.org/wp-content/uploads/101326-fednow-service-operating-procedures.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 127 · **Original:** [g02-010-federal-reserve-fednow-service-operating-procedures-v37-oct.pdf](../originals/g02-010-federal-reserve-fednow-service-operating-procedures-v37-oct.pdf)  
> Operational detail: ISO 20022 message flows, RFP, liquidity management transfers, fraud controls (transaction limits, negative lists), 24x7x365 ops

---

<!-- page 1 -->

**signoffraudPagination**

**eiatioAPIs**

**_FedNow_**<sup>**_®_**</sup> **_Service Operating Procedures_**

October 2026 Version 3.7

<!-- page 2 -->

- © 2022-2026 Federal Reserve Banks.

The FedNow<sup>®</sup> Service Operating Procedures provide operational details for the FedNow Service. The Federal Reserve Banks may change these Operating Procedures at any time and will endeavor to provide at least 30 days’ prior notice for material changes. The terms governing the FedNow Service will govern to the extent of any inconsistency between these Operating Procedures and those terms. The Financial Services logo, “FedNow,” “Fedwire” and “FedLine” are service marks of the Federal Reserve Banks. A list of marks related to financial services products that are offered to financial institutions by the Federal Reserve Banks is available at FRBservices.org/terms. “ISO<sup>®</sup> 20022” is a registered service mark of the International Organization for Standardization.”MyStandards” is a registered trademark of SWIFT.

- Other marks identified in this document are trademarks of their respective holders. Use of them does not imply any affiliation or endorsement.

<!-- page 3 -->

# **Table of Contents**

|Tabl|<br>e of Contents  … 3|
|---|---|
|1.|<br>FedNow Service Terms … 5|
|2.|<br>Introduction … 6|
|3.|<br>Anti-Money Laundering and Sanctions Compliance  … 8|
|4.|<br>General … 9|
|5.|Participant and FedNow Service Availability Expectations  … 12|
|6.|FedNow Service Funds Transfer Business Day Rollover (FedNow Service Cycle Day Rollover)  … 15|
|7.|Message Signing … 18|
|8.|FedNow Service Profiles Overview  … 21|
|<br>8.1.|<br>FedNow Participant Profiles  … 24|
|<br>8.2.|<br>Authorized Connection Profile … 32|
|<br>8.3.|<br>How to Configure or Request Profile Changes  … 36|
|<br>8.4.|<br>FedNow Profile Considerations (Service Providers and Multiple Profiles) … 37|
|9.|FedNow Interface on FedLine Solution Overview  … 41|
|10.|Risk Mitigation  … 41|
|10.1|.<br>Financial Institution Net Send Limit  … 41|
|10.2|.<br>Fraud Mitigation Tools … 41|
|10.3|.<br>Fraud Mitigation Tools - Participant Negative List … 42|
|10.4|.<br>Fraud Mitigation Tools - Account Activity Thresholds  … 45|
|10.5|<br>Fraud Mitigation Tools – Network Intelligence  … 45|
|11.|Fraud Reporting … 46|
|12.|Request for Payment Warranties and Expectations … 47|
|13.|FedNow Service Messaging … 50|
|14.|System Messages  … 56|
|14.1|.<br>Participant Broadcast Message (admi.004)  … 56|

<!-- page 4 -->

|14.2.|FedNow Service Broadcast Messages (admi.004)  … 62|
|---|---|
|14.3.|FedNow Participant List (admi.998)  … 64|
|14.4.|Signed-Off Participant List … 66|
|14.5.|Receipt Acknowledgement (admi.007) … 67|
|14.6.|<br>Retrieval Request (admi.006) … 69|
|15. V|alue Messages … 73|
|15.1.|Customer Credit Transfer (pacs.008) … 78|
|15.2.|Return Request (camt.056) and Payment Return (pacs.004)  … 86|
|15.3.|<br>Liquidity Management Transfer (Financial Institution Credit Transfer) (pacs.009) … 91|
|15.4.|Request for Payment (RFP) (pain.013) … 95|
|15.5.|Information Request (camt.026) … 101|
|15.6.|Account Credit/Debit Notification (camt.054)  … 103|
|16. R|eports and Reconciliation  … 105|
|16.1.|FedNow Service and Accounting Reports … 106|
|16.2.|Adhoc Query Tool  … 113|
|Appe|ndix … 114|
|A.<br>C|onsolidated Response Times  … 114|
|B.<br>S|upport … 119|
|C.<br>N|etwork Limits … 121|
|D.<br>E|rror and Warning Codes and Descriptions … 122|
|E.<br>F|edNow Service Required Test Cases for Certification  … 123|
|F.<br>F|edNow Service ISO Messaging Charts … 124|
|G.<br>S|ervice Level Expectations  … 127|

<!-- page 5 -->

# **1. FedNow Service Terms**

**Authorized Connection Profile (ACP)** – A profile that defines connectivity settings to the FedNow Service<sup>1</sup> for a Participant or Service Provider, which are used

to process and manage messages and payments on behalf of one or multiple RTNs.

**Connection Party** – A role played by a Participant or Service Provider that maintains an electronic connection to the FedNow Service through which the

organization enables one or more RTNs to access the FedNow Service.

**Connection Point** – The grouping of endpoints maintained by a Participant or Service Provider in their role as a Connection Party that enables them to communicate with the FedNow Service.

- **Correspondent** – A financial institution (FI) that maintains a Master Account with a Federal Reserve Bank and has agreed to maintain a Settlement Account for another FedNow Participant.

- **FedNow Participant** – An FI authorized by a Federal Reserve Bank to send, receive or settle messages through the FedNow Service. Also referred to as Participant throughout Operating Procedures.

**FedNow Service Funds Transfer Business Day** – The funds transfer business day for the FedNow Service as detailed on the FRBservices.org website.

- Throughout the Operating Procedures will also be referred to as “FedNow Service cycle day” or “cycle day.”

- **Instant Payment Message** – A payment order sent by or received by a FedNow Participant, other than payment orders that are Liquidity Management Transfer (LMT) Payment Messages.

- **LMT Payment Message** – A payment order sent by or received by a FedNow Participant instructing a Federal Reserve Bank to effect a Liquidity Management Transfer.

- **Nonvalue Messages** – Messages sent through the FedNow Service that are not payments and do not generate any accounting entry by the FedNow Service on the books of any Federal Reserve Bank.

**On Behalf Of (OBO) Account Holder** – A non-bank account holder at a FedNow Participant that sends and/or receives instant payments on behalf of third parties. The FedNow Participant may authorize an OBO Account Holder to act as its Service Provider, as such term is defined below.

**Ping** - Participant Broadcast Message that the Participant uses to check its connection to the FedNow Service.

**Queue (Endpoint)** – The FedNow Service uses queues to send and receive messages. Queues are defined as either “to-FedNow” or “from-FedNow” to provide clarity on the direction of the messages.

**Respondent** – An FI that uses the Settlement Account of a Correspondent to settle FedNow Service transactions.

**Service Provider** – A party authorized by a FedNow Participant to do one or more of the following on the FedNow Participant’s behalf: initiate, transmit or receive messages on behalf of that FedNow Participant; operate or otherwise manage the Electronic Connection used to send or receive messages on behalf of that FedNow Participant; select the security procedure, profile settings or processing options on behalf of that FedNow Participant; or obtain access to information related to the FedNow Participant through the FedNow Service.

> 1 Does not include any FedLine® connectivity information.

<!-- page 6 -->

**Value Message** – Value messages are pacs.008 (Customer Credit Transfer), pacs.004 (Payment Return) and pacs.009 (Financial Institution Credit Transfer)

messages sent as payment orders through the FedNow Service.

# **2. Introduction**

The FedNow Service is an interbank 24x7x365 real-time gross settlement (RTGS) service with integrated clearing functionality that helps enable financial institutions to deliver end-to-end instant payments to their customers. Like other payment and settlement services offered by the Federal Reserve, the service settles obligations between financial institutions by generating entries to Federal Reserve Bank Master Accounts. Through financial institutions participating in the FedNow Service, end customers can send and receive instant payments any time, any day, anywhere, and have full access to those funds immediately.

The Federal Reserve Banks may change these Operating Procedures at any time and will endeavor to provide at least 30 days’ prior notice for material changes.

- a. Terms and Conditions

The terms governing the FedNow Service, including the Federal Reserve Banks’ applicable Operating Circulars, govern to the extent of any inconsistency between these Operating Procedures and those terms.

b. Purpose

This document provides an operational description of the FedNow Service, including expectations, requirements and guidance for FedNow Participants on the use of the service. The Operating Procedures should be used in combination with the key documents listed in the table below to provide a comprehensive understanding of the FedNow Service. Additional supporting documentation is available on the FedNow DevRel resource to support Participants and Service Providers.

|**Document**|**Purpose**|**Available Location**|
|---|---|---|
|<br>FedNow Operating Circular 8<br>and other applicable Operating<br>Circulars|Governs the terms of the FedNow Service and other related terms.|FRBservices.org|
|FedNow Service Operating<br>Procedures|Details about the FedNow Service, including expectations, requirements and guidance to be<br>followed by FedNow Participants.|FedNow DevRel resource;<br>public version with redacted<br>sections on FRBservices.org|
|FedNow Service ISO 20022<br>Message Specifications|<br>ISO 20022 message implementation guidelines for the FedNow Service, the FedNow<br>Service ISO 20022 Implementation Guide and ISO 20022 Message Flows.|FedNow DevRel resource|
||This document is itself a technical specification for the FedNow Service which, in<br>combination with the FedNow Service Technical Specifications document, describes how to<br>execute messageprocessingto and from the FedNow Service.||
|FedNow Service Technical<br>Specifications|<br>Provides technical details needed for application development with the FedNow Service.<br>This must be used in combination with the FedNow Service ISO 20022 Message<br>Specifications document to execute messageprocessingwith the FedNow Service.|FedNow DevRel resource|

<!-- page 7 -->

## c. Service Eligibility

The Federal Reserve Banks may grant FedNow Service access to any organization eligible to maintain a Master Account with a Federal Reserve Bank. This generally includes, but is not limited to, depository institutions, member banks, U.S. branches and agencies of foreign banks, Edge and agreement corporations, and certain organizations for which a Federal Reserve Bank acts as a fiscal agent.

Each Federal Reserve Bank will exercise its discretion in determining whether an organization that is legally eligible for a Master Account will be permitted to use the service.

## d. Roles in the FedNow Service

- A financial institution can play one role or a combination of roles in the FedNow Service.

   - a. FedNow Participant: Has a FedNow Participant Profile to receive and/or send and receive (value messages, nonvalue messages, etc.) and has accounting information established for payment settlement, either via a Master Account or Correspondent.

   - b. Service Provider: Acts as an agent of a FedNow Participant and is authorized by that Participant to do one or more of the following:

      - Initiate, transmit or receive messages on behalf of the Participant;

      - Operate or otherwise manage the Electronic Connection used to send or receive messages on behalf of the Participant; or

   - Obtain information, select the security procedure, profile settings or processing options on behalf of the Participant.

   - c. Correspondent: Maintains a Master Account with a Federal Reserve Bank and has agreed to maintain a Settlement Account for another FedNow Participant.

An organization that is not a financial institution can be a Service Provider in the FedNow Service. To the extent a FedNow Participant uses a Service Provider(s), requirements in these Operating Procedures otherwise applicable to FedNow Participants also apply to the Service Provider when it performs functions as an agent on behalf of a FedNow Participant.<sup>2</sup>

- For all instant payments, the originators and beneficiaries must either be FedNow Participants or must have a direct U.S. deposit account relationship with a FedNow Participant. The FedNow Service supports instant payments by OBO Account Holders at FedNow Participants on behalf of third parties so long as:

   - The OBO Account Holder identified as the originator or beneficiary in the instant payment sends or receives the instant payment on behalf of another person that is the ultimate sender or recipient (the “Ultimate End Customer”);

   - The OBO Account Holder is acting as an agent for the Ultimate End Customer or has entered into an agreement with the Ultimate End Customer to send and/or receive payments on its behalf;

   - No intermediary bank other than a Reserve Bank is involved in the funds transfer;

   - Any payment received by the OBO Account Holder on behalf of the Ultimate End Customer satisfies the payor’s obligation to the Ultimate End Customer; and

      - The Ultimate End Customer: Is a resident or otherwise domiciled in the United States; and

      - Will have immediate access to any funds received through the FedNow Service by the OBO Account Holder as beneficiary.

> 2 See FedNow Profile section for additional considerations related to multiple Service Providers and correspondents.

<!-- page 8 -->

# **3. Anti-Money Laundering and Sanctions Compliance** a. Compliance

Under the terms of the service, the Federal Reserve Banks impose compliance-related requirements on FedNow Participants that use the service on behalf of their customers. Participants must maintain:

- a. Compliance programs that are consistent with applicable anti-money laundering and sanctions laws and reasonably designed to manage compliance risks associated with FedNow Service activity;

- b. Customer due diligence programs consistent with Financial Crimes Enforcement Network (FinCEN) standards; and c. Reasonable procedures for screening customer information against current sanction lists and updated lists to the extent customers might be a party to a FedNow Service transaction.<sup>3</sup>

These requirements are independent of, and do not supersede, any obligation a prospective Participant has under applicable law. However, they also are generally

consistent with requirements placed on federally supervised financial institutions under applicable law and supervisory standards.

The Federal Reserve Banks maintain the right to terminate or restrict a Participant’s access to the service, including if a Participant fails to comply with the Federal Reserve Bank’s Operating Circular requirements or applicable law.

> 3 The Federal Reserve Banks do not require real-time transaction screening in their terms, but a FedNow receiver that conducts such screening under its compliance program may use the accept-without-posting feature (ACWP) to facilitate its compliance processes. For more information on use of an ACWP response, refer to the value messages section.

<!-- page 9 -->

# **4. General**

These Operating Procedures outline requirements and guidelines for Participants and their correspondent banks and Service Providers with respect to the FedNow Service. These organizations are expected to read, understand and adhere to these expectations in connection with each Participant’s use of the FedNow Service.

The Federal Reserve Banks reserve the right to terminate, restrict access, impose conditions or adopt controls associated with a Participant’s access to the FedNow Service, use of a correspondent bank for settlement, and use of a Service Provider, particularly where such access or use exposes the Federal Reserve Bank or others to risk. These Operating Procedures outline the general steps the Federal Reserve Banks expect to take in managing the service. Nothing in these Operating Procedures limits the Federal Reserve Bank’s discretion to take actions beyond those outlined in these procedures. The Board of Governors’ Regulation

J and the Federal Reserve Banks’ Operating Circular 8 supersede these Operating Procedures to the extent of any inconsistency.

Moreover, the Federal Reserve Banks exercise discretion in determining the appropriate course of action in response to the failure by a Participant, correspondent bank, or Service Provider to meet the expectations outlined in these Operating Procedures. A Federal Reserve Bank may choose not to take corrective actions following immaterial and isolated failures by a Participant, correspondent bank, or Service Provider. Material or ongoing failures may trigger more immediate responses by Federal Reserve Banks, which may include but is not limited to contacting the Participant’s management, disabling the Participant from sending and/or receiving value messages, suspending the Participant from sending or receiving other messages, or terminating the Participant from the FedNow Service.

a. Settlement

Participants using the FedNow Service are required to settle all FedNow transactions in their own Master Account or that of a single Correspondent.<sup>4</sup> The service validates the settlement relationship when settling each transaction.

Settlement of value messages becomes final at the earlier of when the FedNow Service records the transaction’s debit or credit, or when the FedNow Service sends an Advice of Credit message, pacs.002 with the FedNow Service<sup>5</sup> as the Instructing Agent for pacs.008 and pacs.004 messages, or pacs.009 for LMT.

b. Account Balance Management

Participants in the FedNow Service are expected to manage their Master Account balances in compliance with Federal Reserve policies, including managing their activities to avoid negative balances at the close of each business day (i.e., to avoid overnight overdrafts) and to stay within intraday overdraft capacity. The Federal Reserve Banks may reject FedNow value messages (pacs.008, pacs.004, pacs.009) based on a Participant’s insufficient balance or overdraft capacity. Additionally, a Federal Reserve Bank may temporarily prevent the Participant from sending value messages through the service if a Participant’s intraday overdraft reaches a level that in a Federal Reserve Bank’s discretion poses heightened risk to that Federal Reserve Bank. If a Federal Reserve Bank prevents a Participant from sending value messages through the service, the Federal Reserve Banks will notify the Participant.

> 4 Settlement relationships are managed by the National Accounting and Customer Support (NACS) area of the Financial Support Office (FSO), and can be established, updated or

terminated by completing the Operating Circular 1, Appendix 2 - Transaction and Service Fee Settlement Authorization Form (FRBservices.org). 5 See Payment Status section for additional details on pacs.002 from the FedNow Service.

<!-- page 10 -->

c. Service Level Expectations The Service Level Expectations<sup>6</sup> are established to define expectations for Participants to support a healthy and viable payments network for all users of the FedNow Service.

The Service Level Expectations are reviewed at the financial institution level. Meaning if a financial institution has multiple RTNs on the FedNow Service, the Service Level Expectations are calculated across all RTNs on the Service. In exercising discretion to determine the appropriate course of action in response to the

Participant’s failure to meet the Service Level Expectations, the Federal Reserve Banks may take such action at either the RTN or FI level.

- d. Responding to Messages

Participants are expected to respond to all messages based on the guidelines outlined in these Operating Procedures. This includes responding to inquiries and requests sent from FedNow Participants or the FedNow Service.

- e. FedNow Interface via FedLine Advantage<sup>®</sup>

The FedNow interface is accessible to appropriately credentialed subscribers via FedLine Advantage using a WAN or VPN device. The FedNow interface enables Participants, or Service Providers acting on their behalf, to pull reports, execute queries, manage components of participation types and manage risk mitigation tools.<sup>7</sup> All Participants are required to have subscribers with access to the FedNow interface or enable their Service Provider to have access to the FedNow interface on their behalf to update components of participation types and settings, as needed.

f. Customer Testing Environment and Testing Requirements

The FedNow Service Customer Testing Environment enables FedNow Participants and Service Providers to test their implementation and ability to use the service. Participants and Service Providers gain access to the Customer Testing Environment as part of the onboarding process. The Customer Testing Environment generally resembles the FedNow Service production environment. FedNow Participants and Service Providers must test their ability to use the FedNow Service before moving into the production environment. Additionally, Participants and Service Providers must test after making changes to supported functionality, operations, hardware or software that might affect the FedNow Participant’s or Service Provider’s use of the FedNow Service. All Participants and Service Providers are expected to execute tests to confirm their ability to use the FedNow Service and any of their organization’s downstream applications or services. Participants and Service Providers are also expected to receive and respond to messages based on their expected volume.

All Connection Parties, either FI or Service Provider, responsible for message processing must be set up for both the test environment and the production environment. It is strongly recommended that Participants and Service Providers simulate their production setup in the Customer Testing Environment (profile settings, participation type(s), etc.) for initial certification. While the production setup can be replicated, the testing environment has unique certificates, connection points and queues. Additional details on testing requirements, recommendations, tools and differences between the Customer Testing Environment and Production can be found in the FedNow Service Customer Testing Program documentation.<sup>8</sup>

> 6 For details on the Service Level Expectations, see the Appendix on Service Level Expectations.

- 7 As defined in the Participant Profile section.

- 8 Available on the FedNow DevRel resource.

<!-- page 11 -->

- g. Contact Management

Financial institutions and Service Providers are required to maintain contacts provided to the Federal Reserve Banks for their institution. Contact information is collected for multiple categories (e.g., Urgent Operational Outreach, General Service Information, Fraud Notifications, etc.) to support different outreach and communication needs related to the FedNow Service. Contacts can include distribution groups or individual contacts<sup>9</sup> and may vary across contact categories.

**Fraud Notification Contacts**

When needed, the Federal Reserve Banks utilize the Fraud Notification Contacts to inform the FedNow Participant of reported fraudulent activity. Additionally, a list

of all Fraud Notification Contacts is published on the FedNow DevRel resource to facilitate communication and error resolution between Participants.

**Participants with Fedline Advantage, Fedline Direct**<sup>**®**</sup> **or Fedline Command**<sup>**®**</sup>

Participants with FLA/FLD/FLC utilize the _FedNow Setup in FedLine Home_<sup>10</sup> to view and make changes to contact information. End User Authorization Contacts

(EUACs) can add, update or delete contacts. Any user that is a FedNow subscriber or EUAC can view existing contacts.

**Participants without Fedline Advantage, Fedline Direct or Fedline Command** Participants can call or email the Support Center to retrieve a list of existing contacts. If contacts need to be added, updated or deleted, an authorized signer from the Official Authorized List (OAL) for the institution must submit a <u>FedNow Service Communications Contact Form.</u><sup>11</sup>

- 9 Contacts must be business contacts.

10 Accessed via FedLine Home.

- 11 Available on FRBservices.org.

<!-- page 12 -->

# **5. Participant and FedNow Service Availability Expectations**

- **a. Participant Availability – Planned Downtime b. Participant Availability – Unplanned Downtime**

- **c. Retrieving and Reviewing Dropped Messages d. FedNow Service Availability**

The FedNow Service is a 24x7x365 service with no expectations of planned downtime.

Each FedNow Participant and Service Provider should maintain the ability to receive and, if applicable, send messages through the FedNow Service. They must make funds immediately available, as soon as practicable, but no longer than a few seconds, to its customers on a 24-hour basis each calendar day, including weekends and Federal Reserve holidays.

a. Participant Availability – Planned Downtime

Participants and Service Providers may need downtime for planned maintenance. Participants’ planned downtime should not exceed two sequential hours or 24 hours total per quarter, and any planned downtime must be scheduled on Sundays between 2 a.m. and 6 a.m. ET. Participants and Service Providers are expected to take steps to reduce their need for planned downtime that better accommodates continuous operations over time.

For planned downtime, Participants with Credit Transfer Send and Receive or Receive Only participation types must sign off via Participant broadcast message (admi.004) or the FedNow interface if they cannot respond to pacs.008 and pacs.004 messages within the reserved response time or make funds immediately available.

Upon acknowledgment of a Participant’s request to sign off either via Participant broadcast message (admi.004) or the FedNow interface, the FedNow Service communicates within seconds to all Connection Parties via a FedNow Broadcast Message (admi.004) and the FedNow Service rejects any pacs.008 or pacs.004 messages that are sent to the signed-off Participant. The FedNow Service continues to send all other messages to the relevant queue(s) for the signed-off Participant to retrieve. An indication that the Receiver FI may be taking planned downtime is a delay in the Receiver FI sending the receipt acknowledgement (admi.007) after receiving a nonvalue message.<sup>12</sup> The Receiver FI is required to send a receipt acknowledgement (admi.007) after receiving any nonvalue messages. While signed off from receiving pacs.008 or pacs.004 messages, Participants may still respond to other messages and initiate all message types.<sup>13</sup> If applicable, Participants should implement internal processes to disable sending messages during their planned maintenance.

The Federal Reserve Banks expect all Participants to meet the above expectations related to availability and will contact Participants not meeting these

expectations. Participants should communicate directly with their customers about downtime if their experience is affected.

b. Participant Availability – Unplanned Downtime

Participants and Service Providers must establish appropriate monitoring and alerting capabilities to resolve availability issues that may arise. The FedNow Participant should contact the Support Center for guidance on unplanned downtime and any action to be taken. If the downtime affects Participants’ ability to respond to pacs.008 and pacs.004 messages within the reserved response time or affects their ability to immediately make the funds available, Participants should sign off from the service to minimize impact to other Participants and end customers. It is also recommended that Participants implement internal processes to disable sending messages during the unplanned downtime, if applicable.

- 12 See Receipt Acknowledgement (admi.007) section for additional details.

13 See Participant Broadcast for additional details on sign off.

<!-- page 13 -->

The Federal Reserve Banks reserve the right to sign off Participant(s) who are unreachable, unresponsive or have continued negative impact to the network and its Participants. The Federal Reserve Banks will endeavor to contact the Participant or its Service Provider prior to signing off. Outreach by the Federal Reserve Banks will be either via phone or email to the Urgent Operations contact(s) provided by the customer.<sup>14</sup>

Participants are expected to reconcile all messages delivered by the FedNow Service and respond to applicable messages delivered by the FedNow Service within the required or recommended response times, or as promptly as possible.<sup>15</sup> This includes messages delivered when the Participant is in unplanned downtime. Participants also are responsible for reconciling and responding to any messages that are dropped from the queue(s) during downtime.

c. Retrieving and Reviewing Dropped Messages

Participants are expected to retrieve and review all relevant messages delivered by the FedNow Service, including messages that were dropped from queues (e.g., due to message expiration or exceeding the queue depth<sup>16</sup> ). Upon review, Participants must respond to applicable messages delivered by the FedNow Service within the recommended response times<sup>17</sup> or as soon as possible if the recommended time has elapsed.

To retrieve messages and perform reconciliation, Participants can utilize various FedNow Service reports and messages, detailed below.

1. Request the Account Activity Totals Report via the FedNow interface or camt.060.

- i. If requesting intraday, use code IATR.

- ii. If requesting at end of day, use code AATR<sup>18</sup> (if not enrolled to automatically receive the report at the end of day).

- 2. Compare the total count of messages received to Participant’s internal system count.

3. If there is a discrepancy, or more details are needed:

- i. After the cycle day has rolled, request the Account Activity Details Report (AADR) via the FedNow interface or camt.060.

- ii. At any time, send a retrieval request (admi.006)<sup>19</sup> for a copy of the message(s).

- iii. At any time, use the Adhoc Query Tool for message details filtering by message ID(s) or by time frame.

- 4. If a message was sent by the Participant but is not reflected in the reports or Adhoc Query Tool, the FedNow Service did not receive and process the message. The Participant should ensure the message is not a duplicate<sup>20</sup> and if the participant wants to resend the message, it should ensure the message includes a new unique message ID.

To retrieve messages and perform reconciliation, Correspondents can utilize FedNow Service reports, detailed below.

1. Request the Correspondent Account Activity Totals Report via the FedNow interface or via camt.060.

   - i. If requesting intraday, use code CITR.

   - ii. If requesting at end of day, use code CATR<sup>21</sup> (if not enrolled to automatically receive the report at the end of day).

2. Compare the total count of messages received to Correspondent’s internal system count.

3. If there is a discrepancy or more details are needed, request the Correspondent Account Activity Details Report (CADR) via the FedNow interface or camt.060 after the cycle day rollover.

14 See Contact Management section or additional details.

15 See Recommended Response Times section for additional details.

16 See the FedNow Service Technical Specifications, available on the FedNow DevRel resource, for details on queue expiration and depth.

17 See Recommended Response Times section for additional details.

18 See Reports and Reconciliation section for additional details.

> 19 See Retrieval Request (admi.006) section for additional details.

- 20 See Value Message section for additional details.

- 21 See Reports and Reconciliation section for additional details.

<!-- page 14 -->

## d. FedNow Service Availability

The FedNow Service operating hours can be found on FRBservices.org. The FedNow Service is a 24x7x365 service. If the FedNow Service experiences operational interruptions, the Federal Reserve Banks will endeavor to notify Participants through its FRBservices.org Service Status webpage, direct communication or otherwise. FedNow Participants should monitor such communications and be prepared to act on instructions from the Federal Reserve Bank under such circumstances. Instructions may include, but are not limited to, implementing internal processes to avoid sending messages, accessing the FedNow interface to download a new FedNow public key or requesting an intraday summary report to reconcile activity. When the service resumes, Participants should

reconcile any messages that may have been in flight when the outage occurred, using reporting, inquiry requests, etc.

<!-- page 15 -->

# **6. FedNow Service Funds Transfer Business Day Rollover (FedNow Service Cycle Day Rollover)**

- **a. Overview b. Additional Details**

- **c. Process of Cycle Day Rollover**

## a. Overview

The FedNow Service processes messages continuously, 24 hours a day, every day of the year. Liquidity Management Transfer (LMT) messaging is detailed in the FedNow Service operating hours.<sup>22</sup> The FedNow Service does not close; however, for accounting and reconciliation purposes, the FedNow Service Funds Transfer Business Day<sup>23</sup> closes and moves to the next cycle day. Accounting end-of-day processes begin once all Federal Reserve debit and credit processing has been completed for the cycle day. The scheduled FedNow Service end of cycle day generally aligns with the close of the Fedwire<sup>®</sup> Funds Service, which is at approximately 7 p.m. ET. If the Fedwire Funds Service extends, FedNow Service’s cycle day extends accordingly, but real-time processing of messaging through the FedNow Service is not impacted. On holidays and weekends when Fedwire Funds is unavailable, the FedNow Service rollover is at approximately 7 p.m. ET. The start of each FedNow Service cycle day immediately follows the end of the previous cycle day, with no disruption in message or transaction processing. The cycle day will differ from the calendar date between cycle day rollover and midnight ET each day. Settlement dates are based on the cycle day rather than the calendar date.

## b. Additional Details

#### **Informing Participants of Cycle Day Rollover**

The FedNow Service sends a broadcast message (admi.004) to all Connection Parties advising them of the cycle day change. If the Fedwire Funds cycle day is extended, then the FedNow Service cycle day is also extended. A FedNow broadcast message (admi.004) informs Connection Parties of the extension and a subsequent FedNow broadcast (admi.004) is sent once the cycle day changes. Note: FedNow transactions will continue to process and settle, regardless of cycle day rollover timing.

In addition to intaking broadcasts related to cycle day rollover, Participants should use the time stamps included in messages sent from the FedNow Service to confirm the date processed.

The FedNow Service may not roll at the same time every day and there may be a delay in the FedNow Service rollover compared to the Fedwire timing.

#### **Processing Messages During Cycle Day Rollover**

The FedNow Service continues to process payments and other messages before, during and after the cycle day rollover. The cycle day and calendar date are different for messages processed between the funds transfer day rollover and midnight. Messages received during the rollover are not rejected by the FedNow Service unless the message is rejected for failing either technical or business validations.

For example, as depicted below, if a payment is sent at 7:00:55 p.m. ET on June 1 and the cycle day changes at 7:00:59 p.m. ET, the payment, which is accepted/settled at 7:01:00 p.m. ET, would have a cycle day of June 2 because the cycle day rollover occurred before the settlement time stamp. The FedNow

- 22 See Network Limits section for additional details.

23 Will be referred to as cycle day throughout the Operating Procedures.

<!-- page 16 -->

Service assigns the applicable cycle day to the transaction and includes it in the advice of credit message (pacs.002/pacs.009) and notifications (camt.054).

Participants should always reference the cycle day rather than the calendar date to align with FedNow Service accounting and reporting.

- All times specified above are based on a typical day, but subject to change if processing times for the Fedwire Funds Service are extended.

#### **FedNow Service Reporting During Cycle Day Rollover**

Participants or their Service Providers who have been granted permission by their Participant(s) may request account balances and FedNow Service activity totals at any time. When the cycle day rolls to a new cycle day at approximately 7:00:59 p.m. ET, a provisional balance for the account balance report may be provided until approximately 9:00 p.m. ET. On non-standard business days, such as weekends and holidays, the provisional balance remains until the next standard business day.<sup>24</sup>

#### **Daylight Saving Time**

The FedNow Service adheres to daylight saving time, impacting the timing of cycle day rollover and related end-of-day reporting activities, when applicable. The time stamps used in the various messages originated by the FedNow Service always contain the offset from UTC, making it easier for Participants to properly identify the time stamp.

> 24 See the Reporting and Reconciliation section for additional details.

<!-- page 17 -->

## c. Process of Cycle Day Rollover

The final column includes potential corrective actions the Participant’s system can take to resolve an issue.

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions**<br>**Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**FedNow**<br>**Service**|<br>Sends FedNow Service Broadcast<br>Message (admi.004) with the Service<br>Event Code**ROLL**to all Connection<br>Parties to inform them of the cycle day<br>closure and rollover.|Connection Parties<br>receive the<br>broadcast message<br>(admi.004) and<br>provide to<br>Participants as<br>needed.|Connection Party<br>does not receive<br>broadcast<br>message.|•<br>Check cycle day in sent or received messages<br>(Interbank Settlement Date element)|
||<br>Deliver daily FedNow Service end-of-day<br>Account Activity Reports, typically between<br>7 p.m. ET and 9 p.m. ET, dependent on<br>report,<sup>25</sup>to Participants that have enabled<br>these reports.|<br>FedNow Service<br>Reports are<br>delivered to<br>Participants.|<br>Participant does<br>not receive enabled<br>reports.|<br>•<br>Validate that the Participant’s profile is set up to<br>receive end-of-day reports from the FedNow<br>Service<br>•<br>Check broadcast messages to determine if the<br>cycle day was extended. If so, this may delay the<br>availability of end-of-day reports.<br>•<br>After end-of-day processing is complete,<br>Participants can download the reports via the<br>FedNow interface or request them for each<br>enabled RTN via report request(camt.060).|

25 See Reports and Reconciliation section for additional details.

<!-- page 18 -->

# **7. Message Signing**

- **a. Overview**

- **b. Managing Participant Key Pairs**

- **c. FedNow Service Key Pairs**

a. Overview

The FedNow Service requires that all messages, sent via Message Queueing (MQ) or Application Programming Interface (API), exchanged with the FedNow Service are cryptographically signed, except for the Participant Broadcast Ping (admi.004) message and API Ping.<sup>26</sup> Additional information on message signing, including message format and rules, can be found in the FedNow Service Technical Specifications, including the REST API Technical Documentation, available on the FedNow DevRel resource.

- b. Managing Participant Key Pairs

Message signing uses key pairs, a combination of public and private keys, to provide a layer of security controls to help verify the integrity and authenticity of messages sent and received through the FedNow Service. Key pairs are created locally and exchanged via the FedNow interface or by Message Queuing (MQ). Key pairs are owned by the Connection Party associated with an Authorized Connection Profile. The key pairs must follow the Technical Specifications, available on the FedNow DevRel resource, defined by the FedNow Service. All messages must be signed with the Sender’s private key and validated by the Receiver using the public key of the Sender. If the message is not signed, signed with an expired key or signed with a key not recognized by the FedNow Service, the message is rejected (admi.002) with the applicable error code.<sup>27</sup>

All dates related to key pairs, expiration and activation are based on calendar date.

#### **Establishing a New Key Pair**

There are two separate processes for establishing a new key pair. If the key pair owner is establishing the first key pair or a new key pair after all key pairs have expired, the key pair must be established via the FedNow interface.<sup>28</sup> The initial key pair, defined by the first key loaded onto the FedNow Service or established when there are no active keys, is validated by the Support Center and a subscriber that holds a supervisor, manager or technical role within the FedNow interface via a phone call.

If the key pair owner has at least one active key pair established, the key pair owner must add new key pairs via MQ Messaging.<sup>29</sup> The FedNow Service validates the new key pair and stores validated public keys for message verification. The FedNow Service then returns a success or failure notification to the Sender within seconds.

#### **Revoking Keys**

Key pair owners may revoke their keys at any point before the expiration date via the FedNow interface<sup>30</sup> or MQ Messaging. If key pair owners are revoking due to a suspected or confirmed compromise of a key, they should do so immediately and notify the Support Center.

- 26 See the Participant Broadcast section for additional details.

- 27 See the Error and Warning Codes and Descriptions section for additional details.

- 28 See FedNow interface How-To Guide for additional details.

29 See the FedNow Service Technical Specifications, available on the FedNow DevRel resource, for additional details.

- 30 See FedNow interface How-To Guide for additional details.

<!-- page 19 -->

To revoke a key pair via MQ Messaging, the owner should follow the same process as establishing a new key pair when at least one active key pair exists and include _Revoke/Compromise_ as the action.<sup>31</sup> If only one key pair exists, the key pair must be revoked via the FedNow interface.

#### **Active Key Management**

Participants may establish as many key pairs as desired. Key pair owners are required to have at least two active key pairs with unique expiration dates at all times to reduce the risk that all keys expire.

Connection Parties can use the same key for all RTNs or have different sets of keys for each RTN (Target RTN). The Federal Reserve Banks will contact the key pair owner if another owner tries to establish the same key pair. In this case, it is recommended that the owner of the existing key pair revoke its key immediately.

- The FedNow interface displays all the key pair owner’s active keys and the previous six months of revoked or expired keys.

#### **Key Expiration**

Key pairs established via the FedNow interface automatically expire 364 days after established unless their owner designates an earlier expiration date upon creation. Key pairs established via MQ messaging require an expiration date to be included, up to 364 days. Key pair owners can see their active keys and expiration dates in the FedNow interface. Key pair owners are responsible for ensuring there are always at least two active keys, and that all keys do not expire. Key pair owners do not need to take action to ensure keys expire on the designated date. Key pair owners do not receive a reminder message before expiration. After the expiration date, a message signed with the expired key is rejected with the applicable error code.

#### **Private Key Storage**

Key pair owners only exchange public keys with the FedNow Service and must keep their private keys secure. Key pair owners need to maintain the confidentiality of private keys, consistent with the Federal Reserve Banks’ Operating Circular No. 5 and any other agreement with the Federal Reserve Banks that imposes confidentiality or information security obligations on a Participant. This includes, but is not limited to, abiding by the Participant’s internal information security requirements. At a minimum, key pair owners are required to take all commercially reasonable steps to protect the information. The private key should never be shared outside the organization.

#### **FedNow Service Production Versus Test Environment**

Participants are required to sign all messages, except the Participant Broadcast Ping (admi.004) message and Ping (API), in both the production and the test environment. Key pair requirements are the same in both environments. However, the same key pair should not be used in both the test environment and the production environment. The management and processes of key pairs also are the same in both environments, including establishment, revoking and managing active keys, as well as private key storage. If a key pair that is used for the production or test environment is compromised, the Participant should revoke it and notify the Support Center.

## c. FedNow Service Key Pairs

#### **FedNow Service Keys**

The FedNow Service has multiple key pairs active at a given time and each has a 364-day expiration. Participants are required to maintain a list of all active FedNow Service public keys. The FedNow Service keys are not specific to Participants. Participants must initially use the FedNow interface to obtain the FedNow Service public key to properly authenticate messages received from the FedNow Service. After the Participants have the initial list, they can use the FedNow interface or MQ Messaging to maintain the list. The FedNow Service sends a FedNow Broadcast message (admi.004) with the code FNKY when it establishes a new FedNow Service public key. When Participants receive the FedNow Broadcast message informing of a new key, they should check if any FedNow Service

> 31 See the Technical Specifications, available on the FedNow DevRel resource, for additional details.

<!-- page 20 -->

public keys have expired or were revoked and to adjust your system accordingly. If the FedNow Service revokes all FedNow Service public keys at once,

Participants must retrieve the new FedNow public keys via the FedNow interface.

- The FedNow interface displays all active FedNow Service public keys. The FedNow Service typically uses the oldest key pair when signing messages. When the expiration date nears, the FedNow Service switches to the next oldest key.

FedNow Service key components include the key, key name and the key ID. The FedNow Service key name is the same value as the FedNow Service key ID.

**Messages Signed by the FedNow Service**

All messages originated by the FedNow Service are signed with the FedNow Service’s active, internal private keys and must be validated by the Receiver FI using the corresponding public key. At any time, if Participants suspect a message received is unsigned or is signed with an invalid key, the Participant must follow the below steps related to rejecting and reporting the message.

When a Participant receives messages from the FedNow Service, it must:

- a. Ensure the key ID matches a key in its list of active FedNow Service public keys. b. Validate the signature using the FedNow Service public key before acting on the message.

Both steps above must be completed before the Receiver FI processes the message. If either of these steps fail, then the Participant should:

- a. Obtain the latest list of FedNow Service public keys via the FedNow interface.

- b. Respond to the message with Message Reject (admi.002), with appropriate reason code, indicating the received message was rejected.<sup>32</sup> c. Call the Support Center with notification that it received messages unsigned, signed with expired keys, or signed with an unrecognized key pair from the FedNow Service.

The FedNow Service does not respond to or process admi.002 messages sent from Participants. If a Participant needs to send a Message Reject (admi.002) to the FedNow Service, they must call the Support Center.

> 32 See details on the error codes to use in the Error and Warning Codes and Descriptions section.

<!-- page 21 -->

# **8. FedNow Service Profiles Overview**

The FedNow Service profile requirements are based on a Participant’s or Service Provider’s role. A financial institution can play one or a combination of the following roles in the FedNow Service:

- a. FedNow Participant: A financial institution that is authorized by the Federal Reserve Bank to receive and/or send and receive messages (e.g., value messages, nonvalue messages, reports) and has established accounting information for payment settlement, either via a Master Account or Correspondent.

- b. Service Provider: Acts as an agent of a FedNow Participant authorized by that Participant to do one or more of the following:

   - Initiate, transmit or receive messages on behalf of the Participant;

   - Operate or otherwise manage the Electronic Connection used to send or receive messages on behalf of the Participant; or

- Obtain information, select the security procedure, profile settings or processing options on behalf of the Participant.

- c. Correspondent: Maintains a Master Account with a Federal Reserve Bank and has agreed to maintain a Settlement Account for another FedNow Participant.

An organization that is not a financial institution can be a Service Provider in the FedNow Service. To the extent a FedNow Participant uses Service Provider(s), requirements in these Operating Procedures otherwise applicable to FedNow Participants also apply to the Service Provider when it performs functions as an agent on behalf of a FedNow Participant.

#### **Participant Using Multiple Service Providers (for the same RTN)**

Participants have the option to utilize one or more Service Providers to support the functions listed above. If a Participant uses multiple Service Providers to support the same RTN (i.e., the Participant Profile is connected to the FedNow Service via multiple Connection Parties owned by different Service Providers), the Participant must consider the following:

- Service Providers that are granted permission to access the FedNow interface<sup>33</sup> for a Participant can view the other Service Provider’s Connection Party Name, ID and permissions assigned by the Participant. Additionally, they can view message details via the Adhoc Query Tool for all activity for the Participant, regardless of which Service Provider processed the messages.

- Service Providers that are granted permission to receive reports by a Participant (via FedNow interface and ISO messaging) will receive reports containing all activity for the Participant, regardless of which Service Provider processed the messages.

#### **FedNow Service Profile Types**

The FedNow Service offers two profile types: a Participant Profile and an Authorized Connection Profile (ACP). One or both are required by all Participants and Service Providers, except for Correspondents that only settle for respondents and choose not to have a Participant Profile.

A Participant Profile is required for each RTN that a financial institution uses to receive and/or send and receive payments and messaging through the FedNow Service, regardless of whether it connects to the FedNow Service directly or via Service Provider(s). Each Participant Profile is associated with a single RTN, and institutions can have multiple RTNs/Profiles enabled on the FedNow Service. The Participant Profile defines the settings and features in the FedNow Service that are enabled for each RTN. A Participant Profile contains participation type(s), components of participation type(s), settings and permissions for a Connection Party.

33 FedNow interface options for general account management are no access, View or Edit access.

<!-- page 22 -->

All financial institutions are required to have subscribers with access to the FedNow interface and/or enable their Service Providers to have access to the FedNow

interface to update components of participation type(s) and settings, as needed.

Correspondents are required to have a FedNow Participant Profile if the Correspondent wants the ability to set net send limits<sup>34</sup> on their direct respondents’ activity, or to send or receive messages, including receiving account debit/credit notifications and reporting via ISO 20022 messaging from the FedNow Service. If a Correspondent does not wish to set net send limits, receive messages (including reports) from the FedNow Service or gain access to the FedNow interface, they do not need a Participant Profile.

The Authorized Connection Profile defines FedNow Service connectivity settings used to access the FedNow interface and send or receive messaging via the FedNow Service, on behalf of one or multiple Participants (RTNs). All Participants are required to own an Authorized Connection Profile or to be connected to one via Service Provider(s). The Connection Party provides the Authorized Connection Profile a central MQ connection setup, and if desired, central API setup. Each Participant Profile maps to a Connection Party, owned by an Authorized Connection Profile, allowing messages to flow to and from the FedNow Service, based on the Connection Party Permissions<sup>35</sup> enabled by the Participant Profile.

FedNow Service profiles have multiple components that are configured based on the Participant’s and, if applicable, the Service Provider’s preferences and usage of the FedNow Service. A Participant Profile is established at the RTN level, and an Authorized Connection Profile is established at the RTN or Electronic Transaction Identifier (ETI) level. The profiles are mapped to each other via a Connection Party, as shown in Figure A.

### **Figure A**

> 34 See the Financial Institution Net Send Limit section for additional details.

35 See the Connection Party permissions section below.

<!-- page 23 -->

Profile requirements are based on the organization’s type, role and connection setup. The following table shows some common combinations of Participant type and connection setups, with the applicable profile requirements.<sup>36</sup>

|**Organization Type**|**Acting as a …**|**Connection Setup Options**|**Profile Requirements for the Organization Type**|
|---|---|---|---|
|**Financial Institution**|<br>Financial Institution|<br> <br>**Direct**– FI connects directly to the FedNow Service.|<br> <br>• Participant Profile<br>• Authorized Connection Profile|
|||<br> <br>**Service Provider**– FI connects to the FedNow Service<br>via one or more Service Providers.|<br>Participant Profile|
|||<br> <br>**Direct and Service Provider**– FI connects directly to the<br>FedNow Service and via one or more Service Providers.|<br> <br>• Participant Profile<br>• Authorized Connection Profile|
|<br>**Financial Institution**|<br>Correspondent|<br> <br>**Direct**– Correspondent connects directly to the FedNow<br>Service.|<br> <br>• Participant Profile<br>• Authorized Connection Profile|
|||<br> <br>**Service Provider**– Correspondent connects to the<br>FedNow Service via a Service Provider.|<br>• Participant Profile|
|||<br> <br>**Direct and Service Provider**– Correspondent connects<br>directly to the FedNow Service and via a Service<br>Provider.|<br> <br>• Participant Profile<br>• Authorized Connection Profile|
|||<br> <br>**No connection**– Correspondent is not connected to the<br>FedNow Service, nor does it have a FedNow Profile. Is not<br>able to receive any messages or reports directly from the<br>FedNow Service.|<br>No profile necessary|
|<br>**Financial Institution**|<br>Service Provider|<br>**Direct**– Service Provider connects directly to the<br>FedNow Service on behalf of one or more FedNow<br>Participants.|<br>Authorized Connection Profile|
|**Service Provider**|<br>Service Provider|<br> <br>**Direct**– Service Provider connects directly to the<br>FedNow Service on behalf of one or more FedNow<br>Participants.|<br>Authorized Connection Profile|

36 This list is not exhaustive.

<!-- page 24 -->

# **8.1. FedNow Participant Profiles**

- **a. Parts of Participant Profile b. Participant Profile Status**

## a. Parts of Participant Profile

**1. Participation Type**

   - **Applicable to:** All Participant Profiles

   - **Configured by** : Federal Reserve Banks, based on a request from the Participant or Service Provider. Components configured by the Federal Reserve Banks must be confirmed by Participants.

   - **Viewable in:** FedNow interface

The participation type defines the type of service(s) the Participant uses within the FedNow Service. The three categories of participation include: Credit Transfer, Liquidity Management Transfer (LMT) and Settlement Only. FIs that enable Credit Transfer are automatically opted in to LMT and have the ability to opt out if needed. For Participants using a Correspondent, the Correspondent can independently determine whether individual respondents will be allowed to send or receive LMT messages.<sup>37</sup>

##### The participation types within the categories and related details are shown in the following table.

|<br>**Participation Types**|<br>**Details**|**Configurable Components of Participation Type**|
|---|---|---|
|<br> <br>**Credit Transfer**<br>Receive Only|• Participant must be able to receive Credit Transfer<br>messages (pacs.008)<br>• Participant can send and receive payment returns<br>(pacs.004)<br>• Participants can send RFP (pain.013)|<br>• Reserved Receiver FI Response Time<br>• Receive Account Debit/Credit Notifications|
|<br>  <br>**Credit Transfer**<br>Send and Receive|• Participant must be able to send and receive pacs.008<br>messages<br>• Participant must be able to send and receive payment<br>returns (pacs.004)<br>• Participants can send RFP (pain.013)|<br>• Maximum transaction value limit –Credit Transfers<br>• Reserved Receiver FI Response Time<br>• Receive Account Debit/Credit Notifications|
|<br>**Credit Transfer**<br>Send, Receive and Receive<br>Request for Payment (RFP)|• Participant must be able to send and receive pacs.008<br>messages<br>• Participant must be able to send and receive payment<br>returns (pacs.004)<br>• Participants must be able receive RFP (pain.013), present<br>RFPs to end customers, respond with RFP Response<br>(pain.014)<br>• Participants can send RFP (pain.013)|• Maximum transaction value limit –Credit Transfers (must<br>be reasonable relative to anticipated need for RFP<br>responses)<br>• Reserved Receiver FI Response Time<br>• Receive Account Debit/Credit Notifications|

> 37 See Profile Considerations section for additional details.

<!-- page 25 -->

|<br> <br>**Liquidity Management Transfer**<br>Receive Only|• Participant must be able to receive LMT messages<br>(pacs.009)|• Receive Account Debit/Credit Notifications|
|---|---|---|
|<br>  <br>**Liquidity Management Transfer**<br>Send and Receive|• Participant must be able to send and receive LMT<br>messages (pacs.009)|<br>• Maximum transaction value limit – LMT<br>• Receive Account Debit/Credit Notifications|
|<br>**Settlement Only**|<br>• Participant (Correspondent) can receive reporting and<br>notifications via ISO 20022 messaging from the FedNow<br>Service|• Receive Account Debit/Credit Notifications|

#### **2. Components of Participation Type**

- **Applicable to:** All Participant Profiles

- **Configured by:** Participants or Service Providers

- **Editable in:** FedNow interface

|**Components of Participation Type**|<br>**Applicable to**|
|---|---|
|<br>**Maximum Transaction Value Limit – Credit Transfer**|Credit Transfer Send and Receive<sup>38</sup><br>Credit Transfer Send, Receive and Receive Request for Payment|
|<br>**Reserved Receiver FI Response Time**|<br> <br>Credit Transfer Receive Only<br>Credit Transfer Send and Receive<br>Credit Transfer Send, Receive and Receive Request for Payment|
|<br>**Maximum Transaction Value Limit– LMT**|<br>Liquidity Management Transfer Send and Receive|
|**Receive Account Debit/Credit Notifications (Correspondent)**|All, if acting as Correspondent|

#### **Maximum Transaction Value Limit**

The maximum transaction value limit is a configurable amount set by Participants and/or Service Provider(s) on their behalf for both Customer Credit Transfers (pacs.008) and Liquidity Management Transfers (pacs.009). It applies to all pacs.008 or pacs.009 messages originating from the RTN associated with a Participant Profile. This field is disabled if the participation type for the Participant RTN is Receive Only.

When profiles are configured to include send for Credit Transfers, the limit is set to a default value lower than the network limit for pacs.008 messages; when profiles are configured to include send for Liquidity Management Transfers, the limit is set to the maximum transaction value limit.<sup>39</sup> Participants can adjust these limits via the FedNow interface by selecting Other Amount and entering a value that must be:

- Equal to or less than the network dollar limit

- A whole number

- A numeric value

38 The maximum transaction value limit is only applied when sending a pacs.008 message.

39 See the Network Limits section for additional details.

<!-- page 26 -->

- A positive value

- Greater than or equal to $1.00

#### **Reserved Receiver FI Response Time**

The FedNow Service uses a payment timeout clock to provide Participants and Service Providers with a predictable time frame to expect payment settlement or rejection.<sup>40</sup> To provide the Receiver FI with a minimum amount of time to indicate whether it intends to accept or reject a pacs.008 or pacs.004 message, the FedNow Service allows the Participant and/or Service Provider to configure a response time frame up to a maximum of five seconds. They can set the response time to any value between one and five seconds based on their ability to process and respond within the selected time. Before sending a pacs.008 or pacs.004 message to a Receiver FI, the FedNow Service verifies the remaining time meets or exceeds the Receiver FI’s reserved time. Setting a lower number reduces the receiving institution’s reserved time but also reduces the chance of a payment timeout rejection before the FI receives or can act on the payment message.

- The Receiver FI must be prepared to respond within the indicated reserved response time, although it may have additional time to respond depending on the status

- of the payment timeout clock when the message is received. The FedNow Service rejects the message if the timeout clock expires before the Receiver FI responds.

The reserved response time does not apply to Liquidity Management Transfers (pacs.009) because the Receiver FI does not provide a response in the message flow.

#### **Account Debit/Credit Notifications**

Any Participant that is a Correspondent of a FedNow Participant may enable real time notification of respondents’ FedNow debits/credits to its account. By default, the notification is disabled. A Correspondent can enable these account debit/credit notifications (camt.054) in its Participant Profile. The setting can be enabled within the Settlement Only Participation Type or under Settings for Participants with Credit Transfer and/or Liquidity Management Transfer Participation Types.<sup>41</sup>

**3. Settings**

|<br>**Settings**|<br>**Applicable to**|<br>**Configured by**|**Viewable or Editable**|
|---|---|---|---|
||||<br>(in the FedNow interface)|
|<br>**Daily Reports**|<br>All Participant Profiles|<br>Participant and/or Service Provider|<br>Editable|

#### **Daily Reports**<sup>**42**</sup>

The Daily Reports setting refers to automatic distribution of an Account Activity Totals Report and Account Activity Details Report at the end of each day after the FedNow Service cycle day rollover. The FedNow Service sends these reports to enabled Participants via the camt.052 message. By default, the Account Activity Totals Report is enabled, and the Account Activity Details Report is not enabled. The Participant and/or Service Provider(s) on their behalf may adjust these settings to meet their needs and those of each eligible RTN.

Settlement Only Correspondents use the Daily Reports setting for end-of-day distribution of Correspondent reports, as well. The Correspondent Account Activity Totals Report is a combined report, listing summaries for each respondent RTN enabled on the service. The details report is provided for each respondent RTN and contains fewer details than the standard reports for Participants. By default, the Correspondent Account Activity Totals Report is enabled, and the Correspondent

- 40 See the Value Messages section for additional details on the payment timeout clock.

41 See the FedNow interface How-To Guide for additional details.

- 42 See the Reporting and Reconciliation section for additional details.

<!-- page 27 -->

Account Activity Details Report is not enabled. The Participant and/or Service Provider(s) on their behalf may adjust these settings to meet their needs and those of each eligible RTN.

#### **4. Risk Mitigation**

The FedNow Service provides tools that allow Participants and/or Correspondents to implement risk mitigation functionality.

|**Risk Mitigation**|<br>**Applicable to**|<br>**Configured by**|<br>**Viewable or Editable**<br>(in the FedNow interface)|
|---|---|---|---|
|<br>**Financial Institution Net Send Limit**|•<br>All Participation Types|Participant or Service Provider|<br>Editable|
|**Participant Negative List**<br><br><br>|<br> <br> <br>•<br>Credit Transfer Receive Only<br>•<br>Credit Transfer Send and Receive<br>•<br>Credit Transfer Send, Receive and<br>Receive Request for Payment|<br>Participant or Service Provider, after being set<br>up by the Federal Reserve Banks|<br>Editable|
|**Account Activity Thresholds**<br><br>|<br>•<br>Credit Transfer Send and Receive<br>•<br>Credit Transfer Send, Receive<br>and Receive Request for<br>Payment|Participant or Service Provider, after being set<br>up by the Federal Reserve Banks.<br>Note the Federal Reserve Banks automatically<br>populate default cumulative value criteria<sup>43</sup>|Editable|
|**Network Intelligence**<br><br>|•<br>Credit Transfer Send and Receive<br>•<br>Credit Transfer Send, Receive and<br>Receive Request for Payment|Federal Reserve Banks, based on a request<br>from Participant or Service Provider|Viewable|

#### **Financial Institution Net Send Limit**

The FedNow Service offers FIs the option to set a net send limit on a Subaccount or Other Secondary RTN (OSRTN) within their account structure and/or a direct respondent FI.<sup>44</sup>

#### **Participant Negative List**

The FedNow Service offers Participants the option to establish a negative list<sup>45</sup> to reject instant payments<sup>46</sup> either coming from or going to specific accounts based on a Participant negative list. RTNs with a credit transfer participation type are enabled to use the negative list at the time of onboarding through the selection of an administrative RTN and creation of a managed RTN group.<sup>47</sup>

> 43 See the Fraud Mitigation Tools - Account Activity Thresholds section for additional details.

> 44 See the Financial Institution Net Send Limit section for additional details.

45 See the Fraud Mitigation Tools - Participant Negative List section for additional details.

> 46 See Fraud Mitigation Tools - Participant Negative List for additional details on the application of negative list.

- 47 See the FedNow interface How-To Guide for additional details.

<!-- page 28 -->

#### **Account Activity Thresholds**

The FedNow Service automatically populates default cumulative value criteria for send-enabled Participants. The FedNow Service rejects credit transfers (pacs.008)<sup>48</sup> based on the configured criteria values.<sup>49</sup> An appropriately credentialed subscriber may make changes to these thresholds at any time.

#### **Network Intelligence**

Network Intelligence allows sending financial institutions to request information, data insights, via an API to help them better assess the overall risk of a potential payment. The Network Intelligence API is enabled by the Federal Reserve Banks, based on a request from a Participant or Service Provider.<sup>50</sup>

**5. Connection Party Permissions**

   - **Applicable to:** All Mappings Between Participant Profiles and Connection Parties

   - **Configured by:** Federal Reserve Banks, based on request from Participant or Service Provider. Components configured by the Federal Reserve Banks must be confirmed by Participants.

   - **Viewable in** : FedNow interface

Permissions provide the ability to send and receive message types and/or provide the access level to the FedNow interface. Permissions are configured by the Federal Reserve Banks for every Connection Party that is mapped to the Participant Profile. If the Participant Profile has only one Connection Party mapped to it, then it is enabled for all relevant permissions. A Participant Profile with multiple Connection Parties using multiple Authorized Connection Profiles can grant permissions to specific Connection Parties. Only permissions that are relevant based on the enabled participation type(s) are configurable. For example, if the participation type is Liquidity Management Transfer Send and Receive, the permissions to send and receive Credit Transfers and Payment Returns are not applicable.

Considerations for a Participant with multiple connection parties:

- Only one Connection Party is permissioned for _Credit Transfer and Payment Return Receiving_ and _Nonvalue Message Receiving._ However, when the Receiving FI has multiple Connection Parties, the FedNow Service attempts to send certain nonvalue messages to the Connection Party related to the message flow which may be different than the Connection Party permissioned for _Receiving Credit Transfer and Payment Return_ and _Nonvalue Message Receiving_ . See table in the _Queue_ section below for more information.

- Only one Connection Party is permissioned for _Receiving LMT Messages._

- Only two Connection Parties are permissioned for _Receiving Correspondent Debit/Credit Notification._

- A Connection Party that is permissioned to receive EOD reporting receives reports containing **<u>all</u>** activity for the Participant, regardless of which Connection Party processed the messages.

- A Connection Party that is permissioned to access the FedNow interface via General Account Management permissions for a Participant can view message details via the Adhoc Query Tool for **<u>all</u>** activity for the Participant, regardless of which Connection Party processed the messages.

- A Connection Party with _General Account Management – Edit_ permission can submit requests for changes to profiles that are configured by the Federal Reserve Banks. A Connection Party with _General Account Management – View_ cannot make these requests.

##### The Connection Party permissions are as follows:

> 48 See Fraud Mitigation Tools - Account Activity Thresholds for additional details on the application of Account Activity Thresholds.

49 See the Fraud Mitigation Tools - Account Activity Thresholds section for additional details.

> 50 See the Fraud Mitigation Tools – Network Intelligence section for additional details.

<!-- page 29 -->

|**Permissions**|**Description**|**Credit**<br>**Transfer**|**LMT**|**Settlement**<br>**Only**|
|---|---|---|---|---|
|<br>Credit Transfer and Payment Return Message<br>Origination|Send pacs.008 and pacs.004 messages|**X**|||
|<br>Credit Transfer and Payment Return Message<br>Receiving|<br>Receive pacs.008, pacs.004 and related pacs.002 messages|**X**|||
|<br>LMT Message Origination|Send pacs.009 messages||**X**||
|<br>LMT Message Receiving|Receive pacs.009 related pacs.002 messages||**X**||
|Nonvalue Message Origination|Send camt.056, camt.029, pain.013, pain.014, pacs.028, camt.055,<br>camt.026, camt.028 and admi.007|**X**|**X**||
|Nonvalue Message Receiving<sup>51</sup>|Receive camt.056, camt.029, pain.013, pain.014, pacs.028, camt.055,<br>camt.026, camt.028 and admi.007|**X**|**X**||
|<br>Account Balance Report Request Origination|Send camt.060 (ABAR)and receive camt.052; and/or<br>Send FedNow Account Balance API request and receive response|**X**|**X**|**X**|
|<br>Activity Reports Request Origination|<br>Send camt.060 (AATR, AADR, IATR, CATR, CADR, CITR)<br>Receive camt.052|**X**|**X**|**X**|
|Report EOD Receiving|Receive the Activity Reports automatically at the end of the day<br>(dependent on daily reports setting)|**X**|**X**|**X**|
|<br>Administrative Origination|<br>Send admi.004 (Participant broadcast)|**X**|**X**|**X**|
|<br>Administrative Receiving|Receive admi.004 and admi.011|**X**|**X**|**X**|
|General Account Management – Edit|Edit applicable settings in the FedNow interface.<br>Request changes to profile that are configured by the Federal Reserve<br>Banks.|**X**|**X**|**X**|
|General Account Management – View|View access to the FedNow interface|**X**|**X**|**X**|
|Correspondent Debit/Credit Notification<br>Receiving|Receive camt.054|**X**|**X**|**X**|
|Negative List – Edit|Create and edit a negative list for blockingexternal activity|**X**|||
|Account Activity Thresholds – Edit|Create and edit criteria for restricting account-level credit transfer<br>activity|**X**|||

If the _General Account Management_ – _Edit_ or the _General Account Management – View_ permissions are **not** granted, the Connection Party will have no access to the FedNow interface. _Negative List – Edit_ and _Account Activity Thresholds - Edit_ allow a Connection Party to edit these functions, regardless of the _General Account Management_ access level (Edit or View). There is no view access option for these risk mitigation functions.

## b. Participant Profile Status

- **Applicable to** : All Participant Profiles

> 51 If multiple Connection Parties, specific nonvalue messages are not sent to the Connection Party with _Credit Transfer and Payment Return_ and _Nonvalue Message Receiving_ permissions. See table in the Queue section below for more information.

<!-- page 30 -->

- **Configured by** : Federal Reserve Banks, determined by Participant or Federal Reserve Bank (dependent on situation)

- **Viewable in** : FedNow interface

Participant Profiles have different statuses that determine if the Participant can operate in the FedNow Service, send/receive messages or access

the FedNow interface. All Participant Profile status changes are managed by the Federal Reserve Banks.

Customer Credit Transfer Send and Receive or Receive only Participants are also required to sign on/off the FedNow Service<sup>52</sup> .

|**Status**|**Description of Participant Status**|
|---|---|
|Inactive|<br>• A status for a Participant Profile that is initially created<br>• The Participant<sup>53</sup>and Federal Reserve Bank can update the profile via the FedNow interface while in inactive status<br>• Messages cannot be sent and/or received<br>• Status remains inactive until the profile setup is complete and effective date<sup>54</sup>is set|
|Pending Activation|• A status for a Participant Profile that has an effective activation date set<br>• The Participant<sup>55</sup>and Federal Reserve Bank can update the profile via the FedNow interface while in pending activation status<br>• Messages cannot be sent and/or received<br>• Status remains as pending activation until the FedNow Service cycle day rollover to the indicated effective date, typically 7:01 p.m.<br>ET|
|Active|• A status for a Participant Profile once the effective cycle day has commenced<br>• The Participant<sup>56</sup>and Federal Reserve Bank can update the profile via the FedNow interface while in active status<br>• Messages can be sent and/or received<br>• Participants that are Customer Credit Transfer Send and Receive or Receive Onlymust also sign onto the FedNow Service<sup>57</sup>|
|Pending Deactivation|• A status for a Participant Profile that has a deactivation date set<br>• The Participant<sup>58</sup>and Federal Reserve Bank can update the profile via the FedNow interface while in pending deactivation status<br>• Messages can be sent and/or received<br>• Status remains as pending deactivation until the FedNow Service funds transfer day rollover to the indicated deactivate date,<br>typicallyat 7:01p.m. ET|
|Deactivated|• A deactivated status when the existing Participant Profile (RTN) is no longer in use for the FedNow Service and occurs when the<br>effective cycle day has commenced<br>• Messages cannot be sent and/or received<br>• Participant is unable to access the FedNow interface<br>• Participants that are Customer Credit Transfer Send and Receive or Receive Only will be signed off the FedNow Service<sup>59</sup><br>• Participant Profile can onlybe reactivated by goingthrough the onboarding process|

52 See Participant Broadcast for additional details.

53 User’s ability to update profiles is controlled by subscriber-level access and permissions.

54 Effective date is decided by the Participant.

- 55 User’s ability to update profiles is controlled by subscriber-level access and permissions.

56 User’s ability to update profiles is controlled by subscriber-level access and permissions.

57 See the Participant Broadcast section for additional details about signing on.

58 User’s ability to update profiles is controlled by subscriber-level access and permissions.

- 59 See the Participant Broadcast section for additional details about signing on.

<!-- page 31 -->

- Suspended • A status that restricts<sup>60</sup> a Participant’s access to the FedNow Service for any reason

   - Messages cannot be sent and/or received

   - Participant is unable to access the FedNow interface

   - Participants that are Customer Credit Transfer Send and Receive or Receive Only are signed off the FedNow Service<sup>61</sup>

      - Once the suspension is lifted, the Participant Profiles need to sign back onto the FedNow Service to receive pacs.008 <u>and pacs.004 messages.</u>

60 The Federal Reserve Banks maintain the right to terminate or restrict a Participant’s access to the FedNow Service for any reason. 61 See the Participant Broadcast section for additional details about signing on.

<!-- page 32 -->

# **8.2. Authorized Connection Profile**

- **a. Overview**

- **b. Parts of Authorized Connection Profile**

- **c. Authorized Connection Profile Status**

## a. Overview

The Authorized Connection Profile defines FedNow Service connectivity settings used to access the FedNow interface and send or receive messaging via the FedNow Service, on behalf of one or multiple Participants (RTNs). All Participants are required to own an Authorized Connection Profile or to be connected to one via Service Provider(s). The FedNow Service supports two methods of data exchange with Participants: Message Queueing (MQ) and Application Programming Interface (API).

#### **Message Queueing (MQ)**

MQ is the primary model for data exchange with the FedNow Service and other Participants. It is required for receiving and sending ISO Messages to and from the FedNow Service. To utilize MQ, Participants and Service Providers must have FedLine Advantage or FedLine Direct<sup>®</sup> with an Authorized Connection Profile, Connection Party, Connection Point and Queues (relationship depicted in Figure D below). All Participant Profiles must be connected to at least one Authorized

Connection Profile that supports MQ messaging. Additional details on each component can be found in the following section.

#### **Figure D**

#### **Application Programming Interface (API)**

APIs are an optional model for data exchange with the FedNow Service. An API client is required for sending API requests and receiving a response from the FedNow Service. To utilize APIs, Participants and Service Providers must have FedLine Advantage or FedLine Direct with an Authorized Connection Profile, Connection Party, Connection Point and an API endpoint. APIs allow Participants and Service Providers to programmatically update or receive data via the FedNow

<!-- page 33 -->

Service with a seamless request and response. The message types supported by APIs are not inclusive of all messages needed to operate on the FedNow Service.<sup>62</sup>

## b. Parts of Authorized Connection Profile

**1. Connection Party**

   - **Applicable to** : All Authorized Connection Profiles

   - **Configured by** : Federal Reserve Banks, based on request from Participant or Service Provider. Components configured by the Federal Reserve Banks must be confirmed by Participants or Service Providers.

   - **Viewable in** : FedNow interface

Each Authorized Connection Profile has a Connection Party that maps to one or more Participant Profiles. The Connection Party provides the Authorized Connection Profile a central connection for MQ setup, API setup and FedNow interface access. Each Participant Profile maps to a Connection Party, owned by an Authorized Connection Profile, allowing messages to flow to and from the FedNow Service, based on the Connection Party Permissions<sup>63</sup> enabled by the Participant Profile. The Connection Party is used to maintain all connection information, including queue names and message categories for MQ messaging and the API endpoint ID.

The Connection Party ID defaults to the RTN or ETI of the Participant or Service Provider. If the Connection Party ID needs to be changed, contact the Support Center. The Connection Party ID is used to identify the Authorized Connection Profile in either the To or From elements of the Business Application Header (bah.001) for every ISO 20022 message exchanged with the service, which depends on whether the Participant sends or receives the message, respectively.

There is a one-to-one relationship between an Authorized Connection Profile and a Connection Party.

**2. Connection Point**

   - **Applicable to:** All Authorized Connection Profiles for MQ messaging and APIs.

   - **Configured by:** Federal Reserve Banks, based on request from Participant or Service Provider. Components configured by the Federal Reserve Banks must be confirmed by Participants or Service Providers.

   - **Viewable in:** FedNow interface

A Connection Point is a grouping of queues (also referred to as endpoints) maintained by a Connection Party that enables it to communicate with the FedNow Service. A Connection Party that operates independent data centers may use Connection Points to map queues to a specific data center, enabling data center affinity. A Connection Party with multiple Connection Points can disconnect or connect its Connection Points when conducting maintenance by sending a Participant Broadcast message (admi.004).<sup>64</sup>

The Participant or Service Provider that owns the Connection Party must name the Connection Point (a maximum of 35 alpha-numeric characters) and can name and configure queues that are outgoing from the FedNow Service. The queue setup for each of the Connection Points for a single Connection Party is the same. The Connection Point ID is auto-generated by the FedNow Service.

There is a one-to-many relationship between the Connection Party and Connection Point.

> 62 See Operating Procedures section, FedNow Service Messaging – APIs, for the messages supported by API. 63 See the Connection Party permissions section below. 64 Participant Broadcast message admi.004 with code FPCD and FPCR. See the Participant Broadcast section for additional details.

<!-- page 34 -->

**3. Queues (Endpoints)**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

## c. Authorized Connection Profile Status

- **Applicable to:** All Authorized Connection Profiles

- **Configured by:** Federal Reserve Banks, determined by Participant, Service Provider or Federal Reserve Bank (dependent on situation)

• **Viewable in:** FedNow interface Authorized Connection Profiles have different statuses that determine if the Participant or Service Provider can operate in the FedNow Service, send/receive messages or access the FedNow interface. All Authorized Connection Profile status changes are handled by the Federal Reserve Banks.

|**Status**|**Description of Authorized Connection Profile Status**|
|---|---|
|Inactive|<br> <br>• A status for an initial Authorized Connection Profile<br>• The Participant<sup>65</sup>and Federal Reserve Bank can update the Participant Profile via the FedNow interface while in inactive status<br>• Messages cannot be sent and/or received<br>• Status remains inactive until theprofile setupis complete and an effective date<sup>66</sup>is set|
|Pending Activation|• A status for an Authorized Connection Profile that has been assigned an effective activation date<br>• The Participant<sup>67</sup>and Federal Reserve Bank can update the Participant Profile via the FedNow interface while in pending<br>activation status<br>• Messages cannot be sent and/or received<br>• Status remains pending activation until the FedNow Service funds transfer day rollover to the indicated effective date, typically<br>7:01p.m. ET|
|Active|<br> <br>•<br>A status for an Authorized Connection Profile once the effective cycle day has commenced<br>•<br>The Participant<sup>68</sup>and Federal Reserve Bank can update the Participant Profile via the FedNow interface while in active status<br>•<br>Enables the Participant to use the FedNow Service if its Participant Profile is also active<br>•<br>If the Authorized Connection Profile has Credit Transfer and Payment Return Message Receiving permissions, the Authorized<br>Connection Profile must be signed on to the FedNow Service to receive pacs.008 andpacs.004 messages.|
|Pending Deactivation|•<br>A status for an Authorized Connection Profile that has a deactivation date set<br>•<br>The Participant<sup>69</sup>and Federal Reserve Bank can update the Participant Profile via the FedNow interface while in pending<br>deactivation status<br>•<br>Messages can be sent and/or received<br>•<br>Status remains pending deactivation until the FedNow Service funds transfer day rollover to the indicated deactivation date,<br>typicallyat 7:01p.m. ET|

65 User’s ability to update profiles is controlled by subscriber level-access and permissions.

66 Effective date is decided by the Participant.

- 67 User’s ability to update profiles is controlled by subscriber-level access and permissions.

68 User’s ability to update profiles is controlled by subscriber-level access and permissions.

69 User’s ability to update profiles is controlled by subscriber-level access and permissions.

<!-- page 35 -->

|Deactivated|• A deactivated status when the existing RTN/ETI is no longer in use for the FedNow Service occurs when the effective cycle day<br>has commenced<br>• Participant Profiles mapped to the Authorized Connection Profile will no longer be able to use the connection<br>• Authorized Connection Profile subscribers cannot access the FedNow interface<br>• When an Authorized Connection Profile is deactivated but it has Credit Transfer and Payment Return Message Receiving<br>permissions, the FedNow Service signs off those Participant Profiles<br>• An Authorized Connection Profile can be reactivated onlyby goingthrough the onboarding process|
|---|---|
|Suspended|<br>•<br>A status that restricts<sup>70</sup>a Participant’s access to the FedNow Service for any reason<br>•<br>Messages cannot be sent and/or received using this Authorized Connection Profile<br>•<br>Authorized Connection Profile subscribers cannot access the FedNow interface<br>•<br>When an Authorized Connection Profile is suspended but it has Credit Transfer and Payment Return Message Receiving<br>permissions, the FedNow Service signs off those Participant Profiles<br>`o`<br>Once the profile is unsuspended, if the Authorized Connection Profile has Credit Transfer and Payment Return<br>Message Receiving permissions, the Participant Profiles will need to sign back on to the FedNow Service to receive<br>pacs.008 and pacs.004 messages.|

70 The Federal Reserve Banks maintain the right to terminate or restrict a Participant’s access to the FedNow Service for any reason.

<!-- page 36 -->

# **8.3. How to Configure or Request Profile Changes**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be_**

**_provided access to this section during the FedNow Service onboarding process._**

<!-- page 37 -->

# **8.4. FedNow Profile Considerations (Service Providers and Multiple Profiles)**

- **a. Service Providers and Participants using Service Providers**

- **b. Participants using a Correspondent**

- **c. Participant with One Participant Profile Mapped to Multiple Connection Parties d. Participant with Multiple Participant Profiles**

## a. Service Providers and Participants using Service Providers

- A Service Provider and its Participant financial institution (FI) need to coordinate ownership of activities related to profiles and connections. The Service Provider can be responsible for all Participant Profile management activities or play a more limited role.

**FedNow Interface Permissions**

The Service Provider(s) and Participant must coordinate how permissions and responsibilities are managed, especially if a Participant is using multiple Service Providers. This includes determining who can edit Participant Profile configurations through the FedNow interface, send and/or receive different message types, and request and receive reports. If the Service Provider has FedNow interface edit access for a Participant Profile, the Service Provider must inform the Participant about changes made in the FedNow interface on behalf of the Participant (e.g., if the maximum transaction value limit was modified), as needed.

Multiple Service Providers may have the ability to edit the FedNow interface for a Participant. It is the responsibility of the Participant and Service Provider(s) to manage the communication about changes made. A Participant that enables<sup>71</sup> a Service Provider(s) to edit the FedNow interface is allowing the Service Provider(s) to update its Participant Profile and request changes that the Federal Reserve Banks configure. If multiple Service Providers have view or edit access to a Participant profile in the FedNow interface, the Service Provider can view the other Service Provider’s Connection Party Name, ID and assigned permissions.

#### **Broadcast Messages and Reports**

The FedNow Service sends broadcast messages as well as end of day and adhoc reports for RTN activity to the Connection Party. The Service Provider is responsible for conveying all relevant messages and reports (or report alternatives) to its Participant(s).

#### **Suspension**

If a Participant Profile that connects via a Service Provider’s Authorized Connection Profile is suspended, the Support Center will work to inform the Service Provider of the suspension. The Service Provider also can see the profile is suspended using the FedNow interface. If the Participant is a Customer Credit Transfer Send and Receive or Receive Only Participant, the Service Provider receives a FedNow broadcast (admi.004) that the Participant has signed off.

b. Participants using a Correspondent

**Liquidity Management Transfers (LMT)**

For a Participant using a Correspondent for settlement, its Correspondent may choose to allow LMT Send and Receive or LMT Receive Only participation types to be enabled for the respondent by reaching out to the Support Center. If LMT capabilities are allowed by the Correspondent, the respondent may request the desired LMT participation type to be enabled by contacting the Support Center.

71 See the Connection Party permissions in the FedNow Participant Profile section.

<!-- page 38 -->

#### **Financial Institution Net Send Limit (NSL)**

For Participants using a Correspondent for settlement, the Correspondent may choose to set a net send limit on the direct respondent’s value message activity by entering a threshold value in the FedNow interface. If a net send limit is set for the direct respondent, the direct respondent, including subaccounts and OSRTNs, can view the limit in the FedNow interface. Direct respondents should contact their Correspondents for any questions related to the net send limit and/or rejections observed due to the existence of a net send limit.

#### **Correspondents Managing Profiles**

Participants may have Correspondents that are acting as a Service Provider to manage their Participant Profile. If the Correspondent respondent relationship is terminated, it is the responsibility of the respondent to ensure that the Correspondent no longer has access to manage their profile, if applicable. Respondents can determine via the FedNow interface, if they have access, or reach out to Support Center.

## c. Participant with One Participant Profile Mapped to Multiple Connection Parties

A Participant may have multiple Connection Parties mapped to a Participant Profile.

Considerations for a Participant with multiple connection parties:

- Only one Connection Party is permissioned for _Receiving Credit Transfer and Payment Return_ and _Nonvalue Message Receiving._ However, when the Receiving FI has multiple Connection Parties, the FedNow Service attempts to send certain nonvalue messages to the Connection Party related to the message flow which may be different than the Connection Party permissioned for _Receiving Credit Transfer and Payment Return_ and _Nonvalue Message Receiving_ . See table in the _Queue_ section below for more information.

- • Only one Connection Party is permissioned for _Receiving LMT Messages._

- Only two Connection Parties are permissioned for _Receiving Correspondent Debit/Credit Notification._

- A Connection Party that is permissioned to receive EOD reporting receives reports containing **<u>all</u>** activity for the Participant, regardless of which Connection Party processed the messages.

- A Connection Party that is permissioned to access the FedNow interface via General Account Management permissions for a Participant can view some message details via the Adhoc Query Tool for **<u>all</u>** activity for the Participant, regardless of which Connection Party processed the messages.

For example, financial institution X has a Participant Profile with a participation type of Customer Credit Transfer Send and Receive and Liquidity Management Transfer Send and Receive. Financial institution X is mapped to two Connection Parties. Both Connection Parties can send all value messages (pacs.008, pacs.004 and pacs.009). However, both Connection Parties cannot receive all value messages. Only one Connection Party can have permission to receive all pacs.008 and pacs.004 messages (including nonvalue messages) and only one (either the same or different) can receive all LMT messages (pacs.009).

Figure F displays three examples of configuration options for a Participant with multiple Connection Parties.

<!-- page 39 -->

#### **Figure F**

## d. Participant with Multiple Participant Profiles

A financial institution can have multiple Participant Profiles if it has multiple RTNs enabled on the FedNow Service. A financial institution with multiple Participant Profiles can be mapped to one or more Connection Parties. Figure G shows two examples of configuration options for a financial institution with more than one Participant Profile.

<!-- page 40 -->



<!-- page 41 -->

# **9. FedNow Interface on FedLine Solution Overview**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

# **10. Risk Mitigation**

The FedNow Service provides tools that allow Participants and/or Correspondents to implement risk mitigation functionality.

# **10.1. Financial Institution Net Send Limit**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

# **10.2. Fraud Mitigation Tools**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 42 -->

# **10.3. Fraud Mitigation Tools - Participant Negative List**

- **a. Overview b. Negative List – Functionality**

- **c. Processing Instant Payments Using the Negative List**

## a. Overview

The FedNow Service offers Participants an option to help mitigate fraud using a negative list. This option is intended to augment the Participant’s internal fraud mitigation practices. The negative list provides Participants an option to include an additional business validation check during payment processing to reject instant payment messages going to or coming from an RTN and account number (an entry pair) in precise elements that match a specific entry pair included in the sending or receiving financial institution’s negative list. Each Participant setup for fraud mitigation tools will have a single negative list applicable for all of that Participant’s managed RTNs.The negative list is managed by Participants through uploading the file to the FedNow Service interface. The negative list is applied to instant payments for any of the Participant’s RTNs in the managed RTN group; it is not applied to all instant payments across the network. The FedNow interface provides appropriately credentialed subscribers the ability to look up an exact matching record of an entry pair within their negative list.

The FedNow Service determines which negative list(s) to apply to a given instant payment by looking at the instructing agent RTN (Sender FI) and instructed agent RTN (Receiver FI). If neither the instructing agent RTN nor instructed agent RTN are members of a managed RTN group, then a negative list check does not occur for that instant payment. When a message is sent, the FedNow Service validates the message against the entry pairs from a determined negative list by pulling the debtor agent RTN with Sender account number (Sender) and the creditor agent RTN with Receiver account number (Recipient). Within FedNow ISO 20022 messages, the instructing agent and debtor agent should be the same RTN and the instructed agent and creditor agent should be the same RTN.<sup>72</sup>

## b. Negative List – Functionality

Once setup, all instant payment messages sent to or from the managed RTN(s) are checked against the Participant’s negative list. For each entry pair, the

Participant provides instructions for transfer restrictions, such as:

- **Restrict send only** (messages sent to this entry pair are rejected)

- **Restrict receive only** (messages received from this entry pair are rejected)

- • **Restrict both send and receive activity** (messages where this entry pair is either the sender or the receiver are rejected)

A message rejected by the Sender FI’s negative list results in a FedNow payment status rejection (pacs.002) to the Sender FI with a code indicating that the Sender’s negative list was the reason for rejection. A message rejected by the Receiver FI’s negative list results in a FedNow payment status rejection (pacs.002) to the Sender FI with a code indicating fraud controls were the reason for rejection. In a situation where the Receiver FI chooses only to restrict receiving messages from an entry pair, the Receiver FI is not made aware of a rejection via ISO message or reporting.

For managed RTN(s) setup for the negative list processing option, the negative list check occurs within a timed threshold during the FedNow Service validation phase of message processing. If the negative list checking process exceeds the time limitation, a warning code is logged to indicate a timeout, and the message is

72 See the FedNow Service ISO 20022 Implementation Guide for details on debtor and creditor agents.

<!-- page 43 -->

not checked against the negative list and continues processing.<sup>73</sup> This check is performed within the payment timeout clock time restrictions.<sup>74</sup> Participants should review their Account Activity Details Report (AADR) or use the Adhoc Query Tool in the FedNow interface to view these messages and any associated timeout warning codes (F004).

#### **Negative List Maintenance**

An FI may view or update its negative list at any time via the designated administrative RTN. Participants set up for the negative list must ensure that they have sufficient subscribers for the administrative RTN to manage their negative list without support from the Federal Reserve Banks.

Participants designate specific entry pairs (RTNs and account numbers) from other financial institutions to be checked during the processing of all pacs.008 and pacs.004 messages for managed RTNs, which is designed to help mitigate risks due to a suspicious counterparty. The Participant is not permitted to add a negative list entry pair from its own institution, as the negative list is not designed to manage which accounts within an FI can send or receive transactions.

Entry addition or removal can occur at any time and become effective in near-real-time. For each entry pair added to the negative list, the following information is required:

- **Entry Pair** `o` Financial institution Routing Transit Number (RTN)

   - Account number (case-sensitive)

- **Transfer Restriction:** Indicates whether the identified entry pair cannot send and/or receive instant payment messages `o` **Restrict send only** (messages sent to this entry pair are rejected) `o` **Restrict receive only** (messages received from this entry pair are rejected) `o` **Restrict both send and receive activity** (messages where this entry pair is either the sender or the receiver are rejected)<sup>75</sup>

Participants can add or delete multiple entry pairs by logging in to the Participant Profile of the administrative RTN and uploading a batch file through the FedNow interface. If a change to an existing entry pair is required, it should be deleted in one batch file upload, then added with the new restrictions in a subsequent batch file upload. A template of the batch file is available for Participants to download via the FedNow interface. Participants can generate an export of their current negative list at any time through the FedNow interface.<sup>76</sup> Participants should review their negative list summary via the FedNow interface prior to — and after — uploading a new negative list so that changes between the two can be identified and/or confirmed. Before adding a new negative list, it is recommended that Participants download their existing list. For additional historical data control, it is recommended for Participants to maintain previously uploaded negative lists.<sup>77</sup>

While both the Sender FI’s and Receiver FI’s negative lists are checked during message processing, entries within each list are not shared with other Participants in the FedNow Service network.

As referenced in Operating Circular 8, the Federal Reserve Banks maintain the right to add or remove entries from a negative list for any reason, including to improve processing efficiency of the FedNow Service or address other operational issues.

> 73 In the unlikely event that a pacs.008 or pacs.004 message is sent through the FedNow Service and should be screened by a Sender or Receiver FI’s negative list but fails to do so, and a timeout warning message is not logged, the Federal Reserve Banks will endeavor to inform any affected Participants with sufficient details regarding any sent or received transactions that were processed but not checked against the negative list.

74 See the Payment Timeout Clock in the Value Messages section for complete details.

75 Refer to the FedNow Technical Specifications, available on the FedNow DevRel resource, for complete details.

76 See FedNow interface How-To Guide for additional details.

> 77 The negative list and any previous entry pairs are removed and irretrievable from the FedNow Service if, and when, all RTNs are removed from a managed RTN group.

<!-- page 44 -->

## c. Processing Instant Payments Using the Negative List

After FI setup and creation of the negative list by the administrative RTN, messages are checked for all managed RTNs.

|**Processing **<br>|**steps using the negative list**<br>|
|---|---|
|<br>**Step 1:**|Sender FI sends an instant payment to the FedNow Service.|
|<br>**Step 2:**|FedNow Service receives the instant payment message and begins the negative list checking process.|
|<br>**Step 3:**|As part of the negative list checking process, the FedNow Service determines if either the Sender (instructing agent) RTN or Receiver<br>(instructed agent) RTN is in the managed RTN group for the negative list. Where one or both RTNs are in a managed RTN group, the<br>service performs a validation check of the entry pairs (with spaces, dashes and forward slashes omitted) in the message against the<br>negative list(s)established bythe FI(s)for the applicable RTN(s).|
|<br>**Step 4:**|The sender and receiver entry pairs (debtor agent and creditor agent RTNs) in the instant payment message<sup>78</sup>are checked against the<br>entry pairs in each Participant’s negative list. The service either forwards the message for processing or, if there is an exact entry pair<br>match, rejects the message according to the Participant’s specified transfer restrictions (Restrict Send Only, Restrict Receive Only or<br>Restrict Both Send and Receive).|
|<br>**Step 5a:**|<br>**If the instant payment message successfully passes negative list validation**(i.e., neither Sender FI nor Receiver FI has an exact<br>match in either negative list),the messagepasses through the remainingFedNow Service validations and continuesprocessing.|
|<br>**Step 5b:**|**If the negative list(s) processing exceeds the allotted time threshold before completing the negative list validation**, the message<br>bypasses the negative list validation and continues message processing.|
|**Step 5c:**|**If the instant payment messages contain an entry pair that exactly matches an entry pair in an applicable negative list**, it is<br>rejected by the FedNow Service based on the specified transfer restrictions. The Sender FI receives a FedNow payment status rejection<br>(pacs.002) with the appropriate error code.<sup>79</sup><br>• If a Participant has questions about the processing or rejection of an instant payment message, it can contact the Support Center.|

> 78 For a pacs.004 to be checked against the negative list, the FI must populate the Debtor Agent element under the Party header of the ISO message.

> 79 See Error Codes and Descriptions Appendix for additional details.

<!-- page 45 -->

# **10.4. Fraud Mitigation Tools - Account Activity Thresholds**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

# **10.5 Fraud Mitigation Tools – Network Intelligence**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 46 -->

# **11. Fraud Reporting**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 47 -->

# **12. Request for Payment Warranties and Expectations**

- **a. RFP Warranties**

- **b. Expectations on Sender FI**

- **c. Suspected Breaches of the RFP Warranty d. Process to Address Disputes and Seek a Return of Funds**

## a. RFP Warranties

A Request for Payment (RFP) allows a Participant, on behalf of itself or its end customer, to request a payment from another Participant or their end customer.<sup>80</sup> The Request for Payment (RFP) Warranty, which is set forth in the Operating Circular 8 section related to nonvalue messages, requires that RFPs are sent by Participants only for legitimate purposes.

Whether an RFP is sent for a legitimate purpose may depend on the nature of the underlying transaction for which payment is sought. If the customer of the Sender FI is a business, an RFP is not sent by the Sender FI for a legitimate purpose if its business customer seeks payment for anything other than: (i) a current sale or transaction; or (ii) an amount that is due, owed or otherwise previously agreed by the Receiver FI’s customer to be paid to the Sender FI’s business customer. Alternatively, if the customer of the Sender FI is an individual, an RFP is sent in breach of the RFP Warranty if it is not reasonable for the Receiver FI’s customer to have expected to receive the RFP. Further, for the avoidance of doubt, any use of RFP contrary to requirements under applicable law, including laws prohibiting unfair, deceptive, or abusive acts or practices, would not be for a legitimate purpose.

Dissatisfaction with the quality or delivery of goods and services should not give rise to a breach of the RFP Warranty unless additional circumstances indicate the RFP was not sent for a legitimate purpose.

## b. Expectations on Sender FI

Under Operating Circular 8, Sender FIs (FIs sending the RFP) are expected to monitor use of RFP to identify abuses by themselves and/or their customers. At minimum, monitoring must include risk-based procedures to track the volume of RFPs sent by customers to identify potential anomalous activity. In addition, Sender

FIs must review, and incorporate into their monitoring, any reports or other information received regarding a customer’s use of RFP.

In addition to monitoring, Sender FIs must also have procedures in place to investigate anomalous activity related to RFP use by itself or its customers. Such procedures must include, at a minimum, an inquiry with the relevant customers to confirm that the customers’ use of RFP aligns with requirements established by the Sender FI. In addition, such procedures should provide for remedial action that may be taken to address misuse of RFP by customers.

c. Suspected Breaches of the RFP Warranty

If a Participant receives an RFP, sends a corresponding credit transfer (pacs.008) that is settled, and subsequently determines that the RFP warranty was breached, the Participant may seek a return of funds by sending an ISO 20022 Return Request (camt.056) (code **WNTB** ) message within 95 calendar days. Return Request (camt.056) messages sent with a WarrantyBreach ( **WNTB** ) reason code are not cancellation requests for purposes of UCC Article 4A.

All Participants with Credit Transfer Send and Receive with Receive RFP participation type must be able to send and receive camt.056 messages<sup>81</sup> . If the Participant cannot initiate a camt.056 message due to internal technical issues or other business reasons, the Participant may contact the Support Center to obtain instructions for an alternative means for seeking a return of funds.

80 See Request for Payment (RFP) (pain.013) section for additional details.

> 81 See FedNow Service ISO Messaging Charts for additional details.

<!-- page 48 -->

If fraud is suspected, the Participant must include fraud and scam classification information in the Return Request,<sup>82</sup> per Appendix C of Operating Circular 8 in

accordance with the procedures outlined in the section, Process to Address Disputes and Seek a Return of Funds.

## d. Process to Address Disputes and Seek a Return of Funds

Participants may seek a return of funds sent in response to an RFP that they reasonably believe was in breach of the RFP Warranty. This is done via Return Request (camt.056) or through alternative procedures obtained by contacting the Support Center. Both processes are designed to relay information between FIs regarding whether an RFP was sent in breach of the RFP Warranty. The claim must be submitted within 95 calendar days of the date the credit transfer was settled. If no credit transfer was sent in response to an RFP that the Receiver FI believes may have been sent in breach of the RFP Warranty, the Receiver FI should

nevertheless inform the Sender FI of the allegedly breaching RFP to enable the Sender FI to incorporate the report into its monitoring procedures.

If the process outlined below is insufficient to resolve the dispute, the matter must be addressed outside the FedNow Service.<sup>83</sup> Note, the Reserve Banks will not

make any determination regarding the sufficiency of a claim that an RFP Warranty was breached, or otherwise evaluate claims.

Prior to initiating a claim for breach of the RFP Warranty, the Receiver FI must make a determination, based on facts collected through reasonable diligence, that the RFP Warranty was breached.

The following table provides instructions for the process to seek a return of funds associated with an alleged breach of warranty.

|**Method**|**Required Steps**|
|---|---|
|**Return Request**<br>**(camt.056)**<br>**Message**<sup>**84**</sup>|<br> <br> <br> <br> <br>**Receiver of the RFP**:<br>1.<br>Initiate a Return Request (camt.056) to request a return of funds within 95 calendar days of the date the underlying credit transfer<br>settled. Within the camt.056, the Participant must set the reason code to “**WNTB**” and additionally include:<br>1.<br>ISO Message ID of the underlying Credit Transfer.<br>2.<br>End-to-End ID of the underlying Credit Transfer.<br>3.<br>Relevant contact information at the Receiver FI that is responsible for receiving messages concerning this request.<br>4.<br>In the Additional Information element of the camt.056 message, include:<br>a.<br>Any information from its end customer, the Receiver FI’s diligence or elsewhere which supports its claim.<br>b.<br>The reason why the Receiver FI determined that the RFP Warranty was, in fact, breached.<br>c.<br>If the Receiver FI believes the RFP Warranty was breached for a reason that includes fraud, also include the necessary<br>classification codes and identifiers<sup>85</sup>. For example, the reason code is set to “**WNTB**” and the Additional Information<br>element contains a fraud type code, scam type code and suspected party, as described in the Fraud Reporting:<br>Submission Process section.<br>1.<br>Any information that cannot be accommodated within the camt.056 should be communicated bilaterally between the Receiver FI and<br>the Sender FI outside of the FedNow Service.<br>**Sender of the RFP**:<br>1.<br>Investigate the claim of the breach of the RFP Warranty.|

- 82 See Fraud Reporting section for additional details.

> 83 FedNow Participants can utilize the <u>Exception Resolution Service (ERS) to communicate with other FedNow participants.</u>

84 See Payment Return and Return Request section for additional details. 85 See Fraud Reporting: Preparation section for additional details.

<!-- page 49 -->

- a. To obtain any information not included within the camt.056 message, the Sender FI should refer to the contact information included in the camt.056 message provided by the Receiver FI.

   2. Respond to the claim by midnight ET of the next business day after receiving the camt.056.<sup>86</sup> a. If rejecting the return request, include a statement as to why the RFP Warranty was not breached, or a statement with any supporting information indicating that the Sender FI has already provided the Receiving FI a remedy in at least the full amount of the payment. The statement should have sufficient specificity to allow the Receiver FI to confirm that the remedy was provided.

- 86 See Return Request (camt.056) and Payment Return (pacs.004) and Consolidated Response Times sections for additional details.

<!-- page 50 -->

# **13. FedNow Service Messaging**

- **a. Overview**

- **b. System Preparation**

- **c. Messaging Capabilities**

- **d. Duplicate Messages**

## a. Overview

The FedNow Service supports two methods of data exchange with Participants<sup>87</sup> : Message Queueing (MQ) and Application Programming Interface (API). MQ is the primary model for exchanging messages with the FedNow Service and other Participants, while APIs offer an optional alternative for certain data-sharing and retrieval functions. MQ transports ISO 20022 XML messages as well as FedNow-specific XML payloads (e.g., key-exchange messages), whereas APIs provide a synchronous request/response model for data exchange.

All messages sent to the FedNow Service must follow applicable specifications, which may include FedNow Service technical specifications, REST API specifications, and FedNow Service ISO 20022 message specifications. Specifications are available on the FedNow DevRel resource or via MyStandards<sup>®</sup> web portal.

## b. System Preparation

System preparation applies to all Participants intending to send messages and receive responses from the FedNow Service; therefore, these requirements must be

implemented and integrated into Participant applications before sending messages. System preparation and requirements include:

- Connection to the FedNow Service, including meeting technical, operational and security protocols.

- Accuracy of the message contents prior to sending the message to the FedNow Service.

- Message queues (endpoints) are established with the FedNow Service.

- Active public key(s) for message signature.

- Use of a reliable time server.

- A unique message identifier,<sup>88</sup> also referred to as the unique message ID, assigned to each new message.

- Message follows message size requirements.

- Appropriate syntax is followed:

   - XML for ISO 20022 Messages

   - `o` JSON for API requests

- Participant Profile (RTN) has an active status and is enabled to send or receive the message.

- Message is sent by an authorized sender.

- Sending and Receiving FIs are FedNow Participants.

**When receiving messages, ensure:**

- Message is signed with an active FedNow Service public key.<sup>89</sup>

> 87 See Authorized Connection Profile section for additional details on profile configuration requirements.

88 See the ISO 20022 Specifications for additional details.

89 For steps to follow if not signed with an active public key, see Message Signing section.

<!-- page 51 -->

- Message has a unique message ID in the Business Applications Header.<sup>90</sup>

- Proper syntax is followed.<sup>91</sup>

## c. Messaging Capabilities

#### **Business Application Header**

A Business Application Header (BAH) is required for all ISO 20022 messages sent through the FedNow Service, whether sent by FedNow Participants or the FedNow Service.

|<br>**ISO 20022 Message**|**Used by**|**Delivery**<br>**Method**|**Message Functionality**|
|---|---|---|---|
|Business Application Header|FedNow|MQ|Contains information the FedNow Service or Participant uses to determine appropriate processing|
|<br>(BAH)<br>**head.001**|<br>Service<br>Participants||of the business message (pacs.008, pain.013, etc.). It is used to serve as a bridge between the<br>business content of an ISO 20022 message and the protocols (technical and connectivity<br>requirements) used to transmit the message.<sup>92</sup>|

#### **Value Messages**

Value messages initiate a funds transfer and are processed and settled through the FedNow Service via the Master Account of the Participant or its Correspondent.

|<br>**Message/Capability**|**Used by**|**Delivery**<br>**Method**|**Message Functionality**|
|---|---|---|---|
|<br>Customer Credit Transfer<br>**pacs.008**|Participants|MQ|<br>Instructs the FedNow Service about a single payment where either the initial sender or final<br>receiver, or both, are not FIs.|
|<br>Payment return<br>**pacs.004**|Participants|MQ|Return of previously received funds. May be used to fulfill obligations to report fraudulent Customer<br>Credit Transfers by including the Fraudulent Payment (FR01) reason code.|
|<br>Liquidity Management Transfer<br>**pacs.009**|Participants|MQ|Instructs a single payment where both sender and receiver are financial institutions.|

> 90 For steps to follow if not unique message ID, see Duplicate Messages from the FedNow Service section.

> 91 For steps to follow if not in proper format, see Error Code and Description section.

> 92 Reference the FedNow Service ISO 20022 Implementation Guide for additional details on the Business Application Header and the FedNow Service Technical Specifications, available on the FedNow DevRel resource, for additional details on the protocols.

<!-- page 52 -->

#### **Nonvalue Messages**

Nonvalue messages are used to request payment, report the processing status of previously exchanged funds transfer messages, request returns, request more information, and respond to those various requests.

The FedNow Service groups nonvalue messages into an inquiry sub-category. This additional category is used for queue management when sending inquires to the FedNow Service that do not require another Participant to respond – account report requests (camt.052) and payment status requests to FedNow Service (pacs.028).

|<br>**Message/Capability**|**Used by**|**Delivery**<br>**Method**|**Message Functionality**|
|---|---|---|---|
|RFP<br>**pain.013**|Participant|MQ|<br>Request funds on behalf of a recipient.|
|RFP response<br>**pain.014**|Participant|MQ|Processing status of an RFP previously sent through the FedNow Service.|
|<br>RFP cancellation request<br>**camt.055**|Participant|MQ|<br>Request to cancel a previously sent RFP (pain.013).|
|<br>RFP cancellation request<br>response<br>**camt.029**|Participant|MQ|<br>Processing status of an RFP cancellation request.|
|<br>Information request<br>**camt.026**|Participant|MQ|Request the Participant or customer to provide further information on a previously sent Customer<br>Credit Transfer (pacs.008), payment return (pacs.004) or request for payment instruction<br>(pain.013).|
|<br>Information request response<br>**camt.029**|Participant|MQ|<br>Processing status of a previously received information request (camt.026).|
|<br>Additional payment information<br>**camt.028**|Participant|MQ|Respond to an information request (camt.026) with additional information about the initial<br>Customer Credit Transfer (pacs.008), return of funds (pacs.004) or request for payment instruction<br>(pain.013).|
|<br>Return request<br>**camt.056**|Participant|MQ|Request a Participant to return some or all of a previously settled value message. Also, may be<br>used to meet fraud reporting obligations by indicating a fraudulent transaction using the fraudulent<br>(FRAD) reason code or a breach of RFP warranty with WNTB reason code.|
|<br>Return request response<br>**camt.029**|Participant|MQ|<br>Processing status of a previously sent return request (camt.056).|
|<br>Payment status request<br>**pacs.028**|Participant|MQ|<br>Request the processing status of a previously sent pacs.008, pacs.009 or pacs.004 message from<br>the FedNow Service.|
|<br>Payment status request<br>**pacs.028**|Participant|MQ|<br>Request the processing status of a previously sent pacs.008, pacs.004 or pain.013 message from<br>another Participant.|
|<br>Participant payment status<br>**pacs.002**|Participant|MQ|In response to a previously received pacs.008 or pacs.004 message, inform the FedNow Service<br>about the processing status of a previously received pacs.008 or pacs.004 message.|
|<br>FedNow payment status<br>**pacs.002**|FedNow<br>Service|MQ|Informs the recipient of the processing status of a value message. Indicates the final state of a<br>transaction and whether the transaction has settled (funds transferred between master accounts)<br>or was rejected (no movement of funds).|

<!-- page 53 -->

#### **System Messages**

System and administrative messages are used by either the FedNow Service or Participants to communicate Participant status, events or the rejection of messages sent through the FedNow Service...

|**Message/Capability**|**Used by**|**Delivery**<br>**Method**|**Message Functionality**|
|---|---|---|---|
|<br>Message reject<br>**admi.002**|Participant|MQ|Inform the FedNow Service that the Participant cannot process the message sent by FedNow<br>Service.|
|<br>Message reject<br>**admi.002**|FedNow<br>Service|MQ|Inform the Participant that the FedNow Service has rejected the message.|
|<br>FedNow broadcast<br>**admi.004**|FedNow<br>Service|MQ|<br>Notify FedNow Participants via their Connection Party(ies) of a FedNow Service or<br>FedNow Participant event.|
|<br>Participant broadcast<br>**admi.004**|Participant|MQ<br>API<br>(specific to<br>ping)|Notify the FedNow Service of a Participant event or query whether there is a connection (ping) to<br>the FedNow Service.|
|Retrieval request<br>**admi.006**|Participant|MQ|<br>Request copies of messages previously sent or received.|
|<br>FedNow system response<br>**admi.011**|FedNow<br>Service|MQ|<br>Respond to a FedNow Participant broadcast (admi.004).|
|<br>Receipt acknowledgement<br>**admi.007**|FedNow<br>Service|MQ|<br>Inform the Participant that a previously sent message was successfully processed by the FedNow<br>Service and delivered to the intended receiver.|
|<br>Receipt acknowledgement<br>**admi.007**|Participant|MQ|Inform Sender FI that a previously sent message has been received by the Receiver FI.|
|<br>FedNow Participant file<br>**admi.998**|FedNow<br>Service|MQ<br>FedNow<br>interface<br>API|A list of active Participants and the FedNow services enabled, including the ability to send and/or<br>receive Customer Credit Transfers and receive requests for payment.|
|Signed-Off Participant List|Participant|API|The Signed-Off Participant List is available exclusively via API request and provides a list of RTNs<br>currently signed off of the FedNow Service.|

#### **Reporting Messages**

The FedNow Service provides reports on each RTN’s activity, including value and nonvalue messages. Reports can be provided at the master/primary RTN, subaccount RTN or other secondary RTN (OSRTN) levels.

|**Message/Capability**|**Used by**|**Delivery**<br>**Method**|**Message Functionality**|
|---|---|---|---|

<!-- page 54 -->

|<br>Account Reporting Request<br>(Participant and<br>Correspondent)<br>**camt.060**|Participant|MQ<br>API<br>(specifically<br>for<br>balance)<br>FedNow<br>interface|<br>Request the FedNow Service to send one of the following account reports.<br>•<br>**Account Balance Report:**Provides account balance reports for Master Accounts and a<br>subset of the account balance report for subaccounts.<br>•<br>**Account Activity Totals Report:**Provides account activity totals, including value<br>messages and nonvalue messages.<br>•<br>**Intraday Account Activity Totals Report:**Provides account activity totals on demand<br>throughout a cycle day, including value messages and nonvalue messages.<br>•<br>**Account Activity Details Report:**Provides account activity details, including value<br>messages and nonvalue messages.<br>•<br>**Correspondent Account Activity Totals Report:**Provides Correspondents with total<br>account activity for all value messages successfully processed for all respondents.<br>•<br>**Correspondent Intraday Account Activity Totals Report:**Provides account activity<br>totals on demand throughout a cycle day, including value messages.<br>•<br>**Correspondent Account Activity Details Report**: Provides Correspondents with details<br>on account activity for all value messages successfully processed within the<br>Correspondent’s account.|
|---|---|---|---|
|<br>Account Reports (Totals and<br>Details)<br>**camt.052**|FedNow<br>Service|MQ|Provides the requested report based on report code to the Participant or Correspondent.|
|<br>Account Debit/Credit<br>Notification<br>**camt.054**|FedNow<br>Service|MQ|Provides a Correspondent with real-time notification of a value message (pacs.008, pacs,004 and<br>pacs.009) that was settled by the FedNow Service for its respondent.|
|Network Intelligence|Participant|API|<br>The Network Intelligence API<sup>93</sup>allows sending financial institutions to request information, data<br>insights, via an API to help better assess the overall risk of a potential payment.|

d. .Duplicate Messages

##### **Duplicate Messages from Participants**

FedNow Participants must use a unique message identifier for ISO 20022 messages, including when resubmitting a message that was previously rejected. The FedNow Service rejects messages that do not have a unique ID, responding with a message reject (admi.002) and applicable reason code.<sup>94</sup> If the Participant is unsure of the message status after the payment timeout clock<sup>95</sup> has expired, the Participant should take the following actions before submitting another message:

1. Inquire about the message status using a payment status request (pacs.028) to the FedNow Service or use the search function in the Adhoc Query Tool via the FedNow interface to retrieve the status.

   - a. If the FedNow Service has received and processed the message, the Participant receives a FedNow payment status (pacs.002) or the Adhoc Query Tool search displays the status.<sup>96</sup>

      - If additional details on the message are needed, use the Adhoc Query Tool or the Account Activity Details Report (AADR).

      - If needed, send a retrieval request (admi.006) indicating the unique message ID of the message to be retrieved. The FedNow Service returns a copy of the original message.

93 See Fraud Mitigation Tools – Network Intelligence section for additional details.

- 94 See Error and Warning Codes and Descriptions for additional details.

95 See Value Message Overview Section for timeout clock details.

96 See Adhoc Query Tool section for additional details.

<!-- page 55 -->

- b. If the payment status request (pacs.028) returns an error indicating no message was found or if the Adhoc Query Tool search does not return the message, the FedNow Service likely did not process the message. If the Participant wants to resend the message, then they should ensure it

   - includes a new unique message ID.

- c. If issues persist, the Participant should call the Support Center to inquire about the status.

**Duplicate Messages from the FedNow Service**

Participants must validate that all messages received from the FedNow Service have a unique message ID in the Business Application Header. It’s possible for Participants to receive a duplicate message for any message type from the FedNow Service. Participants must be prepared to recognize and not process such messages in order to avoid processing the message more than once. The duplicate message will be an identical copy of the previously delivered message, including the Business Application Header<sup>97</sup> and the message ID in the Business Application Header. Participants must take the following steps to ensure the message is unique:

1. Confirm the message ID in the Business Application Header is unique.

   - a. If unique, continue processing.

   - b. If a duplicate message, do not process:

      - For pacs.008 and pacs.004 messages: Participants must match the original payment message (pacs.008 or pacs.004) with the settlement notification — FedNow payment status (pacs.002). If the Participant receives a duplicate settlement notification, the duplicate must be ignored.

      - For Liquidity Management Transfers: The Sender FI must match the original payment message (pacs.009) with the settlement notification — FedNow payment status (pacs.002). The Receiver FI must review the message ID of the pacs.009 and confirm it is not a duplicate before posting.

      - For nonvalue and system messages: Participants must review the message ID and ignore duplicates.

97 The Possible Duplicate warning will not be indicated in the BAH.

<!-- page 56 -->

# **14. System Messages**

# **14.1. Participant Broadcast Message (admi.004)**

- **a. Overview b. Additional Details**

- **c. Participant Broadcast Message Flows**

## a. Overview

A Participant broadcast message notifies the FedNow Service of a Participant event. Participant broadcast messages all use the ISO 20022 message admi.004 but include different codes to add detail on the purpose of the broadcast.

- b. Additional Details

#### **Broadcast Message Events**

The table below outlines the events that would require a FedNow Service Participant to send a broadcast message to the FedNow Service. The table also includes the event code that is included in the admi.004 message, description and occurrence.

|**Code**|**Event**|**Description**|**Occurrence**|
|---|---|---|---|
|**PING**<sup>**98**</sup>|**Connection Check**|FedNow Participant checks connection to the FedNow Service|<br>• Following initial setup on FedNow Service<br>• Only as required to check connectivity|
|**FPOF***|**Participant Offline**|A FedNow Participant or FedNow Service Connection Party<br>signing off from the FedNow Service|• As needed|
|**FPON***|**Participant Online**|A FedNow Participant or FedNow Service Connection Party<br>signingon to the FedNow Service|<br>• When first signing onto the FedNow Service<br>• As needed after signing off|
|**FPCD**|**Connection Point**<br>**Disconnect**|A FedNow Participant disconnecting a Connection Point from<br>the FedNow Service|• Required for additional Connection Points<sup>99</sup><br>• As needed|
|**FPCR**|**Connection Point**<br>**Reconnect**|A FedNow Participant reconnecting a Connection Point to the<br>FedNow Service|• As needed after disconnecting|

_* A Participant event that results in a FedNow Service broadcast message to all other Connection Parties._

#### **Connectivity Check (Ping)**

The connectivity check message can be used to ping the FedNow Service to verify connectivity, Ping API for API connectivity or admi.004 PING for MQ connection. If the Participant is connected, the FedNow Service responds within seconds with a FedNow Service system response (admi.011 or API response). The ping is the first message Participants send to the FedNow Service to validate their initial active connections. The ping message may be used if a Participant did not receive the

- 98 Ping for API Connection is also available. See the FedNow Service Technical Specifications, including the REST API Technical Documentation, available on the FedNow DevRel resource.

> 99 Need to disconnect until setup is completed.

<!-- page 57 -->

expected message to confirm connectivity. However, Participants are not expected to ping the FedNow Service with any regularity. The FedNow Service does not validate the message signature of a ping.

#### **Participant/Connection Party Sign On or Sign Off**

The functionality of signing on and off (via admi.004 code FPON or FPOF) is reserved for Participants and Connection Parties<sup>100</sup> that are enabled (via Participation Type and Connection Party Permissions<sup>101</sup> ) to receive pacs.008 and pacs.004 messages. Therefore, only these Participants and Connection Parties are required to be signed on to the FedNow Service. LMT only or Settlement only Participants do not need to sign onto the FedNow Service to receive and/or send messages. If a Participant or Connection Party without receive-enabled Credit Transfers tries to sign on, the FedNow Service rejects the message. When a pacs.008 or pacs.004 message is sent to a Participant, the FedNow Service validates that both the Participant Profile and Connection Party are signed on; if either is signed off, the message is rejected as shown in the following table.

|**Scenario**(All scenarios assume the Connection Party has Credit<br>Transfer and Payment Returnpermissions)|**Result after last step**|
|---|---|
|1.<br>RTN (Participant Profile) is signed on<br>2.<br>Connection Partysigns off|Pacs.008 or pacs.004 messages sent to RTN are rejected due to Connection Party<br>beingsigned off|
|1.<br>RTN is signed on<br>2.<br>Connection Party signs off<br>3.<br>Connection Partysigns back on|Pacs.008 or pacs.004 messages sent to RTN are NOT rejected|
|1.<br>RTN is signed on<br>2.<br>Connection Party signs off<br>3.<br>RTN signs off<br>4.<br>Connection Partysigns back on|Pacs.008 or pacs.004 messages sent to RTN are rejected due to RTN being signed<br>off|
|1.<br>RTN is signed off<br>2.<br>Connection Party is signed off<br>3.<br>RTN signs on|Pacs.008 or pacs.004 messages sent to RTN are rejected due to Connection Party<br>being signed off|
|1.<br>RTN is signed off<br>2.<br>Connection Partysigns on|Pacs.008 or pacs.004 messages sent to RTN are rejected due to RTN being signed<br>off|
|1.<br>RTN is signed off<br>2.<br>Connection Party signs on<br>3.<br>RTN signs on|Pacs.008 or pacs.004 messages sent to RTN are NOT rejected|

Upon activation, all Participant Profiles are signed off by default and therefore must be signed on before the Participant can start receiving pacs.008 or pacs.004 messages. Upon activation, all Connection Parties are defaulted to signed on. An initial sign on message is not needed for the Connection Party.

After signing on via admi.004 code FPON, a Connection Party or Participant can sign off via admi.004 code FPOF or via the FedNow interface. When ready to sign back on to the FedNow Service, this must be done via admi.004 code FPON and cannot be done via the FedNow interface.

A Participant Profile or Connection Party may use the sign off message (admi.004 code FPOF) during maintenance windows or other events when it cannot receive and respond to pacs.008 and pacs.004 messages. If necessary, the Federal Reserve Banks will sign off a Participant or Connection Party on their behalf. Signing

100 A Connection Party can be owned either by a Participant or Service Provider. See the Authorized Connection Profile section for additional details. 101 See the FedNow Profile section for additional details.

<!-- page 58 -->

off from the FedNow Service instructs the FedNow Service to reject any pacs.008 and pacs.004 messages to a Receiver FI that is an impacted RTN. All other messages continue to flow to the RTN, and the RTN may initiate any message while signed off, including value messages. A Participant or Connection Party should limit the time that it is signed off in accordance with the service level expectations.<sup>102</sup>

When an individual Participant Profile is signed on/off, a FedNow broadcast (admi.004 code FPON or FPOF) is sent to all Connection Parties including the Participant Profile’s Connection Party, informing them of the sign on/off. When a Connection Party is signed on/off, a FedNow broadcast (admi.004 code FPON or FPOF) is sent to all other Connection Parties listing the impacted RTNs. The Connection Party is required to communicate with the Participants they support as needed. The Connection Party that signed on/off is not sent the FedNow broadcast.

Participants and their Service Providers should check to see if the Receiver FI is active on the service and signed on before sending a pacs.008 and pacs.004 message to the Receiver FI. While other messages are sent to the signed-off Participant, processing and responding to other types of messages potentially may be delayed if the FI is performing maintenance, with potential implications for customer experience.

The guidelines to distinguish signing on/off via a Participant broadcast (admi.004 code FPON or FPOF) to a Participant Profile (RTN) versus a Connection Party:

||**How to sign**|**on: Sign-on via ISO message (admi.004 FPON**|**):**|
|---|---|---|---|
|**Profile Type**|**Message Details**<br>|**Additional Information**|**Example**|
|Participant Profile|The Event Parameter element<br>must contain the Routing Transit<br>Number (RTN) that needs to be<br>signed on|<br>•<br>Signs on the Participant Profile listed in the<br>Event Parameter element.<br>•<br>Participant Profiles need to be signed on<br>individually.|<EvtInf><br><EvtCd>FPON</EvtCd><br><EvtParam>XXXXXXXXX</EvtParam><br><EvtTm>2022-09-27T15:13:06.5872283-<br>04:00</EvtTm><br></EvtInf>|
|Connection Party|The Event Parameter element<br>must be left blank|<br>•<br>Signs on the Connection Party and all<br>applicable Participant Profiles under that<br>Connection Party that were not signed off at<br>a Participant Profile level.<br>•<br>If the Participant Profile was signed off prior<br>to signing on the Connection Party, the<br>Participant Profile remains signed off until a<br>sign-on is sent with the RTN in the Event<br>Parameter element.|<EvtInf><br><EvtCd>FPON</EvtCd><br><EvtTm>2022-09-27T15:13:06.5872283-<br>04:00</EvtTm><br></EvtInf>|
|**Profile Type**|**How to sign**<br>**Message Details**<br>|**off: Sign-off via ISO message (admi.004 FPO**<br>**Additional Information**|**F):**<br>**Example**|
|Participant Profile|The Event Parameter element<br>must contain the RTN that needs<br>to be signed off|•<br>Signs off the Participant Profile listed in the<br>Event Parameter element.<br>•<br>Participant Profiles need to be signed off<br>individually.|<EvtInf><br><EvtCd>FPOF</EvtCd><br><EvtParam>XXXXXXXXX</EvtParam><br><EvtTm>2022-09-27T15:13:06.5872283-<br>04:00</EvtTm><br></EvtInf>|

> 102 For additional details, see Service Level Expectations Appendix.

<!-- page 59 -->

|Connection Party|The Event Parameter element|•<br>Signs off the Connection Party and all|<EvtInf>|
|---|---|---|---|
||must be left blank.|applicable Participant Profiles under that<br>Connection Party.|<EvtCd>FPOF</EvtCd><br><EvtTm>2022-09-27T15:13:06.5872283-<br>04:00</EvtTm><br></EvtInf>|

#### **Connection Point Disconnect/Reconnect**

The purpose of the Connection Point disconnect/reconnect (via admi.004 code FPCD or FPCR) is to allow a Connection Party with multiple connection points to perform maintenance on a Connection Point while allowing messages to flow to its other Connection Points.<sup>103</sup> While the Connection Point is disconnected, the FedNow Service sends new messages to other Connection Points associated with the Connection Party. If a Connection Party with only one Connection Point tries to disconnect, the admi.004 is rejected by the FedNow Service.

To disconnect, the Connection Party sends an admi.004 with code FPCD, which the FedNow Service acknowledges with an admi.011 message. The Connection Party reconnects its Connection Point by sending an admi.004 with code FPCR and the FedNow Service responds with an admi.011 message. Connection Point disconnections and reconnections can occur only via ISO messaging, not the FedNow interface. The FedNow Service does not send a broadcast message to other Connection Parties about a connect or disconnect.

Connection Points default to connected. If a Connection Party that is operating in the production environment adds an additional Connection Point, these

Connection Points must be disconnected via admi.004 with code FPCD until the setup is complete.

> 103 See the Technical Specifications, available on the FedNow DevRel resource, for additional details.

<!-- page 60 -->

## c. Participant Broadcast Message Flows

#### **Connectivity Check (Ping)**

|**Who**|**Required Steps**|
|---|---|
|**Sender FI**|Sends a Participant broadcast message (admi.004) to the FedNow Service to check connectivity, include the appropriate report identification code<br>**PING.**|
|**FedNow**<br>**Service**|<br> <br>If connected, the FedNow Service:<br>1.<br>Receives the broadcast message from the Participant.<br>2.<br>Within seconds, sends a FedNow Service system response (admi.011) to the Participant to confirm its connection to the FedNow Service.<br>Limited validations are run on the ping message.<br>If not connected,the FedNow Service does not respond.|

#### **Sign On/Off**

##### Sign-off is denoted throughout in parenthesis

|**Who**|**Required Steps**|
|---|---|
|**Sender FI**|<br>Send a broadcast message to the FedNow Service to sign on (or sign off).<br>Include the appropriate report identification code**FPON**for sign on (**FPOF**for sign off).|
|**FedNow**<br>**Service**|<br>Receives broadcast message (admi.004) from Sender FI and runs through all applicable validations:<br>•<br>Valid message signature<br>•<br>Valid message size<br>•<br>XML Syntax<br>•<br>Authorized sender<br>•<br>Confirm unique message ID<br>•<br>FedNow Service ISO 20022 schema rules are followed<br>•<br>Valid participation type if signing on/off an RTN<br>•<br>Valid connection party permission if signing on/off a connection party<br>•<br>Event time not future dated<br>If message fails validations, the FedNow Service rejects the message immediately and send the Sender FI a**Message Reject (admi.002)**with the<br>appropriate reason code.|
|**FedNow**<br>**Service**|<br> <br>If message passes validations:<br>1.<br>Signs the Participant on (off) the FedNow Service and updates its profile and status in the FedNow interface.<br>2.<br>Sends a FedNow Service response (admi.011) to the Participant to confirm the successful sign on (sign off) to the FedNow Service.<br>3.<br>Sends a FedNow Service broadcast (admi.004) to all other Connection Parties to inform them that the Participant<sup>104</sup>is now signed on (off).|

> 104 If the Connection Party is signing off, the FedNow broadcast does not go to the signed off Connection Party.

<!-- page 61 -->

#### **Connection Point Disconnect/Reconnect**

##### Reconnect is denoted throughout in parenthesis

|**Who**|**Required Steps**|
|---|---|
|**Sender FI**|Send a broadcast message to the FedNow Service to disconnect (reconnect) a Connection Point.<br>Include the appropriate report identification code**FPCD**(**FPCR**reconnect).|
|**FedNow**<br>**Service**|<br>Receives broadcast message (admi.004) from Sender FI and runs through all applicable validations<br>•<br>Valid Message Signature<br>•<br>Valid Message Size<br>•<br>XML Syntax<br>•<br>Authorized Sender<br>•<br>Confirm Unique Message ID<br>•<br>FedNow Service ISO 20022 Schema Rules followed<br>•<br>Not disconnecting only (or last) connection point; at least one connection point must remain connected<br>•<br>Event time not future dated<br>If message fails validations, FedNow Service rejects the message immediately and send a**Message Reject (admi.002)**with the appropriate<br>reason code to the Sender FI.|
|**FedNow**<br>**Service**|<br>If message passes validations:<br>1.<br>Disconnects (reconnects) the indicated Connection Point.<br>2.<br>Sends a FedNow Service system response (admi.011) to the FedNow Participant to confirm the successful Connection Point disconnect<br>(reconnect) from the FedNow Service.<br>3.<br>The FedNow Service routes new messages from the disconnected Connection Party to one of the other Connection Points associated with<br>the Connection Party. When reconnected,the FedNow Service routes messages to anyof the connected Connection Points.|

<!-- page 62 -->

# **14.2. FedNow Service Broadcast Messages (admi.004)**

- **a. Overview**

- **b. Additional Details**

## a. Overview

A FedNow Service broadcast message notifies FedNow Participants via their Connection Parties of a FedNow Service or Participant event. Connection Parties are expected to share relevant information with their Participants. FedNow broadcast messages have unique message IDs; Participants with multiple Connection Parties may receive multiple broadcast messages with the same message ID. Connection Parties should automatically ingest these messages into their system and take necessary action.

If the FedNow Service’s broadcast message is unavailable at any point in time, it is possible that broadcast messages will then be sent out of sequence. It is recommended that Participants note the time stamp of broadcast messages in order to take any necessary action.

- b. Additional Details

#### **Broadcast Message Events**

The table below outlines events that would require the FedNow Service to send broadcast messages, which are sent to all Connection Parties regardless of permissions.

|**Code**|**Event**|**Description**|**Occurrence**|
|---|---|---|---|
|**FPOF**|**Participant**<br>**Offline**|A FedNow Participant has signed off and cannot receive pacs.008 and pacs.004<br>messages.|As needed|
|**FPON**|**Participant**<br>**Online**|<br>A FedNow Participant has signed on to the FedNow Service and can receive pacs.008<br>and pacs.004 messages.|As needed|
|**EXTN**|**System**|The FedNow Service cycle day has been extended.|As needed|
||**Extension**|Note: Only one broadcast message is sent to inform of an extension.||
|**ROLL**|**System Rollover**|The FedNow Service has rolled over to the next cycle day.|Daily|
|**FNKY**|**FedNow Keys**|The FedNowService has established a new keyfor message signing.|As needed|

#### **Participant Offline and Online**

To avoid rejections, Sender FIs should not send pacs.008 and pacs.004 messages to signed-off Participants when they receive a FedNow Service broadcast message indicating the Participant has signed off. Once the Participant signs back on again, a new FedNow Service broadcast message informs all Connection Parties that pacs.008 and pacs.004 messages can again be sent to the Participant.

If a Participant or ACP is suspended, the FedNow Service signs them off, as applicable. A FedNow Service broadcast for Participant Offline (FPOF) is sent and

includes the list of RTNs that use this ACP to receive Customer Credit Transfers (pacs.008 and pacs.004).

<!-- page 63 -->

#### **System Rollover and Extension**

When the FedNow Service rolls to the next cycle day, a FedNow Service broadcast is sent at approximately 7 p.m. ET to inform all Connection Parties about the cycle roll. If the FedNow Service cycle day is extended (e.g., due to a Fedwire extension), a FedNow Service broadcast message informs Connection Parties but does not indicate new timing. Instead, a second system rollover broadcast is sent when the cycle day rolls.

#### **FedNow Keys**

Connection Parties receive a broadcast message when the FedNow Service establishes a new key pair. When Participants receive the FedNow Broadcast message informing of a new key, they should check if any FedNow Service public keys have expired or were revoked. The FedNow Service may start using the new key immediately, so Participants should be prepared to use it to validate messages sent by the FedNow Service. See the required actions below:

|**Who**|**Required Steps**|
|---|---|
|**FedNow**|1.<br>Establishes a new key pair|
|**Service**|2.<br>Sends a FedNow Broadcast message (admi.004) to all Connection Parties with code FNKY|
|**FedNow**|3.<br>Receive FedNow Broadcast message (admi.004)|
|**Participant**|4.<br>Retrieve the latest active FedNow public keys via the FedNow interface or send_Get FedNow Service active keys_MQ message<sup>105</sup>|

105 See the Technical Specifications, available on the FedNow DevRel resource, for additional details.

<!-- page 64 -->

# **14.3. FedNow Participant List (admi.998)**

- **a. Overview**

- **b. Additional Details**

- a. Overview

The FedNow Participant list (admi.998) is the message that provides a daily list of all active<sup>106</sup> FedNow Participants who can receive or send and receive instant payments or receive requests for payment. The FedNow Service automatically sends the Participant list at the start of the FedNow Service cycle day. The Participant List can also be retrieved via the FedNow interface or API request.<sup>107</sup>

- b. Additional Details

#### **Participant List Content**

The list captures all RTNs activated on the FedNow Service that are enrolled in specific participation types (listed below). Details in the Participant list include:

- FI Name

- FI RTN

- Enrolled participation in at least one of the following:

   - **Credit Transfer Receive Only (CTRO):** Participants allowed to receive instant payments through the FedNow Service or send payment returns

      - through the FedNow Service.

   - **Credit Transfer Send and Receive (CTSR):** Participants that may both send and receive instant payments through the FedNow Service.

         - **Request for Payment Receive (RFPR):** _If applicable,_ Participants can receive a request for payment (pain.013), present it to the end customer and respond to the request for payment (pain.014). Without this service enabled, an RFP message sent to the Participant is rejected by the FedNow Service.

Participant list does **not** include:

- RTNs only enabled for Liquidity Management Transfers (LMTs) or Settlement Only

- Signed-on or signed-off Status

   - This status is communicated with a FedNow Service broadcast message (admi.004) to all Participants

   - Once a Connection Party is activated on the FedNow Service, the Participant Broadcast message (admi.004) (FPON/FPOF) is used to determine and continuously track the signed-on or signed-off status of other Participants.

#### **Participant List Implementation**

The Participant list is used to identify active FedNow Participants and specific enrolled services. To ensure a Receiver FI is enabled to receive a given message type, Sender FI systems should check the latest Participant list and FedNow broadcast (admi.004) messages before sending instant payments or RFP messages to the FedNow Service.

For new Participants, their RTN and Participation Type details are available on the Participant List the day the profile is activated. Once activated, they must send a sign-on broadcast in order to start receiving any pacs.008 or pacs.004 messages. For current Participants, their RTN and Participation Type details are available on

106 Includes Participants with the Participant Profile status of active, suspended or pending deactivation.

> 107 See the FedNow Service Technical Specifications, including the REST API Technical Documentation, available on the FedNow DevRel resource.

<!-- page 65 -->

the Participant List when their profile is in an active state. They may sign off and on the FedNow Service at any time throughout the day. All Participants should

store their latest sign on/off status to check before sending pacs.008 or pacs.004 messages or RFP messages to the FedNow Service.

#### **Delivery of Participant List**

The Participant list is delivered to all Connection Parties at the start of a new FedNow Service cycle day. Delivery of the report from the FedNow Service is expected to be no longer than 10 minutes following the cycle day rollover. Connection Parties are expected to share the list with all Participants they connect to the FedNow Service as needed. The Participant list can be requested via API or downloaded in XML format via the FedNow interface, at any time, although the list changes only at the start of each FedNow Service cycle day.

If a Participant changes their participation type intraday, a Sender FI receives a rejection if the new participation type does not support the message sent. For example, if a Participant changes from Credit Transfer Send and Receive with RFP to Credit Transfer Send and Receive intraday, the participation type change is effective immediately and is reflected in the Participant list at the start of the new cycle day. If a Sender FI tries to send an RFP (pain.013) after the participation type has changed, the message is rejected by the FedNow Service. The Sender FI should check the Participant list at the start of the next cycle day.

<!-- page 66 -->

# **14.4. Signed-Off Participant List**

   - **a. Overview**

   - **b. Additional Details**

- a. Overview

The Signed-Off Participant List, available exclusively via API<sup>108</sup> request, provides a list of RTNs currently signed off<sup>109</sup> of the FedNow Service. If a pacs.008 or pacs.004 message is sent to an RTN that is signed off, it is rejected by the FedNow Service. The Signed-Off Participant List can be retrieved at any time.

- b. Additional Details

#### **Sender Expectations and Recommended Usage**

Sender FIs are expected to send pacs.008 and pacs.004 messages to Participants that are enabled and signed on to the FedNow Service.

The Signed-Off Participant List can be used:

- When a Connection Party is first activated to retrieve the current list of signed-off RTNs

- If the Connection Party had any issues and may have missed broadcast messages

- If the Connection Party is not aware of the status of an RTN

#### **Signed-Off List Content**

When requested, if there are RTNs currently signed off, the response includes:

   - Effective Time/Date: Time at which the information was generated

   - FI Name

   - FI RTN

- If there are no RTNs signed off, a success response is sent with no additional values.

> 108 See the FedNow Service Technical Specifications, including the REST API Technical Documentation, available on the FedNow DevRel resource.

- 109 See Participant Broadcast Message (admi.004) for additional details on signing on/off of the FedNow Service.

<!-- page 67 -->

# **14.5. Receipt Acknowledgement (admi.007)**

- **a. Overview**

- **b. Receipt Acknowledgement from the FedNow Service**

- **c. Receipt Acknowledgement from the Receiver FI**

- **d. Receipt Acknowledgement in the Operating Procedures**

## a. Overview

The receipt acknowledgement (admi.007) is used by both the FedNow Service and Participants. Its purpose is to inform the message sender that the message was received and is being processed, for messages not bound by the timeout clock. All Participants are required to send the receipt acknowledgement (admi.007) as soon as they receive any nonvalue message listed below:

- Request for payment (RFP) (pain.013)

- RFP response (pain.014)

- RFP cancellation request (camt.055)

- RFP cancellation request response (camt.029)

- Information request (camt.026)

- Information request response (camt.029)

- Additional payment information (camt.028)

- Return request (camt.056)

- Return request response (camt.029)

- Payment status request to Participant (pacs.028)

b. Receipt Acknowledgement from the FedNow Service

A receipt acknowledgement (admi.007) sent by the FedNow Service to the Sender FI confirms the sender’s nonvalue message passed the required FedNow Service validations, was successfully processed and delivered to the intended Receiver FI. If the Sender FI does not receive this receipt acknowledgement, the FedNow Service likely did not process the message. The Sender FI should send a new request with a unique message ID. If the Participant repeatedly does not receive the admi.007 from the FedNow Service, the Participant should check the connection to the FedNow Service with a ping (admi.004) message.

<!-- page 68 -->

## c. Receipt Acknowledgement from the Receiver FI

A receipt acknowledgement (admi.007) sent by the Receiver FI to the Sender FI acknowledges message receipt. For messages that require additional responses and more time, the recommended response times<sup>110</sup> should be followed in addition to the required admi.007 (for example, the responses in relation to an RFP are still recommended in addition to the admi.007).

The admi.007 sent by the Receiver FI must reference an ISO message the FedNow Service has record of for the FedNow Service to send the admi.007 to the Sender FI.

If the Participant does not receive a receipt acknowledgement from the Receiver FI, the Sender FI should assume the Receiver FI did not receive the message. This could be caused by Receiver FI downtime that causes the message to expire or be dropped from the Receiver FI queue. If the Participant did not receive an admi.007 as expected, follow the guidelines below:

- For requests (pain.013, camt.055, camt.026, camt.056 or pacs.028 messages) the Sender FI can send a new request with a unique message ID.

- For request responses (pain.014, camt.029 and camt.028) the Participant does not need to send an additional response. The Sender FI is responsible for retrieving and reviewing response messages.

If the Participant does not receive any admi.007s from various Receiver FIs or the FedNow Service, the Participant should check its connection to the FedNow Service with the ping (admi.004) message.

d. Receipt Acknowledgement in the Operating Procedures Multiple message flows described in these Operating Procedures include receipt acknowledgement (admi.007) sending and receiving from both the FedNow Service and Receiver FI. The admi.007 is not included in the step-by-step flows. Instead, see the callout at the beginning of the applicable message flows.

> 110 See Consolidated Response Times Appendix for additional details.

<!-- page 69 -->

# **14.6. Retrieval Request (admi.006)**

- **a. Overview b. Retrieval Request – Functionality**

- **c. How to Process a Retrieval Request (admi.006)**

## a. Overview

Participants use a retrieval request message (admi.006) to obtain a copy of messages<sup>111</sup> previously sent or received. This capability can be useful to support Participants’ operational processes — for example, the ability to retrieve copies of messages for reconciliation reviews. Correspondents cannot use the retrieval request to retrieve copies of messages sent by Respondents.

## b. Retrieval Request – Functionality

##### **Profile Requirements**

When a retrieval request is sent, the FedNow Service validates that the Connection Party sending the retrieval request was a party in the message that is being requested. If not, the request fails.

##### **Time Frame**

Message retrieval requests are available for messages sent and received that have passed FedNow Service validations within the current calendar day or up to seven prior calendar days.

##### **Number of Messages Retrieved**

In a single request, the Participant can retrieve up to 50 individual messages sent or received. Larger quantities require multiple retrieval requests. The unique message ID must be included for each message copy requested. The FedNow Service responds with a separate message for each retrieved copy or an admi.002 for those not found.

##### <u>Guidelines for requesting multiple retrieval requests:</u>

|<br>**Retrieval Request**|<br>**Result**|
|---|---|
|<br> <br>Request for copies of 50 messages.<br>FedNowService can returnall messages.|<br>Participant receives 50 individual copies for each message.|
|<br> <br>Request for copies of 50 messages.<br>FedNow Service can return 48 of 50 messages.|<br>  <br>Participant receives 48 individual copies for each message available and two rejects (admi.002) for<br>those not available or found.<br>Rejection includes the Reason Description field which indicates the message ID(s) that cannot be<br>provided.|
|<br> <br>Request for copies of multiple messages.<br>Theretrieval requestfailsmessagevalidations.|Participant receives 1 rejection message (admi.002) indicating the retrieval request failed a validation.|

The Participant should confirm message ID accuracy before resubmitting any retrieval requests. Contact the Support Center for additional support, as needed.

> 111 Detailed list of messages that are available via retrieval request listed in below section.

<!-- page 70 -->

##### **Retrieval Request Versus Payment Status Request**

A retrieval request (admi.006) may _not_ be used to inquire about the status of a recently sent message, as the response to an admi.006 is a copy of the original message (does not include the final status). Instead, Participants should use a payment status request (pacs.028) or the Adhoc Query Tool via the FedNow interface to obtain the processing status of a previously sent message.<sup>112</sup>

##### **Available Retrieval Request Messages**

The table below lists messages that can and cannot be retrieved using a retrieval request (admi.006). For messages where an FI is both the Sender and Receiver FI of the message, the retrieval request returns the message they sent.

For messages that cannot be retrieved with an admi.006, Participants can resubmit the message, if applicable. For nonvalue messages, an admi.006 can only be used for the nonvalue messages from another Participant; the retrieval request cannot be used for retrieving a message the FedNow Service sent to reject the request (pain.014 and camt.029). The pacs.028 message under Excluded Messages can be obtained from the Adhoc Query Tool.

|**INCLUD**|<br>**ED VALUE MESSAGES**|**INC**|**LUDED NONVALUE MESSAGES**<sup>113</sup>||<br>**EXCLUDED MESSAGES**|
|---|---|---|---|---|---|
|<br>**ISO**<br>**Code**|<br>**Description**|<br>**ISO**<br>**Code**|<br>**Description**|<br>**ISO**<br>**Code**|<br>**Description**|
|<br> <br> <br>pacs.008<br>pacs.009<br>pacs.004|<br>  <br>  <br> <br>Customer Credit<br>Transfer<br>LMT<br>Payment return|<br> <br> <br> <br> <br> <br> <br> <br>pain.013<br>pain.014<br>camt.056<br>camt.029<br>camt.055<br>camt.029<br>camt.026<br>camt.029<br>camt.028|<br> <br> <br> <br> <br> <br> <br> <br> <br>RFP<br>RFP response<br>Return request<br>Return request response<br>RFP cancellation request<br>RFP cancellation request response<br>Request for information<br>Request for information response<br>Additional payment information|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>pacs.028<br>pacs.002<br>admi.002<br>admi.004<br>admi.006<br>admi.007<br>admi.011<br>admi.998<br>camt.052<br>camt.054<br>camt.060|<br> <br>  <br> <br>  <br> <br> <br>  <br> <br> <br>  <br>Payment status request - to FedNow and to<br>Receiver FI<br>FedNow or Participant payment status<br>Message reject<br>Participant and FedNow broadcast<br>Retrieval request<br>Receipt acknowledgement<br>FedNow system response<br>Participant list<br>Account activity reports<br>Account credit/debit notifications<br>Account reporting request|

> 112 See the Value Messages section of the FedNow Service Operating Procedures for more on payment status request messages.

> 113 For nonvalue messages, an admi.006 can only be used for the nonvalue messages from another Participant; the retrieval request cannot be used for retrieving a message the FedNow Service sent to reject the request (pain.014 and camt.029).

<!-- page 71 -->

## c. How to Process a Retrieval Request (admi.006)

#### **1. Validation Stage**

|**Who**<br>|**Required Steps**<br>|**If No Exceptions**<br>|**If Exceptions Occur**<br>|**Action(s) to Correct Failure**<br>|
|---|---|---|---|---|
|<br>**Sender**<br>**FI**|<br>Send the retrieval request (admi.006)<br>to the FedNow Service, including the<br>message ID and message name for<br>every message copy requested up to a<br>limit of 50 per request.|<br> <br>FedNow Service receives<br>request with all necessary<br>details.|FedNow Service does not<br>receive the retrieval request.|If a response from the FedNow Service is not<br>received within seconds, submit a new request.<br>Note: If the request includes multiple message IDs,<br>response from the FedNow Service could take<br>longer.|
|<br>**FedNow**<br>**Service**|<br>Receive the retrieval request<br>(admi.006) message from Sender FI<br>and run through all applicable<br>validations (listed below).|<br>Message passes all<br>validations.|<br>Message fails validation and<br>the FedNow Service rejects<br>the message and sends a<br>Message Reject (admi.002)<br>with the appropriate reason<br>code to the Sender FI. The<br>validations are listed below.|<br> <br> <br>1.<br>Review the error code description, details in<br>Error Codes and Descriptions section.<br>2.<br>Take necessary steps to correct the error<br>identified and ensure all subsequent messages<br>sent to FedNow Service meet requirements. If<br>necessary, resend the retrieval request<br>(admi.006).|
|<br>**Validatio**|<br>**ns for Retrieval Request (admi.006)**||||
|•<br>V<br>•<br>V<br>•<br>X<br>•<br>A<br>•<br>V|<br> <br> <br> <br>alid Message Signature<br>alid Message Size<br>ML Syntax<br>uthorized Sender<br>alid Message ID with associated messag|<br>e name|•<br>FedNow Service ISO<br>•<br>Request includes a<br>•<br>Connection Party req<br>message<br>•<br>Original messages w<br>sevenprior calendar|<br>20022 Schema Rules followed<br>maximum of 50 messages requested<br>uesting was a Connection Party in the original<br>ere processed with the current calendar day or up to<br>days|

<!-- page 72 -->

#### **2. Response Stage**

|<br>**Who**|<br>**Required Steps**<br>|<br>**If No Exceptions**<br>|<br>**If Exceptions Occur**|<br>**Action(s) to Correct Failure**|
|---|---|---|---|---|
|<br>**FedNow**<br>**Service**|<br>Respond to a successfully validated<br>retrieval request message<br>(admi.006) with a copy of each of the<br>requested message(s) within<br>seconds.|<br>The FedNow Service<br>sends copies of the<br>original messages.|<br> <br>  <br>If the retrieval request was not<br>successfully processed, the FedNow<br>Service sends a message reject<br>(admi.002) to the FedNow<br>Participant<br>**OR**<br>No response from the FedNow<br>Service.|<br>  <br> <br>1.<br>Review the error code description; details in<br>Error Codes and Descriptions section.<br>2.<br>Take necessary steps to correct the error<br>identified and ensure all subsequent<br>messages sent to FedNow Service meet<br>requirements to send a new message, as<br>needed.<br>**OR**<br>If a response from the FedNow Service is not<br>received within seconds, submit a new request.<br>Note: If the request includes multiple message<br>IDs, response from the FedNow Service could<br>take longer.|

<!-- page 73 -->

# **15. Value Messages**

- **a. Value Message b. Payment Timeout Clock**

- **c. FedNow Service Rejections**

- **d. Accept Without Posting (ACWP)**

- **e. Payment Status (pacs.002)**

- **f. Payment Status Request (pacs.028)**

- **g. Account Validation**

## a. Value Messages

Value messages instruct funds to be moved between Participants and are processed and settled through the FedNow Service in the Master Account of the Participant or its Correspondent. It is recommended that Participants enable all accounts at their institution to receive value payments, but it is at the discretion of the financial institution.

All ISO 20022 messages, including value messages, are subject to FedNow Service ISO rules and guidelines, security procedures and processing standards. System preparation applies to all Participants intending to send or receive FedNow Service value messages and therefore must be implemented before sending messages. This includes following the requirements for all ISO 20022 messages<sup>114</sup> and additional value message requirements:

- Ensure an active Participant Profile is set to one of the below, as appropriate:

   - Credit Transfer Send and Receive OR Credit Transfer Receive Only.

- LMT Send and Receive OR LMT Receive Only.

- • Reference the Participant list and Broadcast Messages to validate that the intended Receiver FI is active and signed on.

- Include the time stamp(s) to determine start of the timeout clock. The time stamp<sup>115</sup> is indicated either in the message header or a creation date time element in the BAH if a time stamp<sup>116</sup> if not in the message header.

- Adhere to the FedNow Service network limits.

- Ensure that the value message is $0.01 or greater.

- Implement system to support defined receiver response time expectations.

- Validate that all messages received from the FedNow Service have a unique message ID in the Business Application Header.

## b. Payment Timeout Clock

All value messages (pacs.008, pacs.004 and pacs.009) are subject to the FedNow Service payment timeout clock, which sets expectations for those involved in the transaction.

For pacs.008 and pacs.004 messages, the payment timeout clock starts based on the time stamp included in the message header or the business application header and ends when the FedNow Service receives a response from the Receiver FI, as long as the payment timeout clock has not expired. If the payment

- 114 See the FedNow ISO 20022 Messages section for details on requirements.

- 115 Note: the creation date time element in the BAH is always required.

- 116 See the Technical Specifications, available on the FedNow DevRel resource, for additional details.

<!-- page 74 -->

timeout clock expires before sending to the Receiver FI, the FedNow Service rejects the message and sends a FedNow payment status rejection (pacs.002) to the Sender FI.

If the clock expires after the Receiver FI receives, and potentially responds, to the pacs.008 or pacs.004 messages but before settlement occurs, the FedNow Service sends a FedNow payment status rejection (pacs.002) to the Receiver FI as well.

For LMT (pacs.009) messages, the payment timeout clock starts based on the time stamp included in the message header or the business application header and ends when the FedNow Service settles the transaction.

If the payment timeout clock expires on a value message due to a Sender FI, Receiver FI or the FedNow Service, the payment is rejected and Participants receive

a rejection message. If the Sender FI wants to resend the payment message, they should ensure it includes a new unique message ID.

c. FedNow Service Rejections

If a message fails validation(s), the FedNow Service can reject value messages using message reject (admi.002) or the FedNow payment status (pacs.002) with code RJCT. The message used depends on the reason for the rejection. All rejection messages from the FedNow Service include an error code(s) to inform the Participant why the message was rejected.<sup>117</sup>

## d. Accept Without Posting (ACWP)<sup>118</sup>

Accept Without Posting (ACWP) is one of the three available responses a Receiver FI can use in its initial response to a pacs.008 or pacs.004 message. When ACWP is used in response to a pacs.008 or pacs.004 message, the FedNow Service settles the transaction with finality recording a Participant or Correspondent Master Account debit and credit to the Sender FI and Receiver FI.

Some Participants conduct real-time screening of transactions processed through the FedNow Service for legal or compliance reasons. If a Participant’s screening software generates a match that could indicate the identified recipient is not entitled or permitted to receive the payment, the Participant may respond with an Accept Without Posting (ACWP) transaction in response to a request for confirmation of the pacs.008 or pacs.004 message. The ACWP response provides the Participant an opportunity to investigate, relieving its corresponding obligation to make funds immediately available or as soon as reasonably practicable to its customer.

The Federal Reserve Banks require a Participant using the ACWP response to reject the pacs.008 or pacs.004 message (and return funds) or make funds available to the intended recipient by midnight Eastern Time of the next standard business day<sup>119</sup> (Monday through Friday, except holidays), unless the Participant continues to be concerned that the recipient is not entitled to receive the payment and taking either action would be impermissible under applicable law. In this case, the Federal Reserve Banks require the Participant to provide a pending (PDNG) response to the FedNow Service sender by the ACWP availability deadline. A status update also is required upon resolution of the Participant’s investigation and in response to inquiries from the FedNow Service sender.

117 See the Error and Warning Codes and Descriptions section for additional details.

118 See the Anti-Money Laundering and Sanction Compliance section for additional details.

119 The FedNow Service sends the pacs.008 to the FedNow Receiver for response (ACTC, RJCT, ACWP). If the FedNow Receiver responds with Accept Without Posting (ACWP) at 11:59 p.m. ET on a Wednesday (that is not a holiday), the FedNow Receiver has to investigate and resolve the concerns it had identified with the related pacs.008 by midnight ET on the next FedNow Service Funds Transfer Business Day (in this example, Thursday, that is not a holiday), unless the FedNow Receiver believes it would be or might be impermissible to reject or accept the pacs.008 or pacs.004 message under applicable law.

<!-- page 75 -->

## e. Payment Status (pacs.002)

The FedNow Service supports two types of payment status messages (pacs.002): FedNow payment status and Participant payment status. The payment status message serves different purposes based on the sender of the payment status, which is differentiated based on Instructing Agent of the pacs.002.

#### **FedNow Payment Status**

The purpose of the FedNow payment status is to either:

- a. Inform the receiver and/or sender of the final state of Customer Credit Transfer (pacs.008), payment return (pacs.004) or liquidity management transfer (pacs.009).

- b. Provide a response to a payment status request (pacs.028).

FedNow payment status messages identify the FedNow Service as the sender of the message in the Instructing Agent field of the pacs.028 using the Federal Reserve Bank identifier, i.e., 021150706. FedNow payment status message statuses are either accepted (ACSC), accepted without posting (ACWP) or rejected (RJCT). The FedNow payment status indicates the final state of a transaction and whether the transaction has settled and funds have transferred between master accounts (ACSC or ACWP) or that the transaction was rejected and there is no movement of funds (RJCT). Regardless of any previous or subsequent Participant payment status messages, the final state of funds transferring is limited to the payment status from the FedNow Service. If the FI is unsure of the final status of a transaction, they can:

- a. Send a payment status request (pacs.028) to the FedNow Service, if within current or previous cycle day

- b. Use the Adhoc Query tool in the FedNow interface, if within the past seven cycle days

- c. Use the Account Activity Details Report via ISO messaging or the FedNow interface, if within 90 cycle days

#### **Participant Payment Status**

The purpose of the Participant payment status is to:

- a. Inform the FedNow Service of the Receiver FI’s intent to accept the transaction (ACTC), accept the transaction without posting the funds (ACWP) or reject the transaction (RJCT).

- b. Provide a subsequent status to an accepted transaction (ACSC), informing the Sender FI that funds have been posted to the end customer (ACCC)<sup>120</sup> .

- c. Provide a subsequent status to an accepted without posting (ACWP), informing the Sender FI that funds have been posted to the end customer (ACCC), the transaction is rejected after investigation (RJCT), the transaction is blocked after investigation (BLCK) or the investigation is still pending (PDNG).<sup>121</sup>

- d. Provide a response to a payment status request (pacs.028) from another FI.

The Instructing Agent field for the Participant payment status is the Participant RTN. The Receiver FI should only provide subsequent statuses in alignment with the above. Any pacs.002 that is received with the Participant RTN as the Instructing Agent (b–d in above) provides supplement status information for Participants; there is no impact to settlement.

- 120 Limited validations are performed for these pacs.002s.

- 121 Limited validations are performed for these pacs.002s.

<!-- page 76 -->

## f. Payment Status Request (pacs.028)

The payment status request (pacs.028) is used to inquire about the status of a previously sent message<sup>122</sup> . The pacs.028 can either be sent to the FedNow Service or to the Receiver FI.

When inquiring about a value message, a Participant should only send a pacs.028 after the payment timeout clock has elapsed plus a few additional seconds to allow for the message to complete processing. The FedNow Service rejects the pacs.028 if the payment status request is sent while the message is still in process or before the timeout clock expires.

If the Participant needs to retrieve details of the message, the Participant should use the Adhoc Query Tool or the Account Activity Details Report (AADR). If the Participant needs a copy of the message, the Participant can send a retrieval request (admi.006).

#### **Payment Status Request to the FedNow Service**

A pacs.028 can be sent by a Participant to the FedNow Service to inquire on the status of a previously sent pacs.008, pacs.004 or pacs.009. In addition, a pacs.028 can be sent by a Participant to the FedNow Service to inquire on the status of a previously received pacs.008 or pacs.004. The FedNow Service runs through validations of the pacs.028, which includes checking that the requesting FI was a party in the original message and that the original message was sent on the current or previous calendar day. After successful completion of the validations, the FedNow Service responds to the request with a pacs.002 within seconds.

In response to a pacs.028 sent to the FedNow Service, the pacs.002 response contains the status when the FedNow Service completed processing the payment message. For example, if a Receiver FI response to a pacs.008 message is Accept Without Posting (ACWP), and the FedNow Service settled the transaction and confirmed with status ACWP, then, this status is the FedNow Service response to the pacs.028, even if the Receiver FI in the meantime offered a subsequent status update (PDNG, BLCK, etc.).

#### **Payment Status Request to another Participant**

A pacs.028 can be sent to the Receiver FI to inquire on the status of a previously sent pacs.008, pacs.004 or pain.013. The Receiver FI should respond to a payment status request immediately.

In response to a pacs.028 sent to the Receiver FI, the pacs.002 or pain.014 response contains the latest status that the Receiver FI has. For example, if a pacs.008 message was accepted by a Receiver FI with an ACWP status, the follow-up status will either be PDNG, BLCK, RJCT or ACCC. If the Receiver FI cannot trace the payment for which a status update is requested, then the Participant should send a pacs.002 RJCT with reason code AG09 (Payment Not Received) or NARR (Narrative).<sup>123</sup>

> 122 Can only be used to inquire on the status of a value message or RFP.

> 123 Codes from the ISO 20022 externalized _StatusReason1Code_ list. For more information refer to the FedNow Service ISO 20022 Implementation Guide.

<!-- page 77 -->

## g. Account Validation

The Federal Reserve considers a microdeposit to be a customer credit transfer that does not exceed the value of $1.00 and is sent for the purpose of account validation. Participants may send a microdeposit to verify ownership or status of a receiver account before making a payment. Microdeposits are allowed only if the sender or their customer already has, or is forming, a relationship with the receiver. When sending a microdeposit, a Sender FI should follow the guidelines below to provide the receiver with information to support proper processing of the transaction:

- Provide financially relevant or recognizable information for use by the receiver (i.e., utilize the _Unstructured Remittance_ field to provide additional information)

- Populate the _Service Level Proprietary_ element with code _VERI_

- Populate the _Purpose Code_ element with code _MDEP_

- If the sender is not the party with, or seeking to form, a relationship with the receiver, populate the Initiating Party element with the Party that has, or is seeking such relationship

<!-- page 78 -->

# **15.1. Customer Credit Transfer (pacs.008)**

- **a. Overview**

- **b. How to Process a Customer Credit Transfer (pacs.008)**

## a. Overview

Participants use the Customer Credit Transfer message (pacs.008) to send funds between financial institutions' end user customers. To process a payment across the FedNow Service, the Federal Reserve Banks transfer funds between Master Accounts of the Participants or Participants’ Correspondent.

## b. How to Process a Customer Credit Transfer (pacs.008)

Processing of pacs.008 occurs in four sequential stages. Steps within each stage are detailed below, along with expected outcomes, potential outcomes if exceptions or errors occur,<sup>124</sup> and Participant system actions that can resolve the issues described.

#### **1. Validation Stage**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Sender FI**|<br>Sends the pacs.008 to<br>the FedNow Service.<br>(See system and<br>message preparation<br>requirements in the<br>value messages<br>section of these<br>Operating Procedures.)|FedNow Service<br>receives pacs.008<br>from Sender FI.|FedNow Service does not receive pacs.008<br>from Sender FI.|<br>Sender FI should wait a minimum of 25 seconds<br>from the payment message time stamp to inquire<br>about its status. This can be done by:<br>1.<br>Sending a payment status request to the<br>FedNow Service (pacs.028) or searching in<br>the FedNow interface Adhoc Query Tool<br>a.<br>Status is provided if the message was<br>received and processed by the FedNow<br>Service.<br>b.<br>If FedNow Service responds, “message<br>is not found,” Participant can resend the<br>message with the same message ID<br>used for the previously sent message.<br>c.<br>If FedNow Service does not respond,<br>check connection via Ping (admi.004)<br>message.<sup>125</sup><br>2.<br>If issuespersist,contact the Support Center.|

124 The list of exceptions is not exhaustive.

125 See the Participant Broadcast section for additional details.

<!-- page 79 -->

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Service**<br>**FedNow**|Receives pacs.008<br>message from Sender<br>FI and runs through all<br>applicable validations<br>listed below.|Message passes<br>all validations and<br>is sent to the<br>Receiver FI.|Message fails a validation. Depending on the<br>reason, the FedNow Service:<br>1. Rejects the message immediately and<br>sends a message reject (admi.002) with the<br>appropriate reason code to the Sender FI.<br>2. Continues processing through validations to<br>collect any additional errors. The FedNow<br>Service then sends a FedNow payment<br>status message (pacs.002) with the<br>consolidated<sup>126</sup>appropriate error reason<br>code(s).|1.<br>Review the error code description.<sup>127</sup><br>2.<br>Correct the identified error to ensure<br>subsequent messages sent to the service<br>meet requirements.<br>3.<br>If needed, send a new message with a new<br>unique message ID.|

##### **Validations for Customer Credit Transfer**

- Valid message signature

- • Valid message size

- XML syntax

- • Authorized sender

- Confirm unique message ID

- FedNow Service ISO 20022 schema rules followed

- Sending and Receiving FIs are FedNow Participants

- Payment timeout clock has not been exceeded

- Message is not future dated

- Within Receiver FI reserved response time

- Within FedNow Service network transaction limit or Sender FI transaction limit, if configured to be less than the FedNow Service limit

- Receiver FI is active/signed on and profile is set to send/receive or receive only for credit transfers

- Sender FI is active and profile is set to send and receive credit transfers

- Sender and Receiver FIs have valid settlement relationships

- • **_If enabled and applicable:_** _Negative list, account activity threshold and net send limit check(s)_

#### **2. Response** **<u>Stage</u>**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Receiver FI**|<br>Receives and begins to<br>validate pacs.008<br>message from FedNow<br>Service.|<br>Able to open and<br>read the pacs.008<br>from the FedNow<br>Service.|<br> <br>Unable to validate the FedNow Service<br>message (e.g., unable to read, technical error).|Receiver FI:<br>1. Checks to ensure the FedNow Service public<br>keys list is up to date.<br>2. Responds to the message with the Message<br>Reject (admi.002) indicating the received<br>message was rejected.<sup>128</sup>|

   3. If issues persist, contact the Support Center.

- 126 The FedNow Service consolidates validation failures when possible.

> 127 See Error and Warning Codes and Descriptions section of these Operating Procedures.

128 Receiver FI should also call the Support Center with notification that it rejected with an admi.002. The FedNow Service does not respond to or process admi.002 messages sent from Participants.

<!-- page 80 -->

|**Who**|**Required Steps**|<br>**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Receiver FI**|Reviews message and<br>responds with:<br>• (ACTC) Accept<br>• (ACWP) Accept<br>Without Posting<br>• (RJCT) Reject<br>Receiver FI should be<br>prepared to send a<br>response to the<br>FedNow Service within<br>its configured reserved<br>response time.<br>Retains the pacs.008 to<br>use for reconciliation.|Receiver FI<br>indicates its<br>planned<br>acceptance by<br>sending a<br>Participant<br>payment status<br>(pacs.002) with<br>code ACTC to the<br>FedNow Service<br>before the<br>payment timeout<br>clock expires.|If the Receiver FI does not accept, the<br>Receiver FI can:<br>1. Indicate its planned rejection by sending a<br>Participant payment status (pacs.002) with<br>code RJCT to the FedNow Service along<br>with the reason for rejection. The rejection<br>code is used in the FedNow Service<br>payment status rejection sent to both<br>Sender FI and Receiver FI.<br>2. Send a Participant payment status<br>(pacs.002) with code ACWP to the FedNow<br>Service to indicate the pacs.008 requires<br>further investigation.<br>3. Not respond before the payment timeout<br>clock or allowable reserved time expires and<br>then the FedNow Service rejects the<br>payment.|N/A|

#### **3. Settlement Stage**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**FedNow**<br>**Service**|Processes the<br>Participant payment<br>status (pacs.002) from<br>the Receiver FI and<br>runs through all<br>applicable validations.|Message passes<br>all applicable<br>validations.|• Participant payment status (pacs.002) failed<br>one or more of the validations.<br>• Receiver FI receives a reject message<br>(admi.002) based on the failed error codes.|<br> <br> <br>If there is ample time remaining on the payment<br>timeout clock, the FedNow Service sends the<br>rejection message only to the Receiver FI to<br>provide the opportunity to:<br>•<br>Review failed validations.<br>•<br>Correct error(s).<br>•<br>Resend a valid Participant payment status<br>(pacs.002).<br>If there is not ample time remaining, the FedNow<br>Service sends a rejection message to both the<br>Sender FI and Receiver FI. If the Sender FI<br>wants to resend the message, they must use a<br>unique message ID.|
|**FedNow**<br>**Service**|<br> <br>Checks that the<br>payment timeout clock<br>has not expired for the<br>pacs.008.<br>**_Payment Timeout_**<br>**_Clock Stops_**|FedNow Service<br>prepares to settle<br>transaction.|FedNow Service rejects pacs.008 due to<br>timeout and sends FedNow payment status<br>(pacs.002) with rejection code indicating the<br>payment timeout clock expiration to Sender FI<br>and Receiver FI.|Sender FI should send a pacs.008 message with<br>a new unique message ID.|

<!-- page 81 -->

|**FedNow**<br>**Service**|<br>Confirms settlement<br>relationships, assigns a<br>settlement date and<br>settles the transaction<br>by recording it.|The transaction<br>settles with finality<br>when the FedNow<br>Service records<br>the respective<br>Master Account<br>debit and credit for<br>the Sender FI,<br>Receiver FI or<br>their respective<br>Correspondents.<br>129|<br>Unable to verify settlement relationship(s) and<br>sends FedNow payment status (pacs.002) with<br>rejection code to Sender FI and Receiver FI.|Sender and Receiver FI should use the FedNow<br>interface to confirm an accurate settlement<br>account is associated with the applicable RTN<br>within the message.|
|---|---|---|---|---|

#### **4. Notification Stage (post-settlement)**

The following table outlines the notification stage for two separate scenarios – when the Receiver FI responded with “accept” or ““accept without posting” response to a pacs.008. _Each of these are separate flows._

|**Who**<br>**_Process if R_**<br>|**Required Steps**<br>**_(required unless_**<br>**_otherwise noted in_**<br>**_orange text)_**<br>**_eceiver FI Accepted (ACTC_**<br>|**If No Exceptions**<br>**Occur**<br>**_) pacs.008_**<br>|**If Exceptions Occur**<br><br>|**Action(s) to Correct Failure**<br>|
|---|---|---|---|---|
|**FedNow**<br>**Service**|Sends FedNow<br>payment status report<br>(pacs.002) with code<br>ACSC, within seconds,<br>as confirmation to<br>Sender and Receiver<br>FIs (acknowledgment to<br>the Sender FI and<br>advice of credit to the<br>Receiver FI).|Sender FI and<br>Receiver FI<br>receive FedNow<br>payment status<br>(pacs.002)<br>confirmation that<br>the pacs.008<br>settled.<br>The FedNow<br>payment status<br>(pacs.002)<sup>130</sup>and<br>pacs.008 are both<br>used to reconcile<br>the transaction.|<br>1.<br>Sender or Receiver FI does not receive<br>FedNow payment status (pacs.002)<br>message.<br>**Or**<br>2.<br>The Receiver FI tries to send an additional<br>Participant payment status, pacs.002, with<br>code ACTC or ACWP after the transaction<br>is in a finalized status of ACSC. In this<br>case, the additional pacs.002 is dropped<br>with no additional response.|<br> <br> <br>The Participant (either Sender or Receiver FI)<br>should wait a minimum of 25 seconds from the<br>payment message creation date/time stamp to<br>inquire about its status.<br>1.<br>Sending a payment status request to the<br>FedNow Service (pacs.028) or searching in<br>the FedNow interface Adhoc Query Tool.<br>a.<br>If message was received and processed<br>by the FedNow Service, a status is<br>provided.<br>b.<br>If no response from the FedNow Service,<br>check connection via Ping (admi.004)<br>message.<sup>131</sup><br>2.<br>If issues persist, contact the Support Center.|

129 Timing of debits and/or credits in the Master Accounts may lag payment settlement.

> 130 See Payment Status (pacs.002) section for details on the difference between FedNow payment status and Participant payment status.

131 See the Participant broadcast section for additional details.

<!-- page 82 -->

|**Who**|**Required Steps**<br>**_(required unless_**<br>**_otherwise noted in_**<br>**_orange text)_**|**If No Exceptions**<br>**Occur**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**FedNow**<br>**Service**|**_If applicable and_**<br>**_enabled,_**<sup>**_132_** </sup>_sends_<br>_respective_<br>_Correspondent(s) an_<br>_account debit/credit_<br>_notification (camt.054)_|Notifies<br>Correspondent in<br>real time that<br>respondent activity<br>settled in the<br>Correspondent’s<br>Master Account.|<br>Correspondent does not receive the camt.054.|Correspondent can look up settled messages in<br>the activity reports after end-of-day processing is<br>complete.|
|**Sender FI**|**_Best practice_: **_Upon_<br>_receipt of_<br>_acknowledgment_<br>_(FedNow payment_<br>_status, pacs.002)_,_notify_<br>_end customer of_<br>_successful or_<br>_unsuccessful_<br>_transaction._|End customer is<br>made aware of<br>status of the<br>payment transfer.|<br>End customer is not made aware of the status<br>of the payment.|N/A|
|**Receiver FI**|Upon receipt of advice<br>of credit (FedNow<br>payment status,<br>pacs.002) and<br>matching it to the<br>pacs.008, makes the<br>funds available to the<br>recipient<br>immediately.<sup>133</sup>|Funds are<br>available.|N/A|N/A|
||<br>**_Best practice:_**_Notify_<br>_recipient of funds_<br>_availability._|<br>Recipient is made<br>aware of transfer<br>and funds<br>availability.|Recipient is not made aware of the transfer<br>and funds availability.|N/A|

132 Only applicable for Correspondents.

133 As soon as practicable, but no longer than a few seconds.

<!-- page 83 -->

|**Who**|**Required Steps**<br>**_(required unless_**<br>**_otherwise noted in_**<br>**_orange text)_**|**If No Exceptions**<br>**Occur**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
||<br>**_Best practice:_**_Send_<br>_Participant payment_<br>_status (pacs.002) with_<br>_code ACCC to the_<br>_FedNow Service_<br>_indicating funds have_<br>_been made available to_<br>_the end recipient_<br>_(confirmation of_<br>_posting)._|<br>FedNow Service<br>receives<br>Participant<br>payment status<br>(pacs.002),<br>validates<br>message. If<br>successful,<br>provides status<br>update to Sender<br>FI.|FedNow Service is not aware that the funds<br>have been made available and therefore,<br>cannot inform Sender FI.<br>**-or-**<br>Participant payment status (pacs.002) fails<br>validation.|Receiver FI can:<br>1.<br>Review the error code description.<sup>134</sup><br>2.<br>Correct the identified error(s) to ensure<br>subsequent messages sent to FedNow<br>Service meet requirements.<br>3.<br>As needed, send a new message with a new<br>unique message ID.|
|**FedNow**<br>**Service**|If provided by Receiver<br>FI, delivers the<br>confirmation of posting<br>Participant payment<br>status (pacs.002) with<br>code ‘ACCC’ to the<br>Sender FI regarding<br>availability of funds<sup>135</sup>.|FedNow Service<br>sends message to<br>the Sender FI that<br>recipient has<br>received funds<br>from the<br>transaction.|<br>Sender FI does not receive a message to<br>confirm funds were received.|N/A|
|**Sender FI**|<br>**_Best practice:_**_Notify_<br>_end customer of_<br>_payment status after_<br>_receiving the final_<br>_confirmation of posting_<br>_(Participant payment_<br>_status, pacs.002) from_<br>_the FedNow Service._<sup>_136_</sup>|End customer<br>knows recipient<br>received funds.|End customer is not aware of the completed<br>transaction and funds availability.|N/A|

> 134 See Error and Warning Codes and Descriptions section of these Operating Procedures.

135 Can only happen if the Receiver FI has informed FedNow Service.

136 Can only happen if the Receiver FI has informed the FedNow Service.

<!-- page 84 -->

|**Who**<br>**_Process if Re_**<br>|**Required Steps**<br>**_(required unless_**<br>**_otherwise noted in_**<br>**_orange text)_**<br>**_ceiver FI Responds with_**<br>|**If No Exceptions**<br>**Occur**<br>**_Accept Without Pos_**<br>|**If Exceptions Occur**<br>**_ting (ACWP) to pacs.008_**<br><br>|**Action(s) to Correct Failure**<br>|
|---|---|---|---|---|
|**FedNow**<br>**Service**|Sends FedNow<br>payment status report<br>(pacs.002) with code<br>ACWP, within seconds,<br>as confirmation to<br>Sender and Receiver<br>FIs (acknowledgment to<br>the Sender FI and<br>advice to the Receiver<br>FI).|Sender FI and<br>Receiver FI<br>receive<br>confirmation that<br>the pacs.008<br>settled with a<br>status of ACWP.|1.<br>Sender or Receiver FI does not receive<br>FedNow payment status (pacs.002)<br>message.<br>Or<br>2.<br>The Receiver FI tries to send an additional<br>Participant payment status, pacs.002, with<br>code ACTC or ACWP after the transaction<br>is in a finalized status of ACWP. In this<br>case, the additional pacs.002 is dropped<br>with no additional response.|<br> <br>The Participant (either Sender or Receiver FI)<br>can inquire on the status but should wait a<br>minimum of 25 seconds from the payment<br>message creation date/time stamp.<br>1.<br>Sending a payment status request to the<br>FedNow Service (pacs.028) or searching in<br>the FedNow interface Adhoc Query Tool<br>a.<br>If message was received and processed<br>by the FedNow Service, a status is<br>provided.<br>b.<br>If no response from the FedNow Service,<br>check connection via Ping (admi.004)<br>message.<sup>137</sup><br>2.<br>If issuespersist,contact the Support Center.|
|**Receiver FI**|<br> <br>Investigate pacs.008<br>and provide a<br>Participant payment<br>status (pacs.002)<br>(ACCC, BLCK, RJCT,<br>PDNG) to the FedNow<br>Service by midnight<br>(ET) of the next<br>standard day (M-F,<br>except holidays).|<br>FedNow Service<br>receives<br>Participant<br>payment status<br>(pacs.002),<br>validates message<br>and provides to<br>Sender FI for a<br>status update.|FedNow Service does not receive Participant<br>payment status (pacs.002) so the Sender FI<br>and customer are not aware of transaction<br>status.<br>**-or-**<br>Participant payment status (pacs.002) fails<br>validation(s).|Sender FI should submit a payment status<br>request (pacs.028) to the Receiver FI if it has not<br>received the status before the initial deadline.|
|**Receiver FI**|**_Applicable if a_**<br>**_payment status_**<br>**_request (pacs.028) is_**<br>**_sent by the Sender FI_**<br>Must respond to a<br>payment status request<br>(pacs.028) sent by the<br>Sender FI regarding a<br>pacs.008 with a status<br>of ‘ACWP.’|<br>FedNow Service<br>sends receipt<br>acknowledgement<br>(admi.007) to the<br>sender of<br>pacs.028 and<br>passes the status<br>update through to<br>the Sender FI.<br>Receiver FI<br>provides latest<br>status.|Receiver FI does not respond to pacs.028 and<br>the Sender FI is not aware of the status of the<br>transaction.|Sender FI can submit another payment status<br>request (pacs.028) to the Receiver FI if it has not<br>received a response.|

137 See Participant Broadcast for additional details.

<!-- page 85 -->

|**Who**|**Required Steps**<br>**_(required unless_**<br>**_otherwise noted in_**<br>**_orange text)_**|**If No Exceptions**<br>**Occur**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Receiver FI**|After review is<br>complete, if the<br>Receiver FI accepts the<br>transaction, it sends<br>Participant payment<br>status (pacs.002) with<br>code ‘ACCC’ to<br>FedNow Service.|Receiver FI makes<br>funds available to<br>end customer and<br>process above for<br>“accepted”<br>(ACCC) is<br>followed.|Receiver FI chooses to block the funds and<br>sends Participant payment status (pacs.002)<br>with code ‘BLCK’ to FedNow Service.<br>-or-<br>Rejects transaction and sends Participant<br>payment status (pacs.002) with code ‘RJCT’ to<br>FedNow Service.<br>-or-<br>Receiver FI never finalizes the ACWP status of<br>a transaction.|•<br>If Receiver FI blocks or rejects the pacs.008,<br>it should include justification reason in the<br>Participant payment status (pacs.002)<br>message for Sender FI to review. FIs can<br>discuss as needed.<br>•<br>If Receiver FI rejects the pacs.008, it must<br>also return the funds. Funds should be<br>returned via a payment return (pacs.004)<br>message that includes reference to the<br>original pacs.008 message and justification.|

<!-- page 86 -->

# **15.2. Return Request (camt.056) and Payment Return (pacs.004)**

- **a. Overview b. Additional Details**

- **c. How to Process a Return Request d. How to Process a Payment Return**

a. Overview

The FedNow Service supports an exception handling process to return funds from a previously received payment.

A Customer Credit Transfer (pacs.008) can be returned either when a FedNow Participant decides to honor a return request (camt.056) message or when the FedNow Participant cannot apply the funds it received, for example, when rejecting a payment after initially responding with an accept without posting status. If needed, a return request (camt.056) should be sent within 60 calendar days<sup>138</sup> from when the pacs.008 settled. Once a payment return (pacs.004) is initiated, the message follows the same end-to-end processing across the FedNow Service as a pacs.008.

- A liquidity management transfer (pacs.009) can be returned if Participants determine it is necessary. When returning a settled LMT (pacs.009), a new LMT (pacs.009) is used.

Payment returns for funds initially sent via the FedNow Service should be returned via the FedNow Service to facilitate reconciliation processes. If the Participant decides to accept the return request, the return can either be for the full amount of the original payment received or a portion of it.

- b. Additional Details

#### **Eligible FedNow Service Participation Types**

To send a payment return, a Participant’s profile must be configured to include one of the following participation types:

- Credit Transfer Receive Only

- Credit Transfer Send and Receive

- If returning LMT – LMT Send and Receive

#### **Message Description Details**

The message descriptions below explain how payment return and return request messages work within the FedNow Service, including details on the functionality of message types related to the payment return process.

**Note:** Each of these messages is independent of one another. The Participant that sends the Return Request (camt.056) is responsible for appropriately referring to the original pacs.008 within the message.

|<br>**ISO 20022 Message**|**Message Descriptions**|
|---|---|
|**Return Request**(camt.056)|<br>Participants use a Return Request to ask another Participant to return a portion or full amount of a previously settled pacs.008 or<br>pacs.009 message.|

> 138 Camt.056 messages used to report fraud or an RFP warranty breach are not subject to the 60-day <u>guideline. See Consolidated Response Times appendix for additional details.</u>

© 2022-2026 Federal Reserve Banks. Page 86 |

<!-- page 87 -->

|**Return Request**|<br>The FedNow Service<sup>139</sup>or Participant uses a return request response to communicate:|
|---|---|
|<br>**Response**<br>(camt.029)|<br> <br> <br> <br>• Return request accepted (IPAY) and funds will be returned.<br>• Return request rejected (RJCR) and funds will_not_be returned.<br>• Return request pending investigation (PDCR) by the financial institution.<br>• Partially executedreturn request (PECR)where a portionof requestedfundswillbereturned.|
|<br>**Payment Return**<br>(pacs.004)|<br>A Participant uses a payment return message to return funds of a previously accepted pacs.008 to another Participant. Payment<br>Return can be used after accepting a Return Request or it can be initiated without first receiving a Return Request, such as when a<br>Participant cannot apply the funds it previously received (even if a return request was not received).|
|**Liquidity Management**|To return a previously received LMT, a new LMT (pacs.009) must be sent instead of Payment Return message (pacs.004). The|
|**Transfer **(pacs.009)|<br>Participant can reference the original pacs.009 in the End To End reference or in the remittance information.|

#### **Payment Return Value Limit Validation**

A Payment Return (pacs.004) is validated against the FedNow Service network limit. The Payment Return is not validated against the Participant’s value limit even if this is less than the network limit.

#### **Fraud Reporting with Return Request and Payment Return**

Return Request (camt.056) and Payment Return (pacs.004) messages also can be used to report fraud. If a Participant sends a pacs.008 or pacs.004 message and later identifies fraud, it can send a camt.056 and include reason code FRAD, which is considered a report of fraud. In the case of a Participant receiving a pacs.008 or pacs.004 message identified as fraud, a pacs.004 can be initiated with reason code FR01. These messages are processed as noted in Sections C and D below and fulfill the fraud reporting requirement for the FedNow Service.<sup>140</sup>

#### **Return Request with RFP Warranty Claim**

If a Reportable Transfer is sent in response to a Request for Payment (RFP) (pain.013), and the Return Request (camt.056) is being sent to initiate a claim of breach of RFP warranty, use the WNTB code to indicate breach of warranty. In addition to the WNTB code,<sup>141</sup> use the appropriate classifier codes in the “Additional Information” element to indicate the type of suspected fraud, type of scam used to enable the fraud and the suspicious actor.<sup>142</sup>

#### **Disclaiming Indemnity**

As described in Operating Circular 8, by sending a Return Request (camt.056) or other Message seeking to cancel or amend a payment order, the FedNow Participant may be liable under section 4A-211 of Article 4A unless the FedNow Participant disclaims its indemnity obligation in the Message. To disclaim an indemnity, Participants can include the new code "IC01" (Indemnity Code 01) in the Additional Information Field of the Return Request.

If the Return Request is also being used to report fraud, place the indemnity code after the fraud type code, scam type code and suspected party code (e.g., FC02SC04-C- **IC01** -optional free text); otherwise place the code at the beginning of the Additional Information field.<sup>143</sup>

> 139 A negative return request response is sent by the FedNow Service if the return request fails business validations.

140 See the Fraud Reporting section for additional details, including alternative options for reporting confirmed fraud.

141 See Request for Payment Warranties section for additional details.

- 142 See the Fraud Reporting section for additional details, including alternative options for reporting confirmed fraud.

- 143 See the Fraud Reporting section for additional details on the fraud classification codes.

<!-- page 88 -->

## c. How to Process a Return Request (camt.056)

This outlines the process for a Return Request (camt.056) and is followed by the return process in Section D below if the request was accepted.

Processing of Return Requests (camt.056) occurs in three sequential stages. Steps within each stage, expected outcomes and potential outcomes if exceptions or errors occur<sup>144</sup> are explained below. Return request is a nonvalue message, and Participant requirements are detailed in the nonvalue message section. Below is an example of a Participant that sent the pacs.008 and later requests to have the payment returned by sending a return request (camt.056).

_Not included in the message flow_ : The FedNow Service sends a receipt acknowledgement (admi.007) to the FedNow Sender to acknowledge processing of specific nonvalue messages (including camt.029 and camt.056). Additionally, the Receiver FI is required to send a receipt acknowledgement (admi.007) to the Sender FI acknowledging the receipt of the nonvalue message (including camt.029 and camt.056).<sup>145</sup>

#### **1. Validation Stage**

|**Who**<br>|**Required Steps**<br>|**If No Exceptions**|**If Exceptions Occur**<br>|**Action(s) to Correct Failure**<br>|
|---|---|---|---|---|
|**Sender FI**|Sends the Return<br>Request (camt.056) to<br>the FedNow Service,<br>including:<br>• Return request<br>Reason code.<br>• Message details for<br>the original<br>pacs.008 or pacs.009.|<br>FedNow Service<br>receives camt.056<br>from Sender FI.|FedNow Service does not receive camt.056<br>from Sender FI.|•<br>If the admi.007 is not received, the Sender<br>FI should resend the camt.056.<br>•<br>If multiple admi.007 are not received, Sender<br>FI should check its connection to the<br>FedNow Service with a ping (admi.004).|
|<br>**FedNow**<br>**Service**|Receives return request<br>(camt.056) message<br>from Sender FI and runs<br>through all applicable<br>validations listed below.<br>|Message passes all<br> <br>validations and is<br>sent to the Receiver<br>FI.<br>|Message fails validation. Depending on the<br> <br>reasons, the FedNow Service:<br>1. Rejects the message immediately and<br>sends a message reject (admi.002) with<br>the appropriate reason code to the<br>Sender FI.<br>2. Continues processing through validations<br>to collect any additional errors. The<br>FedNow Service sends a negative return<br>request response (camt.029) with all<sup>146</sup><br>applicable error reason codes.|The Participant should:<br>1.<br>Review the error code description.<sup>147</sup><br>2.<br>Correct the identified error(s) to ensure all<br>subsequent messages sent to FedNow Service<br>meet requirements.<br>3.<br>If needed, send a new message with a new<br>unique message ID.|
|**Validations fo**<br>|**r Return Request**||||

144 The list of exceptions is not exhaustive.

> 145 See the receipt acknowledgement (admi.007) section for additional details.

146 FedNow Service consolidates validation failures when possible.

147 See Error and Warning Codes and Descriptions section of these Operating Procedures.

<!-- page 89 -->

- Valid Message Signature • Authorized Sender

- • Valid Message Size • Confirm Unique Message ID • XML Syntax • FedNow Service ISO 20022 Schema Rules followed

|**2. Respon**|**se Stage**||||
|---|---|---|---|---|
|<br>**Who**|**Required Steps**|<br>**If No Exceptions**|**If Exceptions Occur **|**Action(s) to Correct Failure**|
|**Receiver FI**|<br>Receives Return<br>Request (camt.056)<br>message from FedNow<br>Service and begins to<br>validate the message|<br>Able to open and<br>read the camt.056<br>from the FedNow<br>Service.|Not able to validate message from FedNow<br>Service (unable to read, digital signature,<br>technical error, etc.).|1. Ensure the Participant’s internal FedNow<br>Service public keys list is up to date.<br>2. Respond with a message reject (admi.002)<br>indicating the received message was<br>rejected.<sup>148</sup><br>1. If issues persist, contact the Support Center.|
|**Receiver FI**|<br>Reviews message to<br>determine if it intends<br>to accept the message|<br>Sends FedNow<br>Service a Return<br>Request<br>Response<br>(camt.029) with<br>code**IPAY**<br>indicating it<br>intends to accept<br>the return<br>request.<br>**-or-**<br>Sends FedNow<br>Service a Return<br>Request<br>Response<br>(camt.029) with<br>code**PECR**<br>indicating it<br>intends to<br>partially accept<br>the return<br>request.|Intends to reject Return Request (camt.056)<br>and responds to the FedNow Service with<br>Return Request Response (camt.029) with<br>code**RJCR**to FedNow Service along with the<br>reason for rejection.<br>**-or-**<br>Return Request (camt.056) requires further<br>review and responds to the FedNow Service<br>with Return Request Response (camt.029)<br>with code**PDCR**to FedNow Service.|<br>N/A|
|**FedNow**<br>**Service**|<br>Validate Return<br>Request Response<br>(camt.029) from<br>Receiver FI and<br>passes through to<br>Sender FI.|<br>Sender FI is<br>informed of the<br>status of the<br>Return Request.|<br>Return Request Response (camt.029) fails<br>validations.<br>**-or-**<br>Sender FI does not receive the Return<br>Request Response (camt.029).|<br>If the Return Request Response (camt.029)<br>fails validations, the Receiver FI should:<br>1.<br>Review the error code description.<sup>149</sup><br>2.<br>Take necessary steps to correct the error<br>identified and ensure that all subsequent|

148 Receiver FI should also call the Support Center with notification that it rejected with an admi.002. Initially, the FedNow Service does not respond to or process admi.002 messages sent from Participants. The FedNow Service anticipates being able to process the admi.002 message at a later date. 149 See Error and Warning Codes and Descriptions section of these Operating Procedures.

<!-- page 90 -->

|messages sent to FedNow Service meet<br>requirements.|
|---|
|3.<br>Send a new message, as needed, with a new<br>unique message ID.<br>**-or-**|
|<br> <br>If the message receipt (admi.007) has been<br>received from the Receiver FI, the Sender FI<br>should wait for the receiving FedNow Participant<br>to respond with a camt.029 message indicating<br>their intention to either honor or reject the request<br>or communicate that a request is still pending. If<br>no response is received by midnight (ET) of the<br>next standard business day (M-F, except<br>holidays), then another return request (camt.056)<br>may be sent.|

#### **3. Payment Return Stage**

**_For the return request message flow, this stage is only applicable if the Receiver FI responded with IPAY or PECR._** If the Receiver FI intends to return the payment, they should initiate a payment return (pacs.004) message immediately. If the Receiver FI responded with reject (RJCR), then the Payment Return process has concluded at the Response Stage.

Funds initially sent via the FedNow Service should be returned via the FedNow Service to facilitate reconciliation processes.

## d. How to Process a Payment Return (pacs.004)

Processing of Payment Returns (pacs.004) occurs in four sequential stages. Initiating and subsequent message flow for a Payment Return (pacs.004) follows the same end-to-end processing across the FedNow Service as a pacs.008. See _How to Process a Customer Credit Transfer (pacs.008)_ for the steps, exceptions and Participant system actions that can resolve the issues described.

<!-- page 91 -->

# **15.3. Liquidity Management Transfer (Financial Institution Credit Transfer) (pacs.009)**

- **a. Overview b. Additional Details**

- **c. How to Process an LMT (pacs.009)**

- a. Overview

A Liquidity Management Transfer (LMT), also referred to as a Financial Institution Credit Transfer, is used to transfer funds between the Master Accounts or Correspondent account(s) of two FedNow Participants, or between a FedNow Participant’s Master Account and a joint account. Excess Balance Account (EBA) agents may also use LMTs to transfer funds between an EBA account and the EBA agent’s Master Account, in support of liquidity needs associated with FedNow Service payment activity.

- b. Additional Details

#### **Usage and Availability of LMT**

- LMTs (pacs.009) are limited to transfer liquidity between FIs in support of liquidity needs associated with instant payment activity. The FI that is receiving the LMT (pacs.009) is not required to respond to the transfer with an accept or reject. They receive a pacs.009 when the payment has been settled in their Master Account, if the pacs.009 passes all FedNow Service validations. The FedNow Service offers the option for FIs to participate in the FedNow Service for the sole purpose of supporting liquidity management transfers and funding or defunding Participants’ joint account.

#### **Joint Account Funding**

FIs who participate in a private-sector instant payment service backed by a joint account maintained by the Federal Reserve Banks may use the FedNow Service for sending and receiving LMTs to and from a Master Account or Correspondent account, and the joint account. The joint account agent needs to request the enablement of the liquidity management transfer feature of the FedNow Service to send, receive and settle LMT messages sent through the FedNow Service. FIs in the private-sector service need to enable the LMT Participation Type in their FedNow Service Participant Profile to receive or send and receive FedNow Service LMTs.

#### **Returning an LMT**

If a Participant needs to return a previously received pacs.009, the Participant must initiate a new pacs.009. This can be after receiving a return request (camt.056) or if the initial Receiver FI determines that the LMT must be returned. The Participant can reference the original pacs.009 in the End To End reference or in the remittance information.

#### **LMT Specific Risk Mitigant Controls**

Liquidity Management Transfer (LMT) Maximum Transaction Value Limit<sup>150</sup>

- pacs.009 messages that contain a dollar value that exceeds the limit are rejected by the FedNow Service.

- Participants can configure their maximum LMT limit to be less than the Network limit set by the FedNow Service.

150 See Network Limits for LMT Maximum Transaction Value Limit.

<!-- page 92 -->

## c. How to Process an LMT (pacs.009)

Processing of LMTs (pacs.009) occurs in three sequential stages. Steps within each stage are detailed below, along with a column with expected outcomes, potential outcomes if exceptions or errors occur,<sup>151</sup> and Participant system actions that can resolve the issues described.

**Note:** Unlike the process for Customer Credit Transfers, the FedNow Service does _not_ seek confirmation of Receiver FI’s intention to accept before settling an LMT. The FedNow Service delivers a pacs.009 to confirm processing and as an advice of credit to the Receiver FI.

#### **1. Validation Stage:**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Sender FI**|Sends the LMT<br>(pacs.009) to the<br>FedNow Service.<br>See system and<br>message preparation<br>guidelines in the value<br>messages section of<br>these Operating<br>Procedures.|FedNow Service<br>receives pacs.009<br>from the Sender<br>FI.|FedNow Service does not receive pacs.009<br>from the Sender FI.|<br> <br>The Sender FI should wait a minimum of 25<br>seconds from the payment message creation<br>date/time stamp to check message status by:<br>1.<br>Sending a payment status request to the<br>FedNow Service (pacs.028) or searching in<br>the FedNow interface Adhoc Query Tool<br>a.<br>If the message was received and<br>processed by the FedNow Service, a<br>status is provided.<br>b.<br>If the response message is not found,<br>the Participant can resend it with the<br>same message ID as the previously<br>sent message.<br>c.<br>If no response from the FedNow<br>Service, check connection via Ping<br>(admi.004) message.<sup>152</sup><br>2.<br>If issues persist, contact the Support<br>Center.|
|**FedNow**<br>**Service**|<br>Receives (pacs.009)<br>message from Sender<br>FI and runs through all<br>applicable validations<br>listed below.|Message passes<br>all validations and<br>is sent to the<br>Receiver FI.|Message fails a validation. Depending on the<br>reason, the FedNow Service:<br>1. Rejects the message immediately and<br>sends a Message reject (admi.002) with the<br>appropriate reason code to the Sender FI.<br>2. Continues processing through validations to<br>collect any additional errors. The FedNow<br>Service then sends a FedNow payment|<br>The Participant should:<br>1.<br>Review the error code description.<sup>154</sup><br>2.<br>Correct the identified error(s) to ensure<br>subsequent messages service meet<br>requirements.<br>3.<br>If needed, send a new message with a new<br>unique message ID.|

151 The list of exceptions is not exhaustive.

152 See the Participant broadcast section for additional details.

154 See the Error and Warning Codes and Descriptions section of these Operating Procedures.

<!-- page 93 -->

|**Who**|**Required Steps**<br>**If No Exceptions**|**If Exceptions Occur**<br>**Action(s) to Correct Failure**<br>status (pacs.002) with the consolidated<sup>153</sup><br>error reason codes.|
|---|---|---|
|**Validations**|**for LMT**||
|•Valid me<br>•Valid me<br>•XML syn<br>•Authoriz<br>•Confirm<br>•FedNow<br>•Sending<br>•Payment<br>•Message|ssage signature<br>ssage size<br>tax<br>ed sender<br>unique message ID<br>Service ISO 20022 schema rules followed<br>and Receiving FIs are Participants<br>timeout clock has not been exceeded<br>is not future dated|•Within the FedNow Service transaction limit for LMT or the Sender FI transaction<br>limit for LMT if configured for less than the FedNow Service limit<br>•Receiver FI is active and profile is set to Send and Receive or Receive Liquidity<br>Management Transfers<br>•Sender FI is active and profile is set to Send and Receive Liquidity Management<br>Transfers<br>•Sender and Receiver FIs have valid settlement relationships<br>•LMT is sent within the valid LMT window<br>•**_If enabled:_**_FI net send limit check_|

153 FedNow Service consolidates validation failures when possible.

<!-- page 94 -->

#### **2.** **<u>Settlement Stage</u>**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**FedNow**<br>**Service**|Confirms settlement<br>relationships, assigns a<br>settlement date and<br>settles transaction by<br>recording it.<br>**_Payment_**<br>**_Timeout Clock Stops_**|The transaction<br>settles with finality<br>when the FedNow<br>Service records<br>the debit and<br>credit to the<br>Sender FI and<br>Receiver FI<br>designated master<br>or joint accounts,<br>respectively.<sup>155</sup>|N/A|N/A|

#### **<u>3.</u> Notification Stage** **<u>(Post-Settlement)</u>**

|**Who**|**Required Steps**|**If No Exceptions**<br>**Occur**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**FedNow**<br>**Service**|<br>Sends FedNow<br>payment status<br>(pacs.002) with code<br>ACSC, within seconds,<br>as confirmation to<br>Sender FI and LMT<br>(pacs.009) to the<br>Receiver FI.|Sender FI and<br>Receiver FI<br>receive pacs.002<br>and pacs.009,<br>respectively, from<br>the FedNow<br>Service.|Sender or Receiver FI does not receive<br>FedNow payment status, pacs.002, or Liquidity<br>Management Transfer, pacs.009, messages<br>from the FedNow Service.|To inquire about the status of an LMT<br>(pacs.009), the Sender FI can send a payment<br>status request (pacs.028) but would receive a<br>response only after the payment timeout clock<br>has elapsed plus a few additional seconds to<br>allow for the message to complete processing.<br>The Receiver FI can use the Adhoc Query Tool<br>for details on the message, send a retrieval<br>request (admi.006) to receive a copy of the<br>pacs.009, or contact the Sender FI for additional<br>information.|

155 Timing of debits and/or credits in the Master Accounts may lag payment settlement.

<!-- page 95 -->

# **15.4.Request for Payment (RFP) (pain.013)**

- **a. Overview b. Zero-dollar RFP**

- **c. RFP and RFP Cancellation Request Usage**

- **d. RFP Processing Recommended Response Time Guidelines**

- **e. How to Process an RFP**

- **f. How to Process and RFP Cancellation Request**

## a. Overview

A Request for Payment (RFP) allows a Participant, on behalf of itself or its end customer, to request a payment from another Participant or their end customer. If accepted, the Participant must initiate a Customer Credit Transfer (pacs.008). All Participants enabled for Credit Transfers can send an RFP to a Receiver FI. The Receiver FI must have the appropriate FedNow Service participation type enabled to receive RFPs, i.e., Credit Transfer Send and Receive with Receive Request for Payment and have the ability to present the RFP to the end customer.

b. Zero-dollar RFP

The zero-dollar RFP market practice provides customers (e.g., billers) an opportunity to assess other customers' (e.g., individuals’) readiness to receive and act upon RFPs prior to sending them actual RFPs. While it is not required, the use of zero-dollar RFP messages prior to sending regular RFPs is recommended to improve the overall biller/customer experience with RFP onboarding. The zero-dollar RFP market practice is based on the existing RFP message flow and uses a subset of the RFP (pain.013) and RFP response (pain.014) messages.<sup>156</sup>

The processing of a zero-dollar RFP is similar to processing RFPs, with some simplified steps. A few of the differences are listed below. For full details on the processing of zero-dollar RFPs, see the Zero-dollar RFP Market Practice Guide.<sup>157</sup>

1. Admi.007 messages: admi.007 is not required from the Receiver FI, but the FedNow Service will still send the admi.007 upon receipt of pain.013 and pain.014.

2. Recommended response timelines: Zero-dollar RFP response should be sent instantly (whereas the response to regular RFPs may depend on the requested execution date, among other things).

3. Message codes: Only two response codes are used for zero-dollar RFP responses: Accepted (ACTC) and Rejected (RJCT). FIs should not use the codes: Received (RCVD) and Presented (PRES) for Zero-Dollar RFPs, since the RFP is not actually presented to the end user.

c. RFP and RFP Cancellation Request Usage

Below is a high-level description of RFP messages, potential use cases and message status codes.<sup>158</sup>

156 The FedNow Service applies the same validation for zero-dollar RFPs as for regular RFP messages. Absence or presence of elements that are required or not desired,

respectively, from a zero-dollar RFP market practice or regular RFP message, does not cause the FedNow Service to reject the message.

157 The FedNow Service zero-dollar RFP market practice guide available on the MyStandards web portal.

158 See the FedNow Service ISO 20022 Implementation Guide for additional details.

<!-- page 96 -->

|<br>**Message**|**RFP Message Description**|**Potential Usage**<sup>**159**</sup>|
|---|---|---|
|Request for payment<br>(RFP) (pain.013)|<br>Sender FI requests funds.|A Sender FI can initiate an RFP on behalf of itself or its end customer, which can be:<br>•<br>Individuals<br>•<br>Businesses<br>•<br>Government agencies<br>RFPs can request an immediate payment or payment in the future for services that<br>include:<br>•<br>Payment or repayment of a debt between two individuals<br>•<br>Bill pay<br>•<br>Tax or fee collection.|
|<br>RFP response (pain.014)|Receiver FI informs Sender FI about an RFP<br>message’s processing status.|RFP response options:<br>•<br>Received (RCVD): Confirms RFP was received by the Receiver FI.<br>•<br>Presented (PRES): RFP was presented to the end customer for response.<br>•<br>Accepted (ACTC): Forthcoming payment via pacs.008.<br>•<br>Rejected (RJCT): Account ineligible, an issue with the RFP or end customer<br>rejected/will not pay, etc.|

##### Below is a high-level description of RFP Cancellation Request messages, potential use cases and status codes.<sup>160</sup>

|<br>**Message**|**RFP Cancellation Message Description**|<br>**Potential Usage**<sup>**161**</sup>|
|---|---|---|
|<br> <br>RFP cancellation request<br>(camt.055)|Sender FI asks to cancel a previously sent<br>RFP (pain.013).|An RFP cannot be changed. Instead, Sender FI must cancel the initial RFP and<br>submit a new RFP to address:<br>•<br>Duplicate RFP.<br>•<br>Error in initial RFP.<br>•<br>RFP is no longer applicable.<br>•<br>RFP waspaid via another channel, etc.|
|RFP cancellation request<br>response<sup>162</sup>(camt.029)|Receiver FI informs Sender FI about the<br>processing status of a previous RFP<br>cancellation request (camt.055).|RFP cancellation request response options:<br>•<br>Cancelled (CNCL): RFP was cancelled by Receiver FI.<br>•<br>Rejection of cancellation (RJCR): Either the RFP will be sent by the Receiver<br>FI, or the RFP was previously rejected.<br>•<br>Pending investigation (PDCR): Additional messages to follow.|

159 Not all inclusive.

160 See the FedNow Service ISO 20022 Implementation Guide for additional details.

161 Not all inclusive.

162 Participant can inquire about the status using an information request (camt.026). See the Information Request section for additional details.

<!-- page 97 -->

## d. RFP Processing Recommended Response Time Guidelines

|<br>**Key Term**<sup>163</sup>|**Description**|
|---|---|
|Expiry date|<br> <br>Indicates the date – or date and time (ET) – by which the end customer or Receiver FI should accept or reject the RFP. An expiry<br>date without a time has a default value of midnight ET on the specified date. This action is based on calendar date, not cycle day.<br>For example, an RFP with a requested expiry date of Friday, Oct. 15, the Receiver FI should allow the end customer to act upon the<br>RFP until 23:59:59 ET on Friday, Oct. 15. Note this date/time may be later than or equal to the requested execution date to<br>accommodate latepayments,for example.|
|Requested execution<br>date|<br>Indicates the date – or date and time (ET) – by which the end customer or Receiver FI should initiate the Customer Credit Transfer<br>(pacs.008), assuming the RFP was accepted. This action is based on calendar date, not cycle day. This is similar to the due date.|

The Consolidated Response Times appendix in these Operating Procedures provides guidelines for Participants to respond to RFP and RFP cancellation request messages. These guidelines are a strong recommendation for Participants responding to the indicated message. Response times may differ if the Participant receiving the message is signed off from the service or unable to respond due to maintenance or other conditions.

- e. How to Process an RFP

Requests for payment and requests for payment response requirements are detailed in the nonvalue message section of these Operating Procedures.

_Not included in the message flow below_ : The FedNow Service sends a receipt acknowledgement (admi.007) to the FedNow Sender to acknowledge successful processing of specific nonvalue messages, including pain.013 and pain.014. Additionally, the Receiving FI is required to send a receipt acknowledgement (admi.007) to the FedNow Sender acknowledging the receipt of the nonvalue messages, including pain.013 and pain.014.<sup>164</sup>

163 See the FedNow Service ISO 20022 Implementation Guide for additional details. 164 See the receipt acknowledgement (admi.007) section for additional details.

<!-- page 98 -->

#### **1.** **<u>Sending and Validation Stage</u>**

|**Who**|**Required Steps**|
|---|---|
|**Sender FI**|<br>Sends the RFP (pain.013) to the FedNow Service.|
|**FedNow**<br>**Service**|<br>1.<br>Receives RFP (pain.013) from the Sender FI and runs through all applicable validations listed below.<br>2.<br>If the message passes all validations, the pain.013 is sent to the Receiver FI.<br>3.<br>If the message fails validation, depending on the reason, the FedNow Service:<br>`o`<br>Rejects the message immediately and sends a Message Reject (admi.002) with the appropriate reason code to the Sender FI.<br>`o`<br>Continues processing through additional validations to collect any additional errors and send a negative RFP Response (pain.014)<br>with the consolidated<sup>165 </sup>appropriate error reason codes.<sup>166</sup>|

##### **Validations for RFP** **<mark>(p</mark> ain.013** **<mark>)</mark>**

- Valid message signature

- • Valid message size • XML syntax

- Authorized sender

- • Confirm unique message ID • FedNow Service ISO 20022 schema rules followed • Receiver FI is enabled to receive RFP

#### **2. Response Stage**

- **Who Required Steps Receiver FI** 1. Receives the RFP (pain.013). 2. Validates the message content based on the Receiver FI’s criteria. The Receiver FI can reject the message for technical or business reasons (e.g., wrong account or invalid account number).

- 3. Notifies the end customer of the RFP (pain.013) as soon as possible following the response time guidelines: • Respond to the Sender FI with an RFP response (pain.014) indicating the RFP (pain.013) has been received (RCVD). **And (as separate message) / or**

- • Respond to the Sender FI with an RFP response (pain.014), including its Presented (PRES) status to indicate the end customer has viewed the RFP.

- **Receiver FI** 1. The end customer informs the Receiver FI that it accepts the RFP. **_accepts the_** 2. The Receiver FI sends a pain.014 with the ACTC code to the FedNow Service. **_RFP_** 3. The pain.014 must pass all validations before the FedNow Service forwards it to the Sender FI. 4. The Receiver FI prepares and sends the Customer Credit Transfer (pacs.008) to the Sender FI by midnight ET of the requested execution date in the original RFP.

- _<u>This completes the RFP transaction. No further action is necessary on the pain.013 or pain.014 messages.</u>_

- **Receiver FI** 1. The end customer informs the Receiver FI that it rejects the RFP. **_rejects the_** 2. The Receiver FI sends a pain.014 with the RJCT code and reason code(s) to the FedNow Service. **_RFP_** 3. The pain.014 must pass all validations before the FedNow Service forwards it to the Sender FI.

   - _This completes the RFP transaction. Any additional discussion between the Sender and Receiver FI should occur offline._

165 The FedNow Service consolidates validation failures when possible. 166 See the Error and Warning Codes and Descriptions section for additional details.

<!-- page 99 -->

## f. How to Process an RFP Cancellation Request

Requirements for RFP cancellation requests and RFP cancellation request response are detailed in the nonvalue message section.

_Not included in the message flow below_ : The FedNow Service sends a receipt acknowledgement (admi.007) to the Sender FI to acknowledge successful processing of specific nonvalue messages, including camt.055 and camt.029. Additionally, the Receiver FI is required to send a receipt acknowledgement (admi.007) to the FedNow Sender acknowledging the receipt of the nonvalue message, including camt.055 and camt.029.<sup>167</sup>

#### **1.** **<u>Sending and Validation Stage</u>**

|**Who**|**Required Steps**|
|---|---|
|**Sender FI**|<br>1.<br>The Sender FI or its end customer wants to cancel the RFP it initiated. Before sending a cancellation the Sender FI should confirm:<br>•<br>The initial RFP (pain.013) has not been rejected by the Receiver FI or its end customer (status may be Received (RCVD) or<br>Presented (PRES)).<br>•<br>A pacs.008 was not received in relation to the RFP.<br>•<br>The expiry date has not elapsed or been exceeded<br>2.<br>After above are confirmed, Sender FI sends an RFP cancellation request (camt.055) to the FedNow Service.|
|**FedNow**<br>**Service**|<br> <br>1.<br>Receives an RFP cancellation request (camt.055) from the Sender FI and runs through all applicable validations listed below.<br>2.<br>If the message passes all validations, the FedNow Service sends the camt.055 to the Receiver FI.<br>3.<br>If the message fails validation, the FedNow Service:<br>•<br>Rejects the message immediately and sends a message reject (admi.002) with the appropriate reason code(s) to the Sender FI.<br>•<br>Continues processing through additional validations to collect any additional errors and send a negative RFP Cancellation Request<br>Response (camt.029) with the consolidated<sup>168 </sup>appropriate error reason code(s).<sup>169</sup>|

##### **Validations for RFP Cancellation Re** **<mark>q</mark> uest** **<mark>(</mark> camt.055** **<mark>)</mark>**

|•<br>Valid message signature<br>•<br>Valid message size|•<br>Authorized sender<br>•<br>Confirm unique message ID|
|---|---|
|<br>•<br>XML syntax|<br>•<br>FedNow Service ISO 20022 schema rules followed|

- 167 See the receipt acknowledgement (admi.007) section for additional details.

- 168 The FedNow Service consolidates validation failures when possible. 169 See the Error and Warning Codes and Descriptions section for details on error codes.

<!-- page 100 -->

#### **2. Response** **<u>Stage</u>**

|**Who**|**Required Steps**|
|---|---|
|**Receiver FI**|1.<br>Receives the RFP cancellation request (camt.055) and verifies the below:<br>•<br>The initial RFP (pain.013) has not been rejected (status may be Received (RCVD) or Presented (PRES)).<br>•<br>A pacs.008 has not been sent in relation to the RFP.<br>2.<br>It is recommended that the Receiver FI sends an RFP cancellation request response (camt.029) of pending (PDCR) if an immediate accept<br>(CNCL) or reject (RJCR) is not possible.|
|**Receiver FI**<br>**_honors the_**<br>**_cancellation_**<br>**_request_**|The Receiver FI should:<br>1.<br>Cancel the original RFP (pain.013) it received.<br>2.<br>Send an RFP cancellation request response (camt.029) with a cancelled (CNCL) response code to the FedNow Service.<br>3.<br>If the message passes all validations, the FedNow Service forwards the camt.029 to the Sender FI.|
|**Sender FI**|1.<br>The Sender FI receives the RFP cancellation request response (camt.029) message with the RFP cancellation request response code CNCL<br>indicating the request was cancelled.<br>2.<br>The Sender FI should notify its end customer of the request status.<br>_No further action is needed._|
|**Receiver FI**<br>**_does not_**<br>**_honor the_**<br>**_cancellation_**<br>**_request_**|1.<br>The Receiver FI sends an RFP cancellation request response (camt.029) with a rejection (RJCR) response code to the FedNow Service<br>indicating the initial RFP cancellation request is rejected.<br>2.<br>If the message passes all validations, the FedNow Service forwards the camt.029 message to the Sender FI.|
|**Sender FI**|<br>1.<br>The Sender FI receives the RFP cancellation request response (camt.029) with the RFP cancellation request response code RJCR indicating<br>the request was rejected.<br>2.<br>The Sender FI should notify its end customer of the request status.<br>_Any additional discussion between the Sender and Receiver FI should occur offline. If the payment was sent, the Sender FI may use the payment_<br>_return (pacs.004) process to return the Customer Credit Transfer (pacs.008)._|

<!-- page 101 -->

# **15.5. Information Request (camt.026)**

- **a. Overview**

- **b. Additional Details**

- **c. Information Request Processing Recommended Response Time Guidelines d. How to Process an Information Request (camt.026)**

## a. Overview

An information request is used by a Sender FI, Receiver FI or on behalf of their end customer to communicate with another Participant for more information on a customer credit transfer (pacs.008), payment return (pacs.004) or an RFP (pain.013).

## b. Additional Details

#### **Information Request Overview and Usage**

Below is a high-level description of information request messages, potential use cases and message status codes.<sup>170</sup> Subsequent sections provide the more detailed message flow.

|<br>**ISO 20022 Message **|**Message Descriptions**<br>|<br>**Potential Usage**<sup>**171**</sup>|
|---|---|---|
|Information<br>Request (camt.026)|Receiver FI asks the Sender FI to provide further information<br>on a previously sent Customer Credit Transfer (pacs.008),<br>payment return (pacs.004) or RFP instruction (pain.013).|<br>For a pacs.008 or pacs.004, the Receiver FI or end customer:<br>• Responds with Accept Without Posting (ACWP) and needs more<br>information for further investigation due to legal or compliance<br>reasons.<br>• Responds with accept (ACTC) but requires more information about the<br>payment source or amount.<br>For the RFP (pain.013), the Receiver FI or end customer:<br>•<br>Finds the payment request contains missing or incorrect information.<br>•<br>Requires further information on the payment amount or payment<br>request expiry date.<br>•<br>Requests an extension of the expiration date.|
|Information<br>Request Response<br>(camt.029)|Sender FI informs the Receiver FI about the processing<br>status of a previously received information request<br>(camt.026) message.|Information request response options:<br>•<br>Pending (PDNG): Information request is being reviewed.<br>•<br>Payment instruction is duplicate (IDUP).<br>•<br>Additional information will be sent (INFO) in an additional payment<br>information message (camt.028)<br>•<br>Payment initiated (IPAY)|

170 See FedNow Service ISO 20022 Implementation Guide for additional details.

171 Not all inclusive.

<!-- page 102 -->

• No further information available (NINF)

Additional Payment Sender FI provides additional information to the Receiver FI. Used to provide additional information to the Receiver FI before or at the Information same time as an information request response message (camt.029). (camt.028)

## c. Information Request Processing Recommended Response Time Guidelines

The Consolidated Response Times appendix in these Operating Procedures outlines response guidelines for information request process messages. These guidelines are a strong recommendation for Participants responding to the indicated message. Participants should consider that the response time may differ if the Participant receiving the message is signed off from the service or not able to respond due to maintenance or other conditions.

## d. How to Process an Information Request (camt.026)

Requirements for information request, information request response and additional payment information are detailed in the nonvalue message section.

_Not included in the message flow below_ : The FedNow Service sends a receipt acknowledgement (admi.007) to the Sender FI to acknowledge successful processing of specific nonvalue messages, including camt.026, camt.029 and camt.028. Additionally, the Receiver FI is required to send a receipt acknowledgement (admi.007) to the FedNow Sender acknowledging the receipt of nonvalue messages, including camt.026, camt.029 and camt.028.<sup>172</sup>

#### **1. Sending and Validation Stage**

|**Who**|**Required Steps**|
|---|---|
|**Receiver FI**|Sends an information request (camt.026) to the Sender FI to obtain more information about pacs.008, pacs.004 or pain.013 messages.|
|**FedNow**<br>**Service**|<br>1.<br>Receives information request (camt.026) from the Receiver FI and runs through all applicable validations listed below.<br>2.<br>If the message passes all validations, sends the camt.026 to the Sender FI.<br>3.<br>If the message fails validation, the FedNow Service rejects the message immediately and sends a message reject (admi.002) with the<br>appropriate reason code to the Sender FI.|

|**Va**<br>•|**lidations for Information Request Messages**<br>Valid message signature|•<br>Authorized sender|
|---|---|---|
|•|Valid message size|•<br>Confirm unique message ID|
|•|XML syntax|•<br>FedNow Service ISO 20022 schema rules followed|

#### **2. Response Stage**

172 See the receipt acknowledgement (admi.007) section for additional details.

<!-- page 103 -->

|**Who**|**Required Steps**|
|---|---|
|**Sender FI**|1.<br>Receives the information request (camt.026) from the Receiver FI.<br>2.<br>Notifies the end customer of the information request (camt.026).<br>3.<br>Responds to the Receiver FI with an information request response (camt.029) message with information request response codes.<br>4.<br>If the Sender FI responds with INFO, the information request response (camt.029) should be followed by an additional payment information<br>(camt.028) message with the details.<br>Note: If the Sender FI is unable to retrieve or find the message specified in the camt.026 using the message ID, the Sender FI should respond<br>with another camt.026 to explain that the message ID was not found and include the case identification of the original camt.026.|
|**FedNow**<br>**Service**|1.<br>Receives the information request response (camt.029) from the Sender FI and runs through all applicable validations (see above).<br>2.<br>If the message passes all validations, the camt.029 is sent to the Receiver FI.<br>3.<br>If the message fails validation, the FedNow Service rejects the message immediately and sends a message reject (admi.002) with the<br>appropriate reason code to the Sender FI.|
|**Receiver FI**|1.<br>The Receiver FI and end customer determine action based on information received from the Sender FI.<br>2.<br>A Receiver FI can reach out to the Sender FI offline for more information.|

# **15.6. Account Credit/Debit Notification (camt.054)**

- **a. Overview**

- **b. How to Process an Account Credit/Debit Notifications (camt.054)**

- a. Overview

Correspondents with a Participant Profile can opt in to receive account debit/credit notifications.<sup>173</sup> The FedNow Service uses an account credit/debit notification (camt.054) message to provide these Correspondents with real-time notice of a value payment (pacs.008, pacs.009, pacs.004) that was processed and settled by the FedNow Service. If the Correspondent enables the account credit/debit notification option, the Correspondent may permit up to two Connection Parties per Participant Profile to receive the credit/debit notifications.

The credit/debit notification (camt.054) shows settlement of funds. Transactions that are rejected and not settled do not generate a credit/debit notification (camt.054), nor will the transaction be included in Correspondent activity details/totals reports, as it has not been settled in the Master Account.

## b. How to Process an Account Credit/Debit Notifications (camt.054)

The table below depicts the message flow of an account debit/credit notification via a one-way message from the FedNow Service directly to a Correspondent, as well as ways the Participant’s system can resolve issues.

|**Who**<br>**Correspondent**|**Required Steps**<br>Within the FedNow Service profile, enable<br>credit/debit notifications (camt.054) to support<br>reconciliation of respondents’ activity.|**If No Exceptions**<br>Correspondent receives<br>notifications for each<br>credit or debit transaction<br>settled acrosstheFedNow|<br>**If Exceptions**<br>**Occur**<br>No<br>notifications<br>are received.|**Action(s) to Correct Failure**<br>Confirm the credit/debit notifications<br>(camt.054) service is enabled for the<br>desired respondent RTN via the|
|---|---|---|---|---|

173 Also referred to as correspondent notifications.

<!-- page 104 -->

|||Service for activity on its<br>respondents’ RTNs.||<br>correspondent’s Participant Profile settings<br>and permissions.|
|---|---|---|---|---|
|**Respondent**|Sends or receives a value message via the FedNow<br>Service.|The FedNow Service<br>processes and completes<br>settlement of the<br>transaction.|N/A|N/A|
|**FedNow**<br>**Service**|Settles the transaction and notifies both the Sender<br>and Receiver FIs of the transaction settlement.|<br>The respondent receives<br>the payment status<br>notification (FedNow<br>payment status, pacs.002,<br>or Liquidity Management<br>Transfer, pacs.009).|N/A|N/A|
||<br>Sends the Correspondent an account debit credit<br>notification (camt.054 with identification ADCN) to<br>confirm funds settlement, does not indicate ACSC or<br>ACWP status.|Correspondent receives<br>the camt.054.|Correspondent<br>does not<br>receive the<br>notification.|Confirm the credit/debit notifications<br>(camt.054) service is enabled for the<br>respondent/Correspondent settlement<br>relationship via their FedNow Service<br>Participant Profile settings and<br>permissions.|

<!-- page 105 -->

# **16. Reports and Reconciliation**

## a. System Preparation for Sending Report Requests

The FedNow Service provides reports about RTN activity, including value and nonvalue messages. Reports can be retrieved via ISO 20022 messaging or the FedNow interface.

All ISO 20022 messages, including reporting messages, are subject to FedNow Service ISO rules and guidelines, security procedures and processing standards. System preparation applies to all Participants intending to send or receive FedNow Service reporting messages and therefore, must be implemented before sending or receiving messages. This includes following the requirements for all ISO 20022 messages<sup>174</sup> and additional reporting message requirements:

- Include the appropriate report identification code to ensure the FedNow Service responds with the appropriate report.

|**Code**|**Participant Report Name**|**Code**|**Correspondent Report Name**|
|---|---|---|---|
|**ABAR**<br>**AATR**<br>**AADR**<br>**IATR**|•<br>Account balance report<br>•<br>Account activity totals report<br>•<br>Account activity details report<br>•<br>Intraday activity totals report|**CATR**<br>**CADR**<br>**CITR**|<br> <br>•<br>Correspondent activity totals report<br>•<br>Correspondent activity details report<br>•<br>Correspondent intraday totals report|

- Identify single or multiple RTNs for the requested report.

- For an account balance report, identify the type of account, such as master (M) or single routing number (S).

- Identify who is requesting the report:

   - Account owner.

   - Service Provider on behalf of a Participant.

   - Correspondent on behalf of itself.

   - Correspondent on behalf of a respondent.

- Identify FedNow Service cycle day or range of dates for the activity totals/activity details report.

174 See the FedNow ISO 20022 Messages section for details on requirements.

<!-- page 106 -->

# **16.1.FedNow Service and Accounting Reports**

- **a. Overview b. Additional Details**

- **c. List of Available Reports (FedNow Service and Accounting) d. How to Initiate a FedNow Service Report Request (camt.060)**

## a. Overview

The FedNow Service provides reports so Participants can reconcile their FedNow Service activities. Participants must monitor their balances to ensure appropriate funding. Correspondents also can receive reports on their respondents’ activities.

All reports can be requested via camt.060 messages, and reports are provided via camt.052 messages. Reports with the same information contained in the camt.052 message can be accessed via the FedNow interface. Four report categories support reconciliation of FedNow Service activity: FedNow Service reports, Correspondent reports, Adhoc Query Tool, and Accounting reports (which include FedNow account activity). Report access limitations via ISO messaging and the FedNow interface are based on Connection Party permissions.

- b. Additional Details

#### **Seven-day Accounting and Reconciliation**

- The FedNow Service operates on a seven-day accounting model, including weekends and holidays. Individual FIs are not required to adopt this model _._ Reports provided by the FedNow Service and accounting aid in account reconciliation.

#### **Receiving FedNow Service Reports at EOD or On Demand**

Participants may choose to receive account activity totals (AATR), account activity details (AADR), Correspondent activity totals (CATR) and/or Correspondent activity details (CADR) reports automatically at the end of the day via the FedNow interface setting. Account balance (ABAR), intraday activity totals (IATR) and Correspondent activity totals (CITR) reports can be requested intraday using ISO 20022 messaging (camt.060). Reports can be downloaded via the FedNow interface.<sup>175</sup> Account balance can also be retrieved via API request.<sup>176</sup>

Only Participants that have both the setting enabled and an active profile will receive EOD reports automatically. If the setting is enabled to receive EOD reports, or if a Participant requests an intraday report and the Participant has had no activity on the FedNow Service for a given cycle day, a report is generated with zeroes in all fields.

#### **Access to FedNow Service Reports**<sup>**177**</sup>

Access to Account Balance Report (Camt.052 (ABAR) or API) is available for master/primary account or subaccount. All other FedNow Service Reports are available to all account types.

Participants may view their own account activity and that of RTNs associated with their accounts. To receive a report, the Participant must have Connection Party permissions related to request origination and/or EOD report receiving enabled.

- 175 See FedNow interface How-To Guide for additional details.

> 176 See the FedNow Service Technical Specifications, including the REST API Technical Documentation, available on the FedNow DevRel resource.

177 Reference the Participant Profile section for additional details.

<!-- page 107 -->

A FedNow Participant Profile with multiple Connection Parties (owned by different Service Providers) may choose to allow multiple Service Providers report access. The reports include all activity for the Participant Profile (RTN), not specific to the activity through one Connection Party as reports are filtered at the Participant level and not by Connection Party.

A Connection Party mapped to multiple Participant Profiles can obtain activity reports for all Participant Profiles that have enabled the permission for the Connection Party.

When requesting a report via ISO message for an RTN without permissions enabled, the request is rejected. If requesting for multiple RTNs and some have permissions enabled, the reports are provided for the permissioned RTNs only.

Correspondents with a FedNow Participant Profile may receive account balance reports (camt.052) on demand and can automatically receive end-of-day Correspondent activity totals and activity detail reports, if enabled. Correspondents may choose to establish a settlement-only Participant Profile for the sole purpose of accessing these reports. Correspondents also may enable real-time credit/debit notifications (camt.054) for near-real-time reconciliation. Correspondents that do not have a Participant Profile or are not connected to the FedNow Service only receive reports related to FedNow Service activity for their respondent(s)’ activity via Accounting Reports.

#### **Account Activity Details Report Delivery and Correspondent Activity Details Report Delivery via ISO Messaging**

The Account Activity Details Report (AADR) and Correspondent Activity Details Report (CADR) include transaction level information per RTN. The specifications for these reports call for pagination. Pagination for the details report follows the statements below:

- The Transactions Summary component is included on the first page.

- Each page of the AADR and CADR is provided as one Account Report (camt.052) and includes a page number, with a maximum of 15,000 messages.

   - The number of messages per camt.052 message (per page) is subject to change over time.

- The end of the report is indicated using the Last Page Indicator element.

- AADRs and CADRs that exceed one page of message details are only available in ISO message via MQ; they cannot be downloaded via the FedNow interface.

   - This is subject to change over time.

Example: If an AADR or CADR contains 35,000 messages, the Account Report comprises three camt.052 messages, including the Transaction Summary in the first message (page) and the Last Page Indicator in the third message (page).

#### **Obtaining Historical FedNow Service Reports**

Historical FedNow Service reports can be obtained via the account activity report request (camt.060 with code AATR, AADR, CATR, CADR) for the previous 90 cycle days.

The Adhoc Query Tool in the FedNow interface provides some details for historical messages for the current and previous seven cycle days.

If an AATR or AADR report request includes multiple dates or RTNs, the FedNow Service provides individual reports by RTN for each cycle day.

Guidelines for requesting historical account activity totals or detail reports for a specific date or range of dates:

##### **<mark>Reporting Request</mark>**

**<u><mark>Result</mark></u>**

<!-- page 108 -->

1. Requests a report for a cycle day(s) when the Participant Profile was active Separate report is sent for each cycle day. (including suspended and pending deactivation) and had FedNow Service <u>activity.</u>

2. Requests a report for a cycle day(s) when the Participant Profile was active Separate report for each cycle day reflects zeroes in all fields. (including suspended and pending deactivation) but did not have FedNow <u>Service activity.</u>

3. Requests a report for a cycle day(s) when the Participant Profile was inactive The Participant receives a message reject (admi.002) with an error code. <u><mark>(including pending activation and deactivated).</mark></u>

4. Requests a report for cycle days that include dates when the Participant A report is sent for each cycle day the Participant was active (including Profile was active (including suspended and pending deactivation) and other suspended and pending deactivation) during the requested timeframe. dates when it was inactive (including pending activation and deactivated).

#### **Accounting Reports**

Appropriately credentialed Participants may access information about their FedNow Service activity via Accounting Reports offered through Account Management Information (AMI) with proper credentialing. For further information, see the Account Management Guide on FRBservices.org.

#### **FedNow Service Reporting During Cycle Day Rollover**

Participants or their Service Providers may request account balances and FedNow Service intraday activity totals at any time. When the cycle day rolls to a new cycle day at approximately 7:01 p.m. ET, a provisional balance for the account balance report may be provided until accounting has completed its end-of-day cycle process. On non-standard business days, such as weekends and holidays, the provisional balance remains until the next standard business day.

The FedNow Services adheres to daylight saving time, impacting the timing of cycle day rollover and related EOD reporting activities, when applicable. The time stamps used in the various messages originated by the FedNow Service always contain the offset from UTC, making easier for Participants to properly identify the time stamp.

#### **Real-Time Notifications**

Immediate reconcilement functions are supported by real-time advices, acknowledgments and notifications of credit/debit activity using the below. When Participants receive these, they must validate that the message ID is unique.<sup>178</sup>

   - For pacs.008 and pacs.004 messages – advice of credit and acknowledgments (FedNow payment status, pacs.002).

   - For liquidity management transfer – acknowledgment (FedNow payment status, pacs.002) and liquidity management transfer (pacs.009).

   - For Correspondents - Credit/debit notifications (camt.054) show respondent settlement activity<sup>179</sup> for all value messages.

- 178 See Duplicate Messages in FedNow ISO 20022 ISO Messages section for additional details. 179 See Account Credit Debit Notification section for additional details.

<!-- page 109 -->

## c. List of Available Reports (FedNow Service and Accounting)

|<br>**Report Name**<br>**FedNow Service Repo**|<br>**Default FedNow Profile**<br>**Setting**<br>**rts**<br>Available via Accoun|<br>**Reporting**<br>**Availability**<br>t Report Request (c|<br>**Report Details**<br>amt.060) or the FedNow interface|
|---|---|---|---|
|Account Balance<br>Report ((camt.052) or<br>API)<br>Report code: ABAR|N/A|<br>Intraday by<br>request<br>Download PDF<br>via the FedNow<br>interface|<br>Data for each RTN is provided in real time at a summary level, including account<br>balance and related information for the Master Account RTN and subaccount(s).<br>This report includes balance information for:<br>• FedNow Service<br>• Fedwire Funds Service<br>• Fedwire Securities Service<br>• National Settlement Services<br>• Prefunded ACH<br>• All other activity settling in the account<br>Account balance reports are not available to Service Providers or subaccount holders<br>unless the accounting form is completed to grant affiliate access to the Master Account.|
|Account activity totals<br>report (camt.052)<br>Report code: AATR|Enabled for automatic<br>end-of-day distribution<br>by default; can be<br>disabled by Participants<br>and/or Service<br>Providers.|Generated after<br>cycle day<br>rollover and<br>typically<br>distributed by<br>7:30 p.m. ET<br>(unless the cycle<br>date is<br>extended)<br>Download XML,<br>CSV or PDF via<br>the FedNow<br>interface|Data is at a summary level per RTN.<br>Account activity totals reports include both value messages and nonvalue messages.<br>Account activity totals report data elements:<br>• Total debit amount accepted<br>• Total number of debit transactions accepted<br>• Total number of value messages rejected<br>• Total credit amount accepted<br>• Total number of credit transactions accepted<br>• Total number of rejected value messages sent<br>• Total number of nonvalue messages received<br>• Total number of nonvalue messages sent<br>|
|Intraday account<br>activity totals report<br>(camt.052)<br>Report code: IATR|N/A|Intraday by<br>request<br>Download XML,<br>CSV or PDF via<br>the FedNow<br>interface|Value messages include:<br>•<br>Customer credit transfers (pacs.008 and payment returns (pacs.004)<br>•<br>LMTs (pacs.009)<br>Nonvalue messages include:<br>•<br>Return request (camt.056) and return request response (camt.029)<br>•<br>RFP (pain.013) and RFP response (pain.014)<br>•<br>RFP cancellation request (camt.055) and RFP cancellation request response<br>(camt.029)<br>•<br>Information request (camt.026) and information request response (camt.029)<br>•<br>Additional payment information (camt.028)|

<!-- page 110 -->

|Account activity<br>details report<br>(camt.052)<br>Report code: AADR|Disabled for automatic<br>end-of-day distribution<br>by default; can be<br>enabled by Participants<br>and/or Service<br>Providers.|Generated after<br>cycle day<br>rollover and<br>typically<br>distributed by<br>9:00 p.m. ET<br>(unless the cycle<br>date is<br>extended)<br>Download XML<br>via the FedNow<br>interface<sup>180</sup>|Data is at the transaction level per RTN. Includes successfully processed and rejected<br>messages within the cycle day.<br>Includes both value messages and nonvalue messages**.**Value messages and nonvalue<br>messages are the same as in the account activity totals report:<br>• Message identification<br>• Message type<br>• Creation date/time<br>• Business processing date/time<br>• Acceptance date/time<br>• Instructing agent<br>• Instructed agent<br>• Amount<br>• Message status<br>• Additional information<sup>181</sup>|
|---|---|---|---|
|Correspondent<br>account activity totals<br>report (camt.052)<br>Report code: CATR|<br>Enabled for automatic<br>end-of-day distribution<br>by default; can be<br>disabled by Participants<br>and/or Service<br>Providers.|Generated after<br>cycle day<br>rollover and<br>typically<br>distributed by<br>7:30 p.m. ET<br>(unless the cycle<br>date is<br>extended)<br>Download XML,<br>CSV or PDF via<br>the FedNow<br>interface|<br>Correspondents can receive a Correspondent account activity totals report with all their<br>respondent RTN totals:<br>•<br>Sub-totaled by each direct respondent RTN.<br>•<br>Includes only the value messages that were successfully settled in<br>the Correspondent’s account.<br>Correspondents can request either their own activities report (AATR/IATR) or<br>respondents’ reports (CATR/CITR) using the account report request message<br>(camt.060) or via the FedNow interface. If requesting for respondent’s activity, the report<br>includes activity for all respondents. If Correspondents have enabled automatic end-of-<br>day distributions, they receive both AATR and CATR reports.|
|Correspondent<br>intraday account<br>activity totals report<br>(camt.052)<br>Report code: CITR|N/A|Intraday by<br>request<br>Download XML,<br>CSV or PDF via<br>the FedNow<br>interface||

> 180 If the report size requires pagination, it is only available via ISO messaging. See details above on pagination specifications.

> 181 For Participants using the negative list, the additional information field shows fraud rejection codes (F002, F101, F008, F009) or a timeout warning code (F004, F010, F011). See Fraud Mitigation Tools section for more information.

<!-- page 111 -->

|Correspondent<br>account activity<br>details report<br>(camt.052)<br>Report code: CADR|Disabled for automatic<br>end-of-day distribution<br>by default; can be<br>enabled by Participants<br>and/or Service<br>Providers.|Generated after<br>cycle day<br>rollover, and<br>typically<br>distributed by<br>9:00 p.m. ET<br>(unless the cycle<br>date is<br>extended)<br>Download XML<br>via the FedNow<br>interface<sup>182</sup>|Report contains the same account information as the Participant report above, except it<br>only includes value messages that were successfully settled within the Correspondent’s<br>account. Includes an individual report for each Correspondent/Respondent RTN<br>relationship.<br>Correspondents may request reports on their own activities (AADR), reports for all<br>their respondents (CADR) or a single respondent’s report (CADR) using the account<br>report request message (camt.060) or FedNow interface. If a Correspondent has<br>automatic end-of-day distribution enabled, they receive their AADR and all their<br>respondents’ CADR.|
|---|---|---|---|
|**Accounting Reports**<br>For details on how to|<br>access these reports,see th|eAccount Manage|ment Guideon FRBservices.org**_._**|
|Daily statement of<br>account|Automatically provided<br>to Master Accounts;<br>Non-Account Holders<br>(including Subaccounts<br>and Other Secondary<br>RTNs) must subscribe<br>via the Accounting<br>Information Services<br>(AIS)form.||• Available to Master Account holders and subscribing non-account holders.<br>• Provides summary debit and credit totals (for all services) at the transaction code<br>and RTN level (e.g., by their own, subaccount RTNs, other secondary RTNs<br>(OSRTNs) and respondent RTNs.|
|Financial institution<br>reconcilement data<br>file<br>FIRD file|Must subscribe to<br>receive. In addition,<br>must request to have<br>FedNow Service detail<br>included.||• Available to subscribing Master Account holders.<br>• Allows automation of internal reconcilement and posting functions for Participants’<br>convenience.<br>• Designed to interface with an institution’s internal accounting system.<br>• Includes all transaction data in:<br>• Daily statement of account<br>• Fedwire Funds<br>• Fedwire Securities<br>• FedNow Service details can be included by subscription.|
|Statement of<br>account<br>spreadsheet file<br>SASF|Must subscribe to<br>receive. In addition,<br>must request to have<br>FedNow Service detail<br>included.||• Available to subscribing Master Account holders.<br>• Statement provided in spreadsheet format to assist with reconcilement functions.<br>• Includes:<br>• Credit/debit activity posted by Federal Reserve Banks<br>• Detailed information about transactions for Master Accounts<br>• Respondent activity for Correspondent FIs<br>• Fedwire Funds, Fedwire Securities and FedNow Service details can be included<br>within subscription|

> 182 If the report size requires pagination, it is only available via ISO messaging. See details above on pagination specifications.

<!-- page 112 -->

## d. How to Initiate a FedNow Service Report Request (camt.060)

While FedNow Service reports vary in their timing, content and purpose, report requests and retrieval offer similar message flows and issue resolutions:

#### **1. Sending and Validation Stage**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Sender FI**|Sends the report request (camt.060)<br>to the FedNow Service.|FedNow Service<br>receives request<br>with all necessary<br>details.|Request cannot be processed due to missing<br>or incorrect details.|1.<br>Review the error code<br>description.<sup>183</sup><br>2.<br>Correct the identified error(s) to<br>ensure all subsequent|
|**FedNow**<br>**Service**|Receives message from Sender FI<br>and runs through all applicable<br>validations listed below.|<br>Message passes<br>all validations.|<br>Message fails validation. The FedNow Service<br>rejects the message immediately and sends a<br>Message Reject (admi.002) with the<br>appropriate reason code to the Sender FI.|messages sent to FedNow<br>Service meet requirements.<br>3.<br>If needed, send a new<br>message.|

**Validations for Account Re** **<mark>p</mark> ort Re** **<mark>q</mark> uest** **<mark>(</mark> camt.060** **<mark>)</mark>**

- Valid message signature • FedNow Service ISO 20022 schema rules followed

- • Valid message size • Valid reporting period, as applicable • XML syntax • Valid profile status • Authorized sender

#### **2. Response** **<u>Stage</u>**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions**<br>**Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**FedNow**<br>**Service**|The FedNow Service delivers the requested<br>camt.052 report with corresponding report code<br>Report options.|Report(s) is received by<br>Participant within<br>seconds.|Report(s) is not<br>received by<br>Participant.|<br>The Participant should send a new request<br>or can download the report via the FedNow<br>interface.<br>Note: If the request includes multiple<br>historical reports, response from the<br>FedNow Service could take longer.|

183 See the Error and Warning Codes and Descriptions section.

<!-- page 113 -->

# **16.2. Adhoc Query Tool**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 114 -->

# **Appendix**

- **a. Consolidated Response Times**

- **b. Support**

- **c. Network Limits**

- **d. Error and Warning Codes and Descriptions**

- **e. FedNow Service Required Test Cases for Certification f. FedNow Service ISO Messaging Charts**

- **g. Service Level Expectations**

# **A. Consolidated Response Times**

This section provides a consolidated view of the required and recommended response times for Participants on the FedNow Service. Information below is also included in the corresponding sections.

Below are message response requirements. The requirements are enforced by the FedNow Service and Federal Reserve Banks.

|**Custo**<br>|**mer Credit Transf**<br>|**er (pacs.008) & Paym**<br>|**ent Return (pacs.004) Response Time Requirements**<br>|
|---|---|---|---|
|**Participant Action**|**ISO 20022**<br>**Message**|**Response Code**|**Response Guidelines**|
|<br>Participant responds to the<br>pacs.008 or pacs.004 message<br>within the specified time frame.|Participant<br>payment status<br>(pacs.002)|Accept (ACTC)<br>Reject (RJCT)|(Final response) - Within Receiver FI reserved response time.|
|||Accept Without<br>Posting (ACWP)|(Initial response) - Within Receiver FI reserved response time.|
|||Accept (ACCC)|<br>(Optional additional response after ACSC) - As soon as possible, once funds are<br>posted to end customer.|
|||Pending (PDNG)<br>Reject (RJCT)<br>Block (BLCK)<br>Accept(ACCC)|(Final response, after ACWP) - No later than midnight (ET) of the next standard<br>business day (M-F, except holidays), unless investigation is still pending. If<br>investigation is ongoing response of pending (PDNG) must be provided.|

- Below are message response guidelines that we strongly recommend Participants follow. Participants should consider that response times may differ if the Participant receiving the message is signed off from the service or not able to respond due to maintenance or other conditions.

If an initial response or the admi.007 is not received after sending nonvalue message, the Participant can send a payment status request (pacs.028) or an

information request (camt.026) at midnight (ET) of the next standard business day (M-F, except holidays).

<!-- page 115 -->

||**P**<br>|**ayment Status Requ**<br>|**est Response Time Guidelines**<br>|
|---|---|---|---|
|**Participant Action**|**ISO 20022**<br>**Message**|**Response Code**|**Response Guidelines**|
|<br>Participant sends a payment<br>status request (pacs.028) to the<br>Receiver FI.|Payment status<br>request<br>(pacs.028)|N/A|A payment status request can be sent within one year of the final status of the<br>customer credit transfer, payment return or request for payment.|
|<br>Participant responds to the<br>payment status request.|Participant<br>payment status<br>(pacs.002)<br>or<br>RFP response|Accept (ACCC)<br>Reject (RJCT)<br>Pending (PDNG)<br>Reject (RJCT)<br>Block (BLCK)|(Final response) - As soon as possible. Provide the latest status of the customer credit<br>transfer or payment return.|
||(pain.014)|Received (RCVD)<br>Presented<br>(PRES)<br>Accepted (ACTC)<br>Rejected (RJCT)|<br> <br>(Final response) - As soon as possible. Provide the latest status of the request for<br>payment.|

||**Retu**|**rn Request & Respon**|**se (camt.029) Time Guidelines**|
|---|---|---|---|
|**Participant Action**|**ISO 20022**<br>**Message**|**Response Code**|**Response Guidelines**|
|<br>Participant sends Return<br>Request.|Return Request<br>(camt.056)|Any code other than<br>FRAD or WNTB|A return request should be sent within 60 calendar days of the Credit Transfer or LMT<br>settlement.|
|||FRAD|A Return Request should be sent within one calendar day of an FI determining or<br>suspecting a FedNow instant payment is fraudulent. The Return Request can be<br>submitted even if it has been more than 60 calendar days since the Credit Transfer<br>was settled.|
|||WNTB|<br>A Return Request should be sent within 95 calendar days of the Credit Transfer<br>settlement. The 95-calendar-day limit applies even if the Credit Transfer is a<br>Reportable Transfer.|
|Participant sends first response<br>to the return request sender.|Return Request<br>Response<br>(camt.029)|Return request<br>pending (PDCR)<br>Return request<br>accepted (IPAY)|First response – As soon as possible, but no later than midnight (ET) of the next<br>standard business day (M-F, except holidays).<br>If the response is IPAY or PECR, simultaneously initiate a Payment Return or return<br>funds outside the FedNow Service.|
|||Partially executed<br>return request<br>(PECR)||

<!-- page 116 -->

|||<br>Return request<br>rejected (RJCR)||
|---|---|---|---|
|<br>Participant sends second<br>response to the return request<br>sender.|Return Request<br>Response<br>(camt.029)|<br>Return request<br>accepted (IPAY)<br>Partially executed<br>return request<br>(PECR)<br>Return request<br>rejected (RJCR)|A second response is only required when the first response is PDCR.<br>•<br>When responding to a camt.056 that includes any reason code other than<br>WNTB, conclude any investigations and send the second response within 10<br>standard business days (M-F, except holidays) of receiving the camt.056.<br>•<br>When responding to a camt.056 with reason code WNTB, conclude any<br>investigations and send the second response within 20 standard business<br>days (M-F, except holidays) of receiving the camt.056.|

|||**RFP Response(p**<br> <sup>**184**</sup>|<br>**ain.014) Time Guidelines**<br>|
|---|---|---|---|
|**Participant Action**|**Message**|**Response Code**|**Recommended Response Time**|
|Receiver FI provides an initial<br>RFP response to the Sender FI.<br>**_This optional step is a_**<br>**_recommended best practice._**|<br> <br>Initial RFP<br>Response<br>(pain.014)|Received (RCVD)|<br> <br>• Immediately: Receiver FI should inform the Sender FI that the request for payment<br>was received.<br>Follow up as soon as possible after status is determined: When the initial RFP<br>response (pain.014) is RCVD, the Receiver FI should provide a status update to the<br>Sender FI when the Accepted (ACTC) or Rejected (RJCT) status is determined.<br>If automatically accepted (ACTC): If automatic approval is enabled between the<br>Receiver FI and its customer, there is no need to include the interim received or<br>presented responses.|
|||Presented<br>(PRES)|•<br>As soon as possible: Receiver FI should inform the Sender FI once the RFP<br>(pain.013) is presented.<br>•<br>Follow up as soon as possible after status is determined: When the initial RFP<br>response (pain.014) is Presented (PRES), the Receiver FI should provide a status<br>update to the Sender FI when the Accepted (ACTC) or Rejected (RJCT) status is<br>determined.<br>If automatically accepted (ACTC): If automatic approval is enabled between the<br>Receiver FI and its customer, there is no need to include the interim received or<br>presented responses.|
|Receiver FI provides a final RFP<br>response to the Sender FI.|Final RFP<br>Response<br>|Accepted (ACTC)|Up to the RFP expiry date (pain.013), the Receiver FI must send the pacs.008<br>immediately or by the requested execution date.|
||(pain.014)|Rejected (RJCT)|<br>• Immediately, if the Receiver FI is the rejecting party (include the reason code<sup>185</sup>).<br>• As soon as possible, if the Receiver FI’s end customer is the rejecting party (include<br>reason code).|

184 See the FedNow Service ISO 20022 Implementation Guide for additional details. 185 See the FedNow Service ISO 20022 specifications for a list of reason codes.

<!-- page 117 -->

||**RFP C**|**ancellation Request R**|**esponse (camt.055) Time Guidelines**|
|---|---|---|---|
|**Participant Action**|**ISO 20022**<br>**Message**|**Response Code**|**Recommended Response Time**|
|<br>Sender FI asks Receiver FI to<br>cancel a previous RFP.|RFP cancellatio<br>request<br>(camt.055)|n<br>N/A|A Sender FI can request an RFP cancellation if the payment has not been made.|
|Receiver FI provides an initial<br>response to the Sender FI.<br>**_This optional step is a_**<br>**_recommended best practice._**|Initial RFP<br>cancellation<br>request<br>response<br>(camt.029)|Pending<br>(PDCR)|Immediately: Receiver FI should inform the Sender FI that the request is being<br>investigated.|
|Receiver FI provides a final<br>response to Sender FI that|FINAL RFP<br>cancellation|Cancelled<br>(CNCL)|Immediately or up to the requested execution date of the initial RFP (pain.013).|
|payment has been executed.|request<br>response<br>(camt.029)|<br>Rejected<br>(RJCR)|•<br>Immediately on confirmation from the customer/Receiver FI.<br>•<br>Required if status is PDCR pending.|

||**Infor**<br>|**mation Request Respo**<br>|**nse (camt.029) Time Guidelines**<br>|
|---|---|---|---|
|**Participant Action**|**ISO 20022**<br>**Message**|**Response Code**|**Response Guideline**|
|Sender FI provides initial<br>response to Receiver FI, if<br>needed.|<br>Initial information<br>request<br>response<br>(camt.029)|<br>Pending (PDNG)|As soon as possible, but no later than midnight (ET) of the next standard business day<br>(M-F, except holidays).<br>Update every five standard business days (M-F, except holidays) until final response<br>isprovided.|
|<br>Sender FI provides a response to<br>the Receiver FI.|Initial or final<br>information<br>request|Additional<br>information sent<br>(INFO)|<br>As soon as possible, but no later than midnight (ET) of the next standard business day<br>(M-F, except holidays).|
||response<br>(camt.029)|No further<br>information available<br>(NINF)||
|||Duplicate payment<br>(IDUP)||

<!-- page 118 -->

|||Payment initiated<br>(IPAY)|<br>As soon as possible, but no later than midnight (ET) of the next standard business day<br>(M-F, except holidays).<br>In case of IPAY, a payment must be initiated immediately.|
|---|---|---|---|
|Sender FI provides response to<br>the Receiver FI if camt.029 code<br>INFO was previously sent.|Additional<br>payment<br>information<br>(camt.028)|<br>Additional<br>information sent<br>(INFO)|Simultaneously with the information request response (camt.029).|

<!-- page 119 -->

# **B. Support**

Participants that connect to the FedNow Service via a Service Provider should contact that provider for questions or issues related to the connection or other activities the provider performs or manages. Participants or Service Providers with issues or questions that cannot be answered by the provided documentation should contact the Support Center.

- If a Participant wishes to offboard from the FedNow Service, the Participant must contact the Support Center.

FedNow Service support is available via the Support Center 24x7x365. However, the list below summarizes the FedNow Service-related activities not fully available during weekends, holidays or specific hours due to activities extending beyond the FedNow Service. For additional support contacts, navigate to the _<u>Find Your Contacts</u>_ page on FRBservices.org and search by RTN. These activities include, but are not limited to, the below.

- Account Balances via FedNow Service

   - There may be a short period where account balance reports are not available via either a FedNow Service ISO 20022 message (camt.060), FedNow interface or API. This typically occurs around 7:00 p.m. to 7:05 p.m. ET during the end-of-day rollover process on standard business days. If the balance is not available, the request is rejected. Participants either can resend the request after waiting a short time or request a FedNow Service account activity totals report via an ISO message (camt.060) or the FedNow interface.

   - The account balance report may have up to a one-minute delay in FedNow activity captured, even though FedNow Service transactions are final and settled in real time.

##### Account Balances via Fedwire Funds

- The Account Balance report is available via Fedwire Funds; FedNow Service activity is displayed as its own category.

##### Account Balances via Account Management Information (AMI)

- The Account balance report and drill-down capabilities to view FedNow Service totals in AMI may not be available during the end-of-day rollover process.

- • AMI may not be available for short time periods on non-standard business days (weekends and holidays), but the account balance report is available via the FedNow interface.

- The account balance report in AMI may have up to a one-minute delay in FedNow activity captured, even though FedNow Service transactions are final and settled in real time.

##### Correspondent-Respondent Relationship Changes

- Support for activities related to Correspondent-respondent relationships is limited to standard business days and hours (Monday-Friday, except standard Federal Reserve Bank holidays).

- Updates or changes to Correspondent-respondent relationships can be made during standard business days and hours and scheduled to take effect outside standard business days and hours.

<!-- page 120 -->

##### Mergers

- Support for activities related to mergers and acquisitions are limited to standard business days and hours (Monday-Friday, except standard Federal Reserve Bank holidays).

- Updates or changes related to mergers and acquisitions can be made during standard business days and hours and can be scheduled to take effect outside standard business days and hours.

##### Account Open and Closing

- Support for activities related to account open and closing are limited to standard business days and hours (Monday-Friday, except standard Federal Reserve Bank holidays).

- Updates or changes related to account opening and closing can be made during standard business days and hours and scheduled to take effect outside standard business days and hours.

<!-- page 121 -->

# **C. Network Limits**

Network limits are set by the FedNow Service, are subject to change and apply to all Participants and Service Providers that have enabled the related services. Participants may change some settings as long as they do not exceed the network limits.

|**Network Limits**|**Description**|**Value**|**Applicable to**|
|---|---|---|---|
|Credit Transfer maximum<br>transaction value limit|<br> <br> <br>The maximum transaction value limit<br>for a pacs.008.<br>•<br>Pacs.008 messages exceeding<br>the limit are rejected by the<br>FedNow Service.<br>•<br>The limit for Customer Credit<br>Transfer is defaulted to<br>$100,000; Participants can<br>configure their limit up to the<br>Customer Credit Transfer<br>maximum value limit.|$10,000,000|<br> <br>Participants that have any of the following<br>participation types enabled in their<br>Participant Profiles:<br>•<br>Credit Transfer send and receive<br>•<br>Credit Transfer send, receive and<br>receive Request for Payment (RFP)|
|Payment Return maximum<br>transaction value limit|<br>The maximum transaction value limit<br>for a payment return (pacs.004).<br>•<br>Pacs.004 messages exceeding<br>the limit are rejected by the<br>FedNow Service.|$10,000,000|<br>All Participants with a Credit Transfer<br>participation type enabled in their<br>Participant Profiles|
|Liquidity Management Transfer<br>(LMT) maximum transaction value<br>limit|The maximum transaction value limit<br>for LMT (pacs.009).<br>•<br>Pacs.009 messages exceeding<br>the limit are rejected by the<br>FedNow Service.|$500,000,000|<br>All Participants with a Liquidity Management<br>Transfer participation type enabled in their<br>Participant Profiles|
|Liquidity Management Transfer<br>(LMT) operating hours|<br> <br>The hours in which Participants<br>enrolled in LMT can send and/or<br>receive Financial Institution<br>Transfers (pacs.009).<br>•<br>Pacs.009 messages sent outside<br>these hours are rejected by the<br>FedNow Service.|See FedNow Service Operating<br>Hours on FRBservices.org|All Participants with a Liquidity Management<br>Transfer participation type enabled in their<br>Participant Profiles|
|Timeout clock|Maximum allowable time for a<br>transaction (pacs.008, pacs.004 or<br>pacs.009) to settle or be rejected.|20 seconds|<br>All Participants with Credit Transfer or LMT<br>participation types enabled in their<br>Participant Profiles|

<!-- page 122 -->

# **D. Error and Warning Codes and Descriptions**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be_**

**_provided access to this section during the FedNow Service onboarding process._**

<!-- page 123 -->

# **E. FedNow Service Required Test Cases for Certification**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be_**

**_provided access to this section during the FedNow Service onboarding process._**

<!-- page 124 -->

# **F. FedNow Service ISO Messaging Charts**<sup>**186**</sup>

**Table 1** – Customer Credit Transfers; table below outlines the requirements for coding based on participation type.

|**Customer Credit Transfer Messages**|**Credit Tran**<br>**O**|**sfer Receive**<br>**nly**|**Credit Transf**|**er Send/Receive**|<br>**Send/R**|**eceive with**|**Receive RFP**|
|---|---|---|---|---|---|---|---|
||**Send**|**Receive**|**Send**|**Receive**|**Send**||**Receive**|
|<br>**pacs.008**–_Customer Credit Transfer_|Prohibited|Mandatory|Mandatory|Mandatory|Mandatory||Mandatory|
|<br>**pacs.002 ACTC**_– Accepted Technical_<br>_Validation_|Mandatory|N/A|Mandatory|N/A|Mandatory||N/A|
|<br>**pacs.002 ACSC**_– Accepted and_<br>_Settled_|N/A|Mandatory|N/A|Mandatory|N/A||Mandatory|
|<br> <br>**pacs.002 RJCT**–_Rejection_|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory||Mandatory|
|**pacs.002 ACWP**_– Accept Without_<br>_Posting_|Optional|Mandatory|Optional|Mandatory|Optional||Mandatory|
|<br>**pacs.002 ACCC**_– Confirmation of_<br>_posting_|Optional|Conditional|Optional|Mandatory|Optional||Mandatory|
|**pacs.002 PDNG**_– Pending following_<br>_ACWP_|Optional|Conditional|Optional|Mandatory|Optional||Mandatory|
|<br>**pacs.002 BLCK**_– Blocked following_<br>_ACWP_|Optional|<br>Conditional|Optional|Mandatory|Optional||Mandatory|
|<br>**pacs.028**–_Payment Status Request_|Optional|Mandatory|Optional|Mandatory|Optional||Mandatory|
|**Payment Returns**|**Credit Tran**<br>**O**|**sfer Receive**<br>**nly**|**Credit Transf**|**er Send/Receive**|<br>**Send/R**|**eceive with**|**Receive RFP**|
||**Send**|**Receive**|**Send**|**Receive**|**Send**||**Receive**|
|<br>**camt.056**–_Return Request_|Optional|Mandatory|Mandatory|Mandatory|Mandatory||Mandatory|
|<br>**camt.029**–_Return Request Response_|Mandatory|Conditional|Mandatory|Conditional|Mandatory||Mandatory|
|<br>**pacs.004**_– Payment Return_|Optional|Optional|Mandatory|Mandatory|Mandatory||Mandatory|
|<br>**Reuests for Pament**|**Credit T**|**ransfer Receive**|**Only**<br>**C**|**redit Transfer S**|**end/Receive**<br>|**Send/Receiv**|**e with Receive RFP**|
|**q  y**|**Send**|**Recei**|**ve**|**Send**|**Receive**|**Send**|**Receive**|
|<br>**pain.013**–_Request for Payment_<br>_(RFP)_|Optional|Prohibi|ted|Optional|Prohibited|Optional|Mandatory|
|<br> <br>**pain.014**–_Request for Payment_<br>_Response_|N/A|Conditio|nal|N/A|Conditional|Mandatory|Conditional|
|<br> <br>**camt.055**–_RFP Cancellation Request_|Optional|Prohibi|ted|Optional|Prohibited|Optional|Mandatory|
|<br>**camt.029**–_RFP Cancellation Request_<br>|N/A|Conditio|nal|N/A|Conditional|Mandatory|Conditional|
|_Response_||||||||
|<br>**Information Reuest Messaes**|**Credit T**|**ransfer Receive**|**Only**<br>**C**|**redit Transfer S**|**end/Receive**<br>|**Send/Receiv**|**e with Receive RFP**|
|**q g**|**Send**|**Recei**|**ve**|**Send**|**Receive**|**Send**|**Receive**|
|<br>**camt.026**–_Information Request_|Optional|Mandat|ory|Optional|Mandatory|Optional|Mandatory|

186 Does not include any requirements for non-ISO messaging (i.e., MQ Messages)

<!-- page 125 -->

|<br>**camt.029**–_Information Request_<br>_Response_|Mandatory|Conditional|Mandatory|Conditional|Mandatory|Conditional|
|---|---|---|---|---|---|---|
|<br>**camt.028**–_Additional Payment_<br>_Information_|Optional*|Conditional|Optional|Conditional|Optional|Conditional|
|**At Rti M**|**Credit Tran**|**sfer Receive Only**|**Credit Transfer**|**Send/Receive**|**Send/Receive**|**with Receive RFP**|
|**ccoun eporng essages**|**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|**_camt.060 –_**_Account Reporting_<br>_Request_|Optional|N/A|Optional|N/A|Optional|N/A|
|**_camt.052–_**_Account Balance Report_|N/A|Optional|N/A|Optional|N/A|Optional|
|**_camt.052 –_**_Account Activity Totals_<br>_Report_|N/A|Optional|N/A|Optional|N/A|Optional|
|**_camt.052 –_**_Account Activity Details_<br>_Report_|N/A|Optional|N/A|Optional|N/A|Optional|
|**_camt.054 –_**_Account Debit/Credit_<br>_Notification_|N/A|Optional|N/A|Optional|N/A|Optional|
|**St M**|**Credit Tran**|**sfer Receive Only**|**Credit Transfer**|**Send/Receive**|**Send/Receive**|**with Receive RFP**|
|**ysem essages**|**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|**_admi.002– _**_Message Reject_|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|
|**_admi.007–_**_Receipt Acknowledgement_|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|
|**_admi.004–_**_FedNow Broadcast_|N/A|Mandatory|N/A|Mandatory|N/A|Mandatory|
|**_admi.004–_**_Participant Broadcast_|Mandatory|N/A|Mandatory|N/A|Mandatory|N/A|
|**_admi.011 –_**_FedNow System_<br>_Response_|N/A|Mandatory|N/A|Mandatory|N/A|Mandatory|
|**_admi.006–_**_Retrieval Request_|Optional|N/A|Optional|N/A|Optional|N/A|
|**_admi.998–_**_FedNow Participant File_|N/A|Mandatory|N/A|Mandatory|N/A|Mandatory|

<!-- page 126 -->

_*FIs should use the camt.028 when providing additional information to another Participant._

**Table 2** – FI Credit Transfers – Liquidity Management Transfers; table below outlines the requirements for coding based on participation type.

||**Settle**|<br>**ment**|**Liquidity M**|**anagement**|**L**|**MT**|
|---|---|---|---|---|---|---|
|**Credit Transfer Messages**|**Onl**|**y**<sup>187</sup>|**Transfers (LMT**|**) Receive Only**|**Send/**|**Receive**|
||**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|**_pacs.009–_**_FI Credit Transfer_|Prohibited|Prohibited|Prohibited|Mandatory|Mandatory|Mandatory|
|**_pacs.002–_**_FedNow Payment Status Report_|Prohibited|Prohibited|N/A|N/A|N/A|Mandatory|
|**_pacs.028–_**_Payment Status Request_|Prohibited|Prohibited|Prohibited|N/A|Optional|N/A|
|**At Rti M**|**Settlem**|**ent only**|**LMT Rece**|**ive Only**|**LMT Se**|**nd/Receive**|
|**ccoun eporng essages**|**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|**_camt.060–_**_Account Reporting Request_|Optional|N/A|Optional|N/A|Optional|N/A|
|**_camt.052–_**_Account Balance Report_|N/A|Optional|N/A|Optional|N/A|Optional|
|**_camt.052–_**_Account Activity Totals Report_|N/A|Optional|N/A|Optional|N/A|Optional|
|**_camt.052–_**_Account Activity Details Report_|N/A|Optional|N/A|Optional|N/A|Optional|
|**_camt.054–_**_Account Debit/Credit Notification_|N/A|Optional|N/A|Optional|N/A|Optional|
|**St M**|**Settlem**|**ent only**|**LMT Rece**|**ive Only**|**LMT Se**|**nd/Receive**|
|**ysem essages**|**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|**_admi.002–_**_Message Reject_|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|
|**_admi.004–_**_FedNow Broadcast_|N/A|Mandatory|N/A|Mandatory|N/A|Mandatory|
|**_admi.004– _**_Participant Broadcast_|Prohibited|N/A|Mandatory|N/A|Mandatory|N/A|
|**_admi.011–_**_FedNow System Response_|N/A|N/A|N/A|Mandatory|N/A|Mandatory|
|**_admi.006–_**_Retrieval Request_|Optional|N/A|Optional|N/A|Optional|N/A|
|**_admi.998 –_**_FedNow Participant File_|N/A|Mandatory|N/A|Mandatory|N/A|Mandatory|

187 Stand-alone participation type.

<!-- page 127 -->

# **G. Service Level Expectations**<sup>**188**</sup>

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be_**

**_provided access to this section during the FedNow Service onboarding process._**

> 188 The service level expectations are subject to change over time, and additional expectations may be added that focus on different areas of the service.
