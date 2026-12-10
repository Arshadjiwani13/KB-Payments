---
document_id: g07-019
title: Federal Reserve — FedNow Service Operating Procedures v3.2 (June 2025)
group: G07
group_title: Payment Messaging Standards
also_in:
- G02
source: Federal Reserve Financial Services
regulator: FRB
jurisdiction: US
doc_type: rulebook
tier: 1C
status: in-force
effective_date: 2025-06
licence: public
source_url: https://frbservices.org/wp-content/uploads/062425-fednow-service-operating-procedures.pdf
format: pdf
page_count: 123
retrieved: '2026-12-10'
retrieval_status: OK
sha256: cb639d309489df425ebfe44bc0bec424bd5343a8815dac25893a390d0350ef23
converter: pymupdf4llm/2.0
tags:
- fednow
- frb
- g07
- iso20022
- rulebook
- us
---

# Federal Reserve — FedNow Service Operating Procedures v3.2 (June 2025)

> **Publisher:** Federal Reserve Financial Services · **Jurisdiction:** US · **Type:** rulebook · **Tier:** 1C · **Status:** in-force · **Date:** 2025-06  
> **Source:** <https://frbservices.org/wp-content/uploads/062425-fednow-service-operating-procedures.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 123 · **Original:** [g07-019-federal-reserve-fednow-service-operating-procedures-v32-june.pdf](../originals/g07-019-federal-reserve-fednow-service-operating-procedures-v32-june.pdf)  
> FedNow rules incl. ISO 20022 message set (pacs.008/002, pain.013/014, camt) — replaces dead FedNow ISO page

---

<!-- page 1 -->

**APIs**

**_FedNow_**<sup>**_®_**</sup> **_Service Operating Procedures_**

June 2025 Version 3.2

<!-- page 2 -->

- © 2022-2025 Federal Reserve Banks. Materials are not to be used without consent.

The FedNow Service Operating Procedures provide operational details for the FedNow Service. The Federal Reserve Banks may change these Operating Procedures at any time and will endeavor to provide at least 30 days’ prior notice for material changes. The terms governing the FedNow Service will govern to the extent of any inconsistency between these Operating Procedures and those terms. The Financial Services logo, “FedNow,” “Fedwire” and “FedLine” are service marks of the Federal Reserve Banks. A list of marks related to financial services products that are offered to financial institutions by the Federal Reserve Banks is available at FRBservices.org/terms. “ISO<sup>®</sup> 20022” is a registered service mark of the International Organization for Standardization.

Other marks identified in this document are trademarks of their respective holders. Use of them does not imply any affiliation or endorsement.

<!-- page 3 -->

# **Table of Contents**

|Tabl|<br>e of Contents … 3|
|---|---|
|1.|<br>FedNow<sup>®</sup>Service Terms  … 5|
|2. In|<br>troduction … 6|
|3.|<br>Anti-Money Laundering and Sanctions Compliance … 8|
|4.|<br>General … 9|
|5.|Participant and FedNow Service Availability Expectations … 11|
|6.|FedNow Service Funds Transfer Business Day Rollover (FedNow Service Cycle Day Rollover)  … 14|
|7.|Message Signing … 17|
|8.|FedNow Service Profiles Overview … 20|
|8.1.|FedNow Participant Profiles  … 24|
|8.2.|Authorized Connection Profile … 32|
|8.3.|How to Configure or Request Profile Changes … 36|
|8.4.|FedNow Profile Considerations (Service Providers and Multiple Profiles)  … 37|
|9.|FedNow Interface on FedLine Solution Overview … 41|
|10.|Risk Mitigation  … 41|
|10.1|.<br>Correspondent Net Send Limit … 41|
|10.2|.<br>Fraud Mitigation Tools … 42|
|10.3|<br>.<br>Fraud Mitigation Tools - Participant Negative List  … 45|
|10.4|<br>.<br>Fraud Mitigation Tools - Account Activity Thresholds … 48|
|<br>11.|Fraud Reporting  … 49|
|12.|Request for Payment Warranties and Expectations … 50|
|13.|FedNow Service Messaging  … 54|
|13.1|.<br>FedNow Service Messaging – APIs … 54|
|13.2|<br>.<br>FedNow Service Messaging - FedNow ISO 20022 Messages … 55|
|14.|System Messages  … 60|

<!-- page 4 -->

|14.1.|<br>Participant Broadcast Message (admi.004) … 61|
|---|---|
|14.2.|<br>FedNow Service Broadcast Messages (admi.004) … 66|
|14.3.|<br>FedNow Participant List (admi.998) … 68|
|14.4.|<br>Receipt Acknowledgement (admi.007) … 70|
|15.|Value Messages  … 72|
|15.1.|<br>Customer Credit Transfer (pacs.008) … 75|
|15.2.|<br>Return Request (camt.056) and Payment Return (pacs.004)  … 82|
|15.3.|<br>Liquidity Management Transfer (Financial Institution Credit Transfer) (pacs.009)  … 87|
|16.|Nonvalue Messages  … 91|
|16.1.|<br>Request for Payment (RFP) (pain.013) … 92|
|16.2.|<br>Information Request (camt.026)  … 99|
|16.3.|<br>Account Credit/Debit Notification (camt.054) … 102|
|17.|Reports and Reconciliation … 103|
|17.1.|<br>FedNow Service and Accounting Reports  … 104|
|17.2.|<br>Adhoc Query Tool … 111|
|App|endix … 112|
|A.|Consolidated Response Times … 112|
|B.|Support … 115|
|C.|Network Limits … 117|
|D.|Error and Warning Codes and Descriptions  … 119|
|E.|FedNow Service Required Test Cases for Certification … 120|
|F.|FedNow Service ISO Messaging Charts … 121|
|G.|Service Level Expectations … 123|

<!-- page 5 -->

# **1. FedNow**<sup>**®**</sup> **Service Terms**

**Authorized Connection Profile (ACP)** – A profile that defines connectivity settings to the FedNow Service<sup>1</sup> for a Participant or Service Provider, which are used

to process and manage messages and payments on behalf of one or multiple RTNs.

**Connection Party** – A role played by a Participant or Service Provider that maintains an electronic connection to the FedNow Service through which the

organization enables one or more RTNs to access the FedNow Service.

**Connection Point** – The grouping of endpoints maintained by a Participant or Service Provider in their role as a Connection Party that enables them to

communicate with the FedNow Service.

**Correspondent** – A financial institution (FI) that maintains a Master Account with a Federal Reserve Bank and has agreed to maintain a Settlement Account for another FedNow Participant.

**FedNow Participant** – An FI authorized by a Federal Reserve Bank to send, receive or settle messages through the FedNow Service. Also referred to as Participant throughout Operating Procedures.

**FedNow Service Funds Transfer Business Day** – The funds transfer business day for the FedNow Service as detailed on the FRBservices.org website.

Throughout the Operating Procedures will also be referred to as “FedNow Service cycle day” or “cycle day.”

**Instant Payment Message** – A payment order sent by or received by a FedNow Participant, other than payment orders that are liquidity management transfer (LMT) Payment Messages.

- **LMT Payment Message** – A payment order sent by or received by a FedNow Participant instructing a Federal Reserve Bank to effect a Liquidity Management Transfer.

**Nonvalue Messages** – Messages sent through the FedNow Service that are not payments and do not generate any accounting entry by the FedNow Service on the books of any Federal Reserve Bank.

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

The FedNow Service is an interbank 24x7x365 real-time gross settlement (RTGS) service with integrated clearing functionality that helps enable financial institutions to deliver end-to-end instant payments to their customers. Like other payment and settlement services offered by the Federal Reserve, the service settles obligations between financial institutions by generating entries to Federal Reserve Bank Master Accounts. Through financial institutions participating in the FedNow Service, end customers can send and receive payments any time, any day, anywhere, and have full access to those funds immediately.

The Federal Reserve Banks may change these Operating Procedures at any time and will endeavor to provide at least 30 days’ prior notice for material changes.

- a. Terms and Conditions

The terms governing the FedNow Service, including the Federal Reserve Banks’ applicable Operating Circulars, govern to the extent of any inconsistency between these Operating Procedures and those terms.

b. Purpose

This document provides an operational description of the FedNow Service, including expectations, requirements and guidance for FedNow Participants on the use of the service. The Operating Procedures should be used in combination with the documents listed in the table below to provide a comprehensive understanding of the FedNow Service.

|**Document**|**Purpose**|
|---|---|
|<br>FedNow Operating Circular 8 and other<br>applicable OperatingCirculars|Governs the terms of the FedNow Service and other related terms.|
|FedNow Service Operating Procedures|Details about the FedNow Service, including expectations, requirements and guidance to be followed by<br>FedNow Participants.|
|FedNow Service ISO 20022 Message<br>Specifications|<br>ISO 20022 message implementation guidelines for the FedNow Service, the FedNow Service ISO 20022<br>Implementation Guide and ISO 20022 Message Flows.|
||This document is itself a technical specification for the FedNow Service which, in combination with the<br>FedNow Service Technical Specifications document, describes how to execute message processing to and<br>from the FedNow Service.|
|FedNow Service Technical Specifications,<br>available on the FedNow DevRel resource|<br>Provides technical details needed for application development with the FedNow Service.<br>This must be used in combination with the FedNow Service ISO 20022 Message Specifications document<br>to execute messageprocessingwith the FedNow Service.|

c. Service Eligibility

The Federal Reserve Banks may grant FedNow Service access to any organization eligible to maintain a Master Account with a Federal Reserve Bank. This generally includes, but is not limited to, depository institutions, member banks, U.S. branches and agencies of foreign banks, Edge and agreement corporations, and certain organizations for which a Federal Reserve Bank acts as a fiscal agent.

<!-- page 7 -->

Each Federal Reserve Bank will exercise its discretion in determining whether an organization that is legally eligible for a Master Account will be permitted to use the service.

## d. Roles in the FedNow Service

A financial institution can play one role or a combination of roles in the FedNow Service.

- a. FedNow Participant: Has a FedNow Participant Profile to receive and/or send and receive (instant payments, Liquidity Management Transfers, nonvalue messages, etc.) and has accounting information established for payment settlement, either via a Master Account or Correspondent.

- b. Service Provider: Acts as an agent of a FedNow Participant and is authorized by that Participant to do one or more of the following:

   - Initiate, transmit or receive messages on behalf of the Participant;

   - Operate or otherwise manage the Electronic Connection used to send or receive messages on behalf of the Participant; or

   - Obtain information, select the security procedure, profile settings or processing options on behalf of the Participant.

- c. Correspondent: Maintains a Master Account with a Federal Reserve Bank and has agreed to maintain a Settlement Account for another FedNow Participant.

An organization that is not a financial institution can be a Service Provider in the FedNow Service. To the extent a FedNow Participant uses a Service Provider(s), requirements in these Operating Procedures otherwise applicable to FedNow Participants also apply to the Service Provider when it performs functions as an agent on behalf of a FedNow Participant.<sup>2</sup>

For all instant payments, the originators and beneficiaries must either be FedNow Participants or must have a direct U.S. deposit account relationship with a FedNow Participant. The FedNow Service supports instant payments by OBO Account Holders at FedNow Participants on behalf of third parties so long as:

- The OBO Account Holder identified as the originator or beneficiary in the instant payment sends or receives the instant payment on behalf of another person that is the ultimate sender or recipient (the “Ultimate End Customer”);

- The OBO Account Holder is acting as an agent for the Ultimate End Customer or has entered into an agreement with the Ultimate End Customer to send and/or receive payments on its behalf;

- No intermediary bank other than a Reserve Bank is involved in the funds transfer;

- Any payment received by the OBO Account Holder on behalf of the Ultimate End Customer satisfies the payor’s obligation to the Ultimate End Customer; and

- The Ultimate End Customer:

   - Is a resident or otherwise domiciled in the United States; and

   - Will have immediate access to any funds received through the FedNow Service by the OBO Account Holder as beneficiary.

> 2 See FedNow Profile section for additional considerations related to multiple Service Providers and correspondents.

<!-- page 8 -->

# **3. Anti-Money Laundering and Sanctions Compliance**

- a. Compliance

Under the terms of the service, the Federal Reserve Banks impose compliance-related requirements on FedNow Participants that use the service on behalf of their customers. Participants must maintain:

   - a. Compliance programs that are consistent with applicable anti-money laundering and sanctions laws and reasonably designed to manage compliance risks associated with FedNow Service activity;

   - b. Customer due diligence programs consistent with Financial Crimes Enforcement Network (FinCEN) standards; and c. Reasonable procedures for screening customer information against current sanction lists and updated lists to the extent customers might be a party to a FedNow Service transaction.<sup>3</sup>

- These requirements are independent of, and do not supersede, any obligation a prospective Participant has under applicable law. However, they also are generally consistent with requirements placed on federally supervised financial institutions under applicable law and supervisory standards.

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

Settlement of value messages becomes final at the earlier of when the FedNow Service records the transaction’s debit or credit, or when the FedNow Service sends an Advice of Credit message (pacs.002 for instant payments or pacs.009 for LMT).

b. Account Balance Management

Participants in the FedNow Service are expected to manage their Master Account balances in compliance with Federal Reserve policies, including managing their activities to avoid negative balances at the close of each business day (i.e., to avoid overnight overdrafts) and to stay within intraday overdraft capacity. As a general matter, the Federal Reserve Banks will not reject FedNow value messages (pacs.008, pacs.004, pacs.009) based on a Participant’s insufficient balance or overdraft capacity; however, a Federal Reserve Bank may temporarily prevent the Participant from sending value messages through the service if a Participant’s intraday overdraft reaches a level that in a Federal Reserve Bank’s discretion poses heightened risk to that Federal Reserve Bank. If a Federal Reserve Bank prevents a Participant from sending value messages through the service, the Federal Reserve Banks will notify the Participant.

## c. Service Level Expectations

The Service Level Expectations<sup>5</sup> are established to define expectations for Participants to support a healthy and viable instant payments network for all users of the FedNow Service.

4 Settlement relationships are managed by the National Accounting and Customer Support (NACS) area of the Financial Support Office (FSO), and can be established, updated or terminated by completing the Operating Circular Appendix 2 - Transaction and Service Fee Settlement Authorization Form (FRBservices.org). 5 For details on the Service Level Expectations, see the Appendix on Service Level Expectations.

<!-- page 10 -->

The Service Level Expectations are reviewed at the financial institution level. Meaning if a financial institution has multiple RTNs on the FedNow Service, the Service Level Expectations are calculated across all RTNs on the Service. In exercising discretion to determine the appropriate course of action in response to the Participant’s failure to meet the Service Level Expectations, the Reserve Banks may take such action at either the RTN or FI level.

- d. Responding to Messages

Participants are expected to respond to all messages based on the guidelines outlined in these Operating Procedures. This includes responding to inquiries and requests sent from FedNow Participants or the FedNow Service.

- e. FedNow Interface via FedLine Advantage<sup>®</sup>

The FedNow interface is accessible to appropriately credentialed subscribers via FedLine Advantage and can be accessed via FedLine Advantage using a WAN or VPN device. The FedNow interface enables Participants, or Service Providers acting on their behalf, to pull reports, execute queries, manage components of participation types and manage risk mitigation tools.<sup>6</sup> All Participants are required to have subscribers with access to the FedNow interface or enable their Service Provider to have access to the FedNow interface on their behalf to update components of participation types and settings, as needed.

- f. Customer Testing Environment and Testing Requirements

The FedNow Service customer testing environment enables FedNow Participants and Service Providers to test their implementation and ability to use the service. Participants and Service Providers gain access to the customer testing environment as part of the onboarding process. The customer testing environment generally resembles the FedNow Service production environment. FedNow Participants and Service Providers must test their ability to use or continue to use the FedNow Service before moving into the production environment. This includes after making changes to supported functionality, operations, hardware or software that might affect the FedNow Participant’s or Service Provider’s use of the FedNow Service. All Participants and Service Providers are expected to execute tests to confirm their ability to use the FedNow Service and any of their organization’s downstream applications or services. Participants and Service Providers are also expected to receive and respond to messages based on their expected volume.

All Connection Parties, either FI or Service Provider, responsible for message processing must be set up for both the test environment and the production environment. It is strongly recommended that Participants and Service Providers simulate their production setup in the customer testing environment (profile settings, participation type(s), etc.) for initial certification. While the production setup can be replicated, the testing environment has unique certificates, connection points and queues. Additional details on testing requirements, recommendations, tools and differences between the Customer Testing Environment and Production can be found in the FedNow Service Customer Testing Program documentation.<sup>7</sup>

6 As defined in the Participant Profile section.

> 7 Available on the FedNow DevRel resource.

<!-- page 11 -->

**5. Participant and FedNow Service Availability Expectations**

   - **a. Participant Availability – Planned Downtime b. Participant Availability – Unplanned Downtime**

   - **c. Retrieving and Reviewing Dropped Messages**

   - **d. FedNow Service Availability**

The FedNow Service is a 24x7x365 service with no expectations of planned downtime.

Each FedNow Participant and Service Provider should maintain the ability to receive and, if applicable, send messages through the FedNow Service and make funds immediately available, as soon as practicable, but no longer than a few seconds, to its customers on a 24-hour basis each calendar day, including weekends and Federal Reserve holidays.

Liquidity Management Transfer Only Participants<sup>8</sup> are only expected to be available when the LMT window is open.<sup>9</sup>

a. Participant Availability – Planned Downtime

Participants and Service Providers may need downtime for planned maintenance. Participants’ planned downtime should not exceed two sequential hours or 24 hours total per quarter, and any planned downtime must be scheduled on Sundays between 2 a.m. and 6 a.m. ET. Participants and Service Providers are expected to take steps to reduce their need for planned downtime that better accommodates continuous operations over time.

For planned downtime, Participants that are enabled to receive instant payments (Customer Credit Transfer Send and Receive or Receive Only participation types) are required to sign off via a Participant broadcast message (admi.004) or through the FedNow interface, if the downtime affects its ability to respond to pacs.008 and pacs.004 messages within the reserved response time or affect its ability to immediately make the funds available.

Upon acknowledgment of a Participant’s request to sign off either via Participant broadcast message (admi.004) or the FedNow interface, the FedNow Service communicates within seconds to all Connection Parties via a FedNow Broadcast Message (admi.004) and the FedNow Service rejects any instant payments (pacs.008 and pacs.004) that are sent to the signed-off Participant. The FedNow Service continues to send all other messages to the relevant queue(s) for the signed-off Participant to retrieve. While signed off from receiving instant payments, Participants may still respond to other messages and initiate all message types.<sup>10</sup> If applicable, Participants should implement internal processes to disable sending messages during their planned maintenance.

An indication that the Receiver FI is taking planned downtime is a delay in the Receiver FI sending the receipt acknowledgement (admi.007) after receiving a nonvalue message.<sup>11</sup> The Receiver FI is required to send a receipt acknowledgement (admi.007) after receiving any nonvalue messages.

The Federal Reserve Banks expect all Participants to meet the above expectations related to availability and will contact Participants not meeting these

expectations. Participants should communicate directly with their customers about downtime if their experience is affected.

b. Participant Availability – Unplanned Downtime

Participants and Service Providers must establish appropriate monitoring and alerting capabilities to resolve availability issues that may arise. The FedNow Participant should contact the Support Center for guidance on unplanned downtime and any action to be taken. If the downtime affects Participants’ ability to

- 8 Participants that have the participation type of LMT Send and Receive or LMT Receive Only.

9 See Network Limits section for additional details.

10 See Participant Broadcast for additional details on sign off.

11 See Receipt Acknowledgement (admi.007) section for additional details.

<!-- page 12 -->

respond to pacs.008 and pacs.004 messages within the reserved response time or affects their ability to immediately make the funds available, Participants should sign off from the service to minimize impact to other Participants and end customers. It is also recommended that Participants implement internal processes to disable sending messages during the unplanned downtime, if applicable.

Participants are expected to reconcile all messages delivered by the FedNow Service and respond to applicable messages delivered by the FedNow Service within the required or recommended response times or as soon as able to.<sup>12</sup> This includes messages delivered when the Participant is in unplanned downtime. Participants also are responsible for reconciling and responding to any messages that are dropped from the queue during downtime.

## c. Retrieving and Reviewing Dropped Messages

Participants are expected to retrieve and review all relevant messages delivered by the FedNow Service, including messages that were dropped from queues (i.e., due to message expiration or exceeding the queue depth<sup>13</sup> ). Upon review, Participants must respond to applicable messages delivered by the FedNow Service within the recommended response times<sup>14</sup> or as soon as possible if the recommended time has elapsed.

To retrieve and respond to messages that are dropped from the queue, the Participant should follow the steps below. Additional details can be found by referencing sections noted in the footnotes.

- Reconcile using Account Activity Reports – Participants:

   1. Request the Account Activity Totals Report once back online or at the end of the cycle day via the FedNow interface or via camt.060 with code IATR if intraday or code AATR<sup>15</sup> if end of day (if not enrolled to automatically receive the report at the end of day).

   2. Compare the total count of messages received to Participant’s internal system count.

      - a. If there is a discrepancy, request the Account Activity Details Report (AADR), which is available after end-of-day processing is complete via the FedNow interface or via camt.060 with code AADR<sup>16</sup> to identify the details for the message(s). If the Participant needs additional information on a specific message or is required to respond to a message, the Participant should use the Adhoc Query Tool using the message ID(s) in the Account Activity Details Report.

      - b. If a message was sent by the Participant but is not reflected in the report, the FedNow Service did not receive and process the message. The Participant should ensure the message is not a duplicate<sup>17</sup> and if the participant wants to resend the message they should ensure it includes a new unique message ID.

- Reconcile using the Adhoc Query Tool - Participants<sup>18</sup> :

   1. Use the Adhoc Query Tool via the FedNow interface and filter by time to see messages that were sent to the FedNow Service and validated before they were sent to the Participant.

- Reconcile using Account Activity Reports – Correspondents:

   1. Request the Correspondent Account Activity Totals Report once back online or at the end of the cycle day via the FedNow interface or via camt.060 with code CITR if intraday or code CATR<sup>19</sup> if end of day (if not enrolled to automatically receive the report at the end of day).

12 See Recommended Response Times section for additional details.

13 See the FedNow Service Technical Specifications, available on the FedNow DevRel resource, for details on queue expiration and depth.

14 See Recommended Response Times section for additional details.

- 15 See Reports and Reconciliation section for additional details.

16 See Reports and Reconciliation section for additional details.

- 17 See Value Message section for additional details.

- 18 See Adhoc Query Tool section for additional details.

- 19 See Reports and Reconciliation section for additional details.

<!-- page 13 -->

## d. FedNow Service Availability

The FedNow Service operating hours can be found on FRBservices.org. The FedNow Service is a 24x7x365 service. If the FedNow Service experiences planned or unplanned operational interruptions, the Federal Reserve Banks will endeavor to notify Participants through its FRBservices.org Service Status webpage, direct communication or otherwise. FedNow Participants should monitor such communications and be prepared to act on instructions from the Federal Reserve Bank under such circumstances. Instructions may include, but are not limited to, implementing internal processes to avoid sending messages, accessing the FedNow interface to download a new FedNow public key or requesting an intraday summary report to reconcile activity. When the service resumes, Participants should reconcile any messages that may have been in flight when the outage occurred, using reporting, inquiry requests, etc.

<!-- page 14 -->

# **6. FedNow Service Funds Transfer Business Day Rollover (FedNow Service Cycle Day Rollover)**

- **a. Overview b. Additional Details**

- **c. Process of Cycle Day Rollover**

## a. Overview

The FedNow Service processes messages continuously, 24 hours a day, every day of the year. LMT messaging is limited to the specified times as detailed in the FedNow Service operating hours. LMT messages are rejected if received outside the specified times. The FedNow Service does not close; however, for accounting and reconciliation purposes, the FedNow Service Funds Transfer Business Day<sup>20</sup> closes and moves to the next cycle day. Accounting end-of-day processes begin once all Federal Reserve debit and credit processing has completed for the cycle day. The scheduled FedNow Service end of cycle day generally aligns with the close of the Fedwire<sup>®</sup> Funds Service, which is at approximately 7 p.m. ET. If the Fedwire Funds Service extends, FedNow Service’s cycle day extends accordingly, but real-time processing of messaging through the FedNow Service is not impacted. On holidays and weekends when Fedwire Funds is unavailable, the FedNow Service rollover is at approximately 7 p.m. ET. The start of each FedNow Service cycle day immediately follows the end of the previous cycle day, with no disruption in message or transaction processing. The cycle day will differ from the calendar date between cycle day rollover and midnight ET each day. Settlement dates are based on the cycle day rather than the calendar date.

## b. Additional Details

#### **Informing Participants of Cycle Day Rollover**

The FedNow Service sends a broadcast message (admi.004) to all Connection Parties advising them of the cycle day change. If the Fedwire Funds cycle day is extended, then the FedNow cycle day is also extended. A FedNow broadcast message (admi.004) informs Connection Parties of the extension and a subsequent FedNow broadcast (admi.004) is sent once the cycle day changes. Note: FedNow transactions will continue to process and settle, regardless of cycle day rollover timing.

In addition to intaking broadcasts related to cycle day rollover, Participants should use the time stamps included in messages sent from the FedNow Service to confirm the date processed.

The FedNow Service may not roll at the same time every day and there may be a delay in the FedNow Service rollover compared to the Fedwire timing.

#### **Processing Messages During Cycle Day Rollover**

The FedNow Service continues to process payments and other messages before, during and after the cycle day rollover. The cycle day and calendar date are different for messages processed between the funds transfer day rollover and midnight. Messages received during the rollover are not rejected by the FedNow Service unless the message is rejected for failing either technical or business validations.

For example, as depicted below, a payment sent at 7:00:55 p.m. ET on June 1 and accepted/settled at 7:01:00 p.m. ET would have a cycle day of June 2, because the cycle day rollover was 7:00:59 p.m. ET. The FedNow Service assigns the applicable cycle day to the transaction and includes it in the advice of credit message

20 Will be referred to as cycle day throughout the Operating Procedures.

<!-- page 15 -->

(pacs.002/pacs.009) and notifications (camt.054). Participants should always reference the cycle day rather than the calendar date to align with FedNow Service accounting and reporting.

* All times specified above are based on a typical day, but subject to change if processing times for the Fedwire Funds Service are extended.

#### **FedNow Service Reporting During Cycle Day Rollover**

Participants or their Service Providers who have been granted permission by their Participant(s) may request account balances and FedNow Service activity totals at any time. When the cycle day rolls to a new cycle day at approximately 7:00:59 p.m. ET, a provisional balance for the account balance report may be provided until approximately 9:00 p.m. ET. On non-standard business days, such as weekends and holidays, the provisional balance remains until the next standard business day.<sup>21</sup>

#### **Daylight Saving Time**

The FedNow Service adheres to daylight saving time, impacting the timing of cycle day rollover and related end-of-day reporting activities, when applicable. The time stamps used in the various messages originated by the FedNow Service always contain the offset from UTC, making it easier for Participants to properly identify the time stamp.

> 21 See the Reporting and Reconciliation section for additional details.

<!-- page 16 -->

## c. Process of Cycle Day Rollover

The final column includes potential corrective actions the Participant’s system can take to resolve an issue.

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions**<br>**Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**FedNow**<br>**Service**|<br>Sends FedNow Service Broadcast<br>Message (admi.004) with the Service<br>Event Code**ROLL**to all Connection<br>Parties to inform them of the cycle day<br>closure and rollover.|Connection Parties<br>receive the<br>broadcast message<br>(admi.004) and<br>provide to<br>Participants as<br>needed.|Connection Party<br>does not receive<br>broadcast<br>message.|•<br>Check cycle day in sent or received messages<br>(Interbank Settlement Date element)|
||<br>Deliver daily FedNow Service end-of-day<br>Account Activity Reports, typically between<br>7 p.m. ET and 9 p.m. ET, dependent on<br>report,<sup>22</sup>to Participants that have enabled<br>these reports.|<br>FedNow Service<br>Reports are<br>delivered to<br>Participants.|<br>Participant does<br>not receive enabled<br>reports.|<br> <br>•<br>Validate that the Participant’s profile is set up to<br>receive end-of-day reports from the FedNow<br>Service<br>•<br>Check broadcast messages to determine if the<br>cycle day was extended. If so, this may delay the<br>availability of end-of-day reports.<br>•<br>After end-of-day processing is complete,<br>Participants can download the reports via the<br>FedNow interface or request them for each<br>enabled RTN via report request(camt.060).|

22 See Reports and Reconciliation section for additional details.

<!-- page 17 -->

# **7. Message Signing**

- **a. Overview**

- **b. Managing Participant Key Pairs**

- **c. FedNow Service Key Pairs**

## a. Overview

The FedNow Service requires that all messages, sent via Message Queueing (MQ) or Application Programming Interface (API), exchanged with the FedNow Service are cryptographically signed, except for the Participant Broadcast Ping (admi.004) message and API Ping.<sup>23</sup> Additional information on messaging signing, including message format and rules, can be found in the FedNow Service Technical Specifications, including the REST API Technical Documentation, available on the FedNow DevRel resource.<sup>24</sup>

b. Managing Participant Key Pairs

Message signing uses key pairs, a combination of public and private keys, to provide a layer of security controls to help verify the integrity and authenticity of messages sent and received through the FedNow Service. Key pairs are created locally and exchanged via the FedNow interface or by Message Queuing (MQ). Key pairs are owned by the Connection Party associated with the Authorized Connection Profile. The key pairs must follow the Technical Specifications, available on the FedNow DevRel resource, defined by the FedNow Service. All messages must be signed with the Sender’s private key and validated by the Receiver using the public key of the Sender. If the message is not signed, signed with an expired key or signed with a key not recognized by the FedNow Service, the message is rejected (admi.002) with the applicable error code.<sup>25</sup>

All dates related to key pairs, expiration and activation are based on calendar date.

#### **Establishing a New Key Pair**

There are two separate processes for establishing a new key pair. If the key pair owner is establishing the first key pair or a new key pair after all key pairs have expired, the key pair must be established via the FedNow interface.<sup>26</sup> The initial key pair, defined by the first key loaded onto the FedNow Service or established when there are no active keys, is validated by the Support Center and a subscriber that holds a supervisor, manager or technical role within the FedNow interface via a phone call.

If the key pair owner has at least one active key pair established, the key pair owner must add new key pairs via MQ Messaging.<sup>27</sup> The FedNow Service validates the new key pair and store validated public keys for message verification. The FedNow Service then returns a success or failure notification to the Sender within seconds.

#### **Revoking Keys**

Key pair owners may revoke their keys at any point before the expiration date via the FedNow interface<sup>28</sup> or MQ Messaging. If key pair owners are revoking due to a suspected or confirmed compromise of a key, they should do so immediately and notify the Support Center

23 See the Participant Broadcast section for additional details.

> 24 For additional information about the FedNow DevRel resource, see the FedNow Service Customer Testing Environment and Program Guide.

25 See the Error and Warning Codes and Descriptions section for additional details.

26 See FedNow interface How-To Guide for additional details.

27 See the FedNow Service Technical Specifications, available on the FedNow DevRel resource, for additional details.

28 See FedNow interface How-To Guide for additional details.

<!-- page 18 -->

To revoke a key pair via MQ Messaging, the owner should follow the same process as establishing a new key pair when at least one active key pair exists and include _Revoke/Compromise_ as the action.<sup>29</sup> If only one key pair exists, the key pair must be revoked via the FedNow interface.

#### **Active Key Management**

Participants may establish as many key pairs as desired. Key pair owners should always have more than one active key pair, eliminating the risk that all keys expire. An industry best practice is to have multiple active key pairs, each with a unique expiration date.

Connection Parties can use the same key for all RTNs or have different sets of keys for each RTN (Target RTN). The Federal Reserve Banks will contact the key pair owner if another owner tries to establish the same key pair. In this case, it is recommended that the owner of the existing key pair revoke its key immediately.

The FedNow interface displays all the key pair owner’s active keys and the previous six months of revoked or expired keys.

#### **Key Expiration**

Key pairs established via the FedNow interface automatically expire 364 days after established unless their owner designates an earlier expiration date upon creation. Key pairs established via MQ messaging require an expiration date be included, up to 364 days. Key pair owners can see their active keys and expiration dates in the FedNow interface. Key pair owners are responsible for ensuring there is always at least one active key, and that all keys do not expire. Key pair owners do not need to take action to ensure keys expire on the designated date. Key pair owners do not receive a reminder message before expiration. After the expiration date, a message signed with the expired key is rejected with the applicable error code.

#### **Private Key Storage**

Key pair owners only exchange public keys with the FedNow Service and must keep their private keys secure. Key pair owners need to maintain the confidentiality of private keys, consistent with the Federal Reserve Banks’ Operating Circular No. 5 and any other agreement with the Federal Reserve Banks that imposes confidentiality or information security obligations on a Participant. This includes, but is not limited to, abiding by the Participant’s internal information security requirements. At a minimum, key pair owners are required to take all commercially reasonable steps to protect the information. The private key should never be shared outside the organization.

#### **FedNow Service Production Versus Test Environment**

Participants are required to sign all messages, except the Participant Broadcast Ping (admi.004) message and Ping (API), in both the production and the test environment. Key pair requirements are the same in both environments. However, the same key pair cannot be used in both the test environment and the production environment. The management and processes of key pairs also are the same in both environments, including establishment, revoking and managing active keys, as well as private key storage. If a key pair that is used for the production or test environment is compromised, the Participant should revoke it and notify the Support Center.

## c. FedNow Service Key Pairs

#### **FedNow Service Keys**

The FedNow Service has multiple key pairs active at a given time and each has a 364-day expiration. Participants are required to maintain a list of all active FedNow Service public keys. The FedNow Service keys are not specific to Participants. Participants must initially use the FedNow interface to obtain the FedNow Service public key to properly authenticate messages received from the FedNow Service. After the Participants have the initial list, they can use the FedNow interface or MQ Messaging to maintain the list. The FedNow Service sends a FedNow Broadcast message (admi.004) with the code FNKY when it establishes a new FedNow Service public key. When Participants receive the FedNow Broadcast message informing of a new key, they should check if any FedNow Service

> 29 See the Technical Specifications, available on the FedNow DevRel resource, for additional details.

<!-- page 19 -->

public keys have expired or were revoked and to adjust your system accordingly. If the FedNow Service revokes all FedNow Service public keys at once, Participants must retrieve the new FedNow public keys via the FedNow interface.

The FedNow interface displays all active FedNow Service public keys. The FedNow Service typically uses the oldest key pair when signing messages. When the expiration date nears, the FedNow Service switches to the next oldest key.

- FedNow Service key components include the key, key name and the key ID. The FedNow Service key name is the same value as the FedNow Service key ID.

#### **Messages Signed by the FedNow Service**

All messages originated by the FedNow Service are signed with the FedNow Service’s active, internal private keys and must be validated by the Receiver FI using the corresponding public key. At any time, if Participants suspect a message received is unsigned or is signed with an invalid key, the Participant must follow the below steps related to rejecting and reporting the message.

When a Participant receives messages from the FedNow Service, it must:

- a. Ensure the key ID matches a key in its list of active FedNow Service public keys. b. Validate the signature using the FedNow Service public key before acting on the message.

Both steps above must be completed before the Receiver FI processes the message. If either of these steps fail, then the Participant should:

- a. Ensure the FedNow Service public keys list is up to date with FedNow Service public keys.

- b. Respond to the message with Message Reject (admi.002), indicating the received message was rejected.<sup>30</sup>

- c. Call the Support Center with notification that it received messages unsigned or signed with expired keys or signed with unrecognized key pair from the FedNow Service.

The FedNow Service does not respond to or process admi.002 messages sent from Participants. If a Participant needs to send a Message Reject (admi.002) to the FedNow Service, they must call the Support Center.

> 30 See details on the error codes to use in the Error and Warning Codes and Descriptions section.

<!-- page 20 -->

# **8. FedNow Service Profiles Overview**

The FedNow Service profile requirements are based on a Participant’s or Service Provider’s role. A financial institution can play one or a combination of the following roles in the FedNow Service:

- a. FedNow Participant: Has a FedNow Participant Profile to receive and/or send and receive (instant payments, Liquidity Management Transfers, reports, etc.) and has established accounting information for payment settlement, either via a Master Account or Correspondent.

- b. Service Provider: Acts as an agent of a FedNow Participant authorized by that Participant to do one or more of the following:

   - Initiate, transmit or receive messages on behalf of the Participant;

   - Operate or otherwise manage the Electronic Connection used to send or receive messages on behalf of the Participant; or

- Obtain information, select the security procedure, profile settings or processing options on behalf of the Participant.

- c. Correspondent: Maintains a Master Account with a Federal Reserve Bank and has agreed to maintain a Settlement Account for another FedNow Participant.

An organization that is not a financial institution can be a Service Provider in the FedNow Service. To the extent a FedNow Participant uses Service Provider(s), requirements in these Operating Procedures otherwise applicable to FedNow Participants also apply to the Service Provider when it performs functions as an agent on behalf of a FedNow Participant.

#### **Participant Using Multiple Service Providers (for the same RTN)**

Participants have the option to utilize one or more Service Providers to support the functions listed above. If a Participant uses multiple Service Providers to support the same RTN (i.e., the Participant Profile is connected to the FedNow Service via multiple Connection Parties owned by different Service Providers), the Participant must consider the following:

- Service Providers that are granted permission to access the FedNow interface<sup>31</sup> for a Participant can view the other Service Provider’s Connection Party Name, ID and permissions assigned by the Participant. Additionally, they can view some message details via the Adhoc Query Tool for all activity for the Participant, regardless of which Service Provider processed the messages.

- Service Providers that are granted permission to receive reports (via FedNow interface and ISO messaging) for the Participant receive reports containing all activity for the Participant, regardless of which Service Provider processed the messages.

#### **FedNow Service Profile Types**

The FedNow Service offers two profile types: a Participant Profile and an Authorized Connection Profile (ACP). One or both are required by all Participants and Service Providers, except for Correspondents that only settle for respondents and choose not to have a Participant Profile.

A Participant Profile is required for each RTN that a financial institution uses to receive and/or send and receive payments and messaging through the FedNow Service, regardless of whether it connects to the FedNow Service directly or via Service Provider(s). Each Participant Profile is associated with a single RTN, and institutions can have multiple RTNs/Profiles enabled on the FedNow Service. The Participant Profile defines the settings and features in the FedNow Service that are enabled for each RTN. A Participant Profile contains participation type(s), components of participation type(s), settings and permissions for a Connection Party.

31 FedNow interface options for general account management are no access, View or Edit access.

<!-- page 21 -->

All financial institutions are required to have subscribers with access to the FedNow interface and/or enable their Service Providers to have access to the FedNow interface to update components of participation type(s) and settings, as needed.

Correspondents are required to have a FedNow Participant Profile if the Correspondent wants the ability to set net send limits<sup>32</sup> on their direct respondents’ activity, or to send or receive messages, including receiving account debit/credit notifications and reporting via ISO 20022 messaging from the FedNow Service. If a Correspondent does not wish to set net send limits, receive messages (including reports) from the FedNow Service or gain access to the FedNow interface, they do not need a Participant Profile.

The Authorized Connection Profile defines FedNow Service connectivity settings used to access the FedNow interface and send or receive messaging via the FedNow Service, on behalf of one or multiple Participants (RTNs). All Participants are required to own an Authorized Connection Profile or to be connected to one via Service Provider(s). The Connection Party provides the Authorized Connection Profile a central MQ connection setup, and if desired, central API setup. Each Participant Profile maps to a Connection Party, owned by an Authorized Connection Profile, allowing messages to flow to and from the FedNow Service, based on the Connection Party Permissions<sup>33</sup> enabled by the Participant Profile.

FedNow Service profiles have multiple components that are configured based on the Participant’s and, if applicable, the Service Provider’s preferences and usage of the FedNow Service. A Participant Profile is established at the RTN level, and an Authorized Connection Profile is established at the RTN or Electronic Transaction Identifier (ETI) level. The profiles are mapped to each other via a Connection Party, as shown in Figure A.

> 32 See the Correspondent Net Send Limit section for additional details.

- 33 See the Connection Party permissions section below.

<!-- page 22 -->

### **Figure A**

##### Profile requirements are based on the organization’s type, role and connection setup. The following table shows some common combinations of Participant type

and connection setups, with the applicable profile requirements.<sup>34</sup>

|**Organization Type**|**Acting as a …**|**Connection Setup Options**|**Profile Requirements for the Organization Type**|
|---|---|---|---|
|**Financial Institution**|<br>Financial Institution|<br> <br>**Direct**– FI connects directly to the FedNow Service.|<br> <br>• Participant Profile<br>• Authorized Connection Profile|
|||<br>**Service Provider**– FI connects to the FedNow Service<br>via one or more Service Providers.|<br>Participant Profile|
|||<br> <br>**Direct and Service Provider**– FI connects directly to the<br>FedNow Service and via one or more Service Providers.|<br> <br>• Participant Profile<br>• Authorized Connection Profile|
|<br>**Financial Institution**|<br>Correspondent|<br> <br>**Direct**– Correspondent connects directly to the FedNow<br>Service.|<br> <br>• Participant Profile<br>• Authorized Connection Profile|

34 This list is not exhaustive.

<!-- page 23 -->

|||<br> <br>**Service Provider**– Correspondent connects to the<br>FedNow Service via a Service Provider.|<br>• Participant Profile|
|---|---|---|---|
|||<br> <br>**Direct and Service Provider**– Correspondent connects<br>directly to the FedNow Service and via a Service<br>Provider.|<br>• Participant Profile<br>• Authorized Connection Profile|
|||<br>**No connection**– Correspondent is not connected to the<br>FedNow Service, nor does it have a FedNow Profile. Will<br>not be able to receive any messages or reports directly<br>from the FedNow Service.|<br>No profile necessary|
|<br>**Financial Institution**|<br>Service Provider|<br>**Direct**– Service Provider connects directly to the<br>FedNow Service on behalf of one or more FedNow<br>Participants.|<br>Authorized Connection Profile|
|**Service Provider**|<br>Service Provider|<br> <br>**Direct**– Service Provider connects directly to the<br>FedNow Service on behalf of one or more FedNow<br>Participants.|<br>Authorized Connection Profile|

<!-- page 24 -->

# **8.1. FedNow Participant Profiles**

- **a. Parts of Participant Profile**

- **b. Participant Profile Status**

## a. Parts of Participant Profile

#### **1. Participation Type**

- **Applicable to:** All Participant Profiles

- **Configured by** : Federal Reserve Banks, based on a request from the Participant or Service Provider. Components configured by the Federal Reserve Banks must be confirmed by Participants.

- **Viewable in:** FedNow interface

The participation type defines the type of service(s) the Participant uses within the FedNow Service. The three categories of participation include: Customer Credit Transfer, Liquidity Management Transfer and Settlement Only. FIs that enable Customer Credit Transfer are automatically opted in to LMT and have the option to opt out if needed. For Participants using a Correspondent, the Correspondent can independently determine whether individual respondents will be allowed to send or receive LMT messages.<sup>35</sup>

The participation types within the categories and related details are shown in the following table.

|<br>**Participation Types**|<br>**Details**|**Configurable Components of Participation Type**|
|---|---|---|
|<br> <br>**Customer Credit Transfer**<br>Receive Only|• Participant must be able to receive Customer Credit<br>Transfer messages (pacs.008)<br>• Participant can send and receive payment returns<br>(pacs.004)<br>• Participants can send RFP (pain.013)|<br>• Reserved Receiver FI Response Time<br>• Receive Account Debit/Credit Notifications|
|<br>  <br>**Customer Credit Transfer**<br>Send and Receive|• Participant must be able to send and receive Customer<br>Credit Transfer messages (pacs.008)<br>• Participant must be able to send and receive payment<br>returns (pacs.004)<br>• Participants can send RFP (pain.013)|<br>• Maximum transaction value limit – Customer Credit<br>Transfers<br>• Reserved Receiver FI Response Time<br>• Receive Account Debit/Credit Notifications|
|<br>**Customer Credit Transfer**<br>Send, Receive and Receive<br>Request for Payment (RFP)|• Participant must be able to send and receive Customer<br>Credit Transfer messages (pacs.008)<br>• Participant must be able to send and receive payment<br>returns (pacs.004)<br>• Participants must be able receive RFP (pain.013), present<br>RFPs to end customers, respond with RFP Response<br>(pain.014)<br>• Participants can send RFP (pain.013)|• Maximum transaction value limit – Customer Credit<br>Transfers (must be reasonable relative to anticipated need<br>for RFP responses)<br>• Reserved Receiver FI Response Time<br>• Receive Account Debit/Credit Notifications|

> 35 See Profile Considerations section for additional details.

<!-- page 25 -->

|<br> <br>**Liquidity Management Transfer**<br>Receive Only|• Participant must be able to receive LMT messages<br>(pacs.009)|• Receive Account Debit/Credit Notifications|
|---|---|---|
|<br>  <br>**Liquidity Management Transfer**<br>Send and Receive|• Participant must be able to send and receive LMT<br>messages (pacs.009)|<br>• Maximum transaction value limit – LMT<br>• Receive Account Debit/Credit Notifications|
|<br>**Settlement Only**|• Participant (Correspondent) can receive reporting and<br>notifications via ISO 20022 messaging from the FedNow<br>Service|• Receive Account Debit/Credit Notifications|

#### **2. Components of Participation Type**

- **Applicable to:** All Participant Profiles

- **Configured by:** Participants or Service Providers

- **Editable in:** FedNow interface

|**Components of Participation Type**|<br>**Applicable to**|
|---|---|
|<br>**Maximum Transaction Value Limit – Customer Credit Transfer**|Customer Credit Transfer Send and Receive<sup>36</sup><br>Customer Credit Transfer Send, Receive and Receive Request for Payment|
|<br>**Reserved Receiver FI Response Time**|<br>Customer Credit Transfer Receive Only<br>Customer Credit Transfer Send and Receive<br>Customer Credit Transfer Send, Receive and Receive Request for Payment|
|<br>**Maximum Transaction Value Limit– LMT**|<br>Liquidity Management Transfer Send and Receive|
|**Receive Account Debit/Credit Notifications (Correspondent)**|All, if acting as Correspondent|

#### **Maximum Transaction Value Limit – Customer Credit Transfer**

The maximum transaction value limit for a Customer Credit Transfer is a configurable amount for pacs.008 messages that is set by Participants and/or Service Provider(s) on their behalf and applies to pacs.008 messages for the sending institution (i.e., instructing agent). The limit applies to all customer credit transfers

originating from the Participant Profile’s RTN. This field is disabled if Customer Credit Transfer Receive Only is selected.

- The FedNow Service uses a default value for the maximum transaction value, which is set lower than the network limit for Customer Credit Transfers.<sup>37</sup> The

- Participant can adjust the transaction limit by selecting Other Amount and entering the desired value. The value in U.S. dollars must be:

   - Equal to or less than the network dollar limit for Customer Credit Transfers

   - A whole number

   - A numeric value

   - A positive value

36 The maximum transaction limit is only applied when sending a Customer Credit Transfer

37 See the Network Limits section for additional details.

<!-- page 26 -->

#### **Reserved Receiver FI Response Time**

The FedNow Service uses a payment timeout clock to provide Participants and Service Providers with a predictable time frame to expect payment settlement or rejection.<sup>38</sup> To provide the Receiver FI with a minimum amount of time to indicate whether it intends to accept or reject an instant payment (pacs.008 or pacs.004), the FedNow Service allows the Participant and/or Service Provider to configure a response time frame up to a maximum of five seconds. They can set the response time to any value between one and five seconds based on their ability to process and respond within the selected time. Before sending an instant payment to the Receiver FI, the FedNow Service verifies the remaining time meets or exceeds the Receiver FI’s reserved time. Setting a lower number reduces the receiving institution’s reserved time, but also reduces the chance of a payment timeout rejection before the FI receives or can act on the payment message.

The Receiver FI must be prepared to respond within the indicated reserved response time, although it may have additional time to respond depending on the status of the payment timeout clock when the message is received. The FedNow Service rejects the message if the timeout clock expires before the Receiver FI responds.

The reserved response time does not apply to Liquidity Management Transfers (pacs.009) because the Receiver FI does not provide a response in the message flow.

#### **Maximum Transaction Value Limit – Liquidity Management Transfer**

The maximum transaction value limit for Liquidity Management Transfers is a configurable amount for pacs.009 messages that is set by Liquidity Management Transfer – Send and Receive Participants and applies to pacs.009 messages for the sending institution (i.e., instructing agent). The limit applies to all LMTs originating from the Participant Profile’s RTN. The field is disabled if Liquidity Management Transfer Receive Only is selected.

The FedNow Service sets the default network limit at the maximum transaction value.<sup>39</sup> The Participant and/or Service Provider(s) on their behalf can decrease the transaction limit by selecting Other Amount and entering the desired value. The value in U.S. dollars must be:

- Equal to or less than the network dollar limit for a Liquidity Management Transfer

- A whole number

- A numeric value

- A positive value

- Greater than or equal to $1.00

#### **Account Debit/Credit Notifications**

Any Participant that is a Correspondent of a FedNow Participant may enable real time notification of respondents’ FedNow debits/credits to its account. By default, the notification is disabled. A Correspondent can enable these account debit/credit notifications (camt.054) in its Participant Profile. The setting can be enabled within the Settlement Only Participation Type or under Settings for Participants with Customer Credit Transfer and/or Liquidity Management Transfer Participation Types.<sup>40</sup>

#### **3. Settings**

38 See the Value Messages section for additional details on the payment timeout clock.

39 See the Network Limits section for additional details.

40 See the FedNow interface How-To Guide for additional details.

<!-- page 27 -->

|<br>**Settings**|<br>**Applicable to**|<br>**Configured by**|**Viewable or Editable**|
|---|---|---|---|
||||(in the FedNow interface)|
|<br>**Daily Reports**|<br>All Participant Profiles|<br>Participant and/or Service Provider|<br>Editable|

#### **Daily Reports**<sup>**41**</sup>

The Daily Reports setting refers to automatic distribution of an Account Activity Totals Report and Account Activity Details Report at the end of each day after the FedNow Service cycle day rollover. The FedNow Service sends these reports to enabled Participants via the camt.052 message. By default, the Account Activity Totals Report is enabled, and the Account Activity Details Report is not enabled. The Participant and/or Service Provider(s) on their behalf may adjust these settings to meet their needs and those of each eligible RTN.

Settlement Only Correspondents use the Daily Reports setting for end-of-day distribution of Correspondent reports, as well. The Account Activity Totals Report is a combined report, listing summaries for each respondent RTN enabled on the service. The details report is provided for each respondent RTN and contains fewer details than the standard reports for Participants. By default, the Account Activity Totals Report is enabled, and the Account Activity Details Report is not enabled. The Participant and/or Service Provider(s) on their behalf may adjust these settings to meet their needs and those of each eligible RTN.

#### **4. Risk Mitigation**

|**Risk Mitigation**|<br>**Applicable to**|<br>**Configured by**|**Viewable or Editable**<br>(in the FedNow interface)|
|---|---|---|---|
|**Participant Negative List**|<br> <br>•<br>Customer Credit Transfer Receive<br>Only<br>•<br>Customer Credit Transfer Send<br>and Receive<br>•<br>Customer Credit Transfer Send,<br>Receive and Receive Request for<br>Payment|<br>Participant or Service Provider,<br>after being setup by the Federal Reserve<br>Banks|<br>Editable|
|**Correspondent Net Send Limit**|All, if acting as Correspondent|<br>Correspondent and/or Service Provider|<br>Editable|
|**Account Activity Thresholds**|•<br>Customer Credit Transfer Send<br>and Receive<br>•<br>Customer Credit Transfer Send,<br>Receive and Receive Request for<br>Payment|<br>Participant or Service Provider,<br>after being setup by the Federal Reserve<br>Banks.<br>Note the Federal Reserve Banks automatically<br>populate default cumulative value criteria<sup>42</sup>|Editable|

41 See the Reporting and Reconciliation section for additional details.

> 42 See the Fraud Mitigation Tools - Account Activity Thresholds section for additional details.

<!-- page 28 -->

#### **Participant Negative List**

To help mitigate fraud, the FedNow Service offers Participants the option to establish a negative list<sup>43</sup> to reject transactions either coming from or going to specific accounts based on a Participant negative list. RTNs with a credit transfer participation type are enabled to use the negative list at the time of onboarding through the selection of an administrative RTN and creation of a managed RTN group.<sup>44</sup>

#### **Correspondent Net Send Limit**

To help mitigate risk, the FedNow Service offers Correspondents the option to set a net send limit on their direct respondent(s).<sup>45</sup>

#### **Account Activity Thresholds**

To help mitigate fraud, the FedNow Service automatically populates default cumulative value criteria for send-enabled Participants. The FedNow Service rejects credit transfers (pacs.008) based on the configured criteria values.<sup>46</sup> An appropriately credentialed subscriber may make changes to these thresholds at any time.

#### **5. Connection Party Permissions**

- **Applicable to:** All Mappings Between Participant Profiles and Connection Parties

- **Configured by:** Federal Reserve Banks, based on request from Participant or Service Provider. Components configured by the Federal Reserve Banks must be confirmed by Participants.

- **Viewable in** : FedNow interface

Permissions provide the ability to send and receive message types and/or provide the access level to the FedNow interface. Permissions are configured by the Federal Reserve Banks for every Connection Party that is mapped to the Participant Profile. If the Participant Profile has only one Connection Party mapped to it, then it is enabled for all relevant permissions. A Participant Profile with multiple Connection Parties using multiple Authorized Connection Profiles can grant permissions to specific Connection Parties. Only permissions that are relevant based on the enabled participation type(s) are configurable. For example, if the participation type is Liquidity Management Transfer Send and Receive, the ability to send and receive Customer Credit Transfer and Payment Return are not applicable.

Considerations for a Participant with multiple connection parties:

   - Only one Connection Party is permissioned for _Receiving Credit Transfer and Payment Return Message_ and _Nonvalue Message Receiving._ However, when the Receiving FI has multiple Connection Parties, the FedNow Service attempts to send certain nonvalue messages to the Connection Party related to the message flow which may be different than the Connection Party permissioned for _Receiving Credit Transfer and Payment Return_ and _Nonvalue Message Receiving_ . See table in the _Queue_ section below for more information.

   - • Only one Connection Party is permissioned for _Receiving LMT Messages._

   - Only two Connection Parties are permissioned for _Receiving Correspondent Debit/Credit Notification._

   - A Connection Party that is permissioned to receive EOD reporting receives reports containing **<u>all</u>** activity for the Participant, regardless of which Connection Party processed the messages.

   - • A Connection Party that is permissioned to access the FedNow interface via General Account Management permissions for a Participant can view some message details via the Adhoc Query Tool for **<u>all</u>** activity for the Participant, regardless of which Connection Party processed the messages.

- 43 See the Fraud Mitigation Tools - Participant Negative List section for additional details.

- 44 See the FedNow interface How-To Guide for additional details.

- 45 See the Correspondent Net Send Limit section for additional details.

46 See the Fraud Mitigation Tools - Account Activity Thresholds section for additional details.

© 2022-2025 Federal Reserve Banks. Materials are not to be used or shared without consent.

<!-- page 29 -->

- A Connection Party with _General Account Management – Edit_ permission can submit requests for changes to profiles that are configured by the Federal Reserve Banks. A Connection Party with _General Account Management – View_ cannot make these requests.

##### The Connection Party permissions are as follows:

|**Permissions**|**Description**|**Credit**<br>**Transfer**|**LMT**|**Settlement**<br>**Only**|
|---|---|---|---|---|
|<br>Credit Transfer and Payment Return Message<br>Origination|<br>Send pacs.008 and pacs.004 messages|**X**|||
|<br>Credit Transfer and Payment Return Message<br>Receiving|<br> <br>Receive pacs.008, pacs.004 and related pacs.002 messages|**X**|||
|<br>LMT Message Origination|Send pacs.009 messages||**X**||
|<br>LMT Message Receiving|Receive pacs.009 related pacs.002 messages||**X**||
|Nonvalue Message Origination|Send camt.056, camt.029, pain.013, pain.014, pacs.028, camt.055,<br>camt.026, camt.028 and admi.007|**X**|**X**||
|Nonvalue Message Receiving<sup>47</sup>|Receive camt.056, camt.029, pain.013, pain.014, pacs.028, camt.055,<br>camt.026, camt.028 and admi.007|**X**|**X**||
|<br>Account Balance Report Request Origination|Send camt.060 (ABAR)and receive camt.052; and/or<br>Send FedNow Account Balance API request and receive response|**X**|**X**|**X**|
|<br>Activity Reports Request Origination|<br> <br>Send camt.060 (AATR, AADR, IATR, CATR, CADR, CITR)<br>Receive camt.052|**X**|**X**|**X**|
|Report EOD Receiving|Receive the Activity Reports automatically at the end of the day<br>(dependent on daily reports setting)|**X**|**X**|**X**|
|<br>Administrative Origination|Send admi.004 (Participant broadcast)|**X**|**X**|**X**|
|<br>Administrative Receiving|Receive admi.004 and admi.011|**X**|**X**|**X**|
|General Account Management – Edit|Edit applicable setting in the FedNow interface.<br>Request changes to profile that are configured by the Federal Reserve<br>Banks.|**X**|**X**|**X**|
|General Account Management – View|View access to the FedNow interface|**X**|**X**|**X**|
|Correspondent Debit/Credit Notification<br>Receiving|Receive camt.054|**X**|**X**|**X**|
|Correspondent Net Send Limit – Edit|Create and edit net send limit for respondent activity|**X**|**X**|**X**|
|Negative List – Edit|Create and edit a negative list for blockingexternal activity|**X**|||
|Account Activity Thresholds – Edit|Create and edit criteria for restricting account-level credit transfer<br>activity|**X**|||

> 47 If multiple Connection Parties, specific nonvalue messages are not sent to the Connection Party with _Credit Transfer, Payment Return and Nonvalue Message Receiving_ permission. See table in the Queue section below for more information.

© 2022-2025 Federal Reserve Banks. Materials are not to be used or shared without consent.

<!-- page 30 -->

If the _General Account Management_ – _Edit_ or the _General Account Management – View_ permissions are **not** granted, the Connection Party will have no access to

the FedNow interface. _Correspondent Net Send Limit_ – _Edit, Negative List – Edit and Account Activity Thresholds - Edit_ allow a Connection Party to edit these

functions, regardless of the _General Account Management_ access level (Edit or View). There is no view access option for these functions.

## b. Participant Profile Status

- **Applicable to** : All Participant Profiles

- **Configured by** : Federal Reserve Banks, determined by Participant or Federal Reserve Bank (dependent on situation)

- **Viewable in** : FedNow interface

Participant Profiles have different statuses that determine if the Participant can operate in the FedNow Service, send/receive messages or access

the FedNow interface. All Participant Profile status changes are managed by the Federal Reserve Banks.

Customer Credit Transfer Send and Receive or Receive only Participants are also required to sign on/off the FedNow Service<sup>48</sup> .

|**Status**|**Description of Participant Status**|
|---|---|
|Inactive|<br>• A status for a Participant Profile that is initially created<br>• The Participant<sup>49</sup>and Federal Reserve Bank can update the profile via the FedNow interface while in inactive status<br>• Messages cannot be sent and/or received<br>• Status remains inactive until the profile setup is complete and effective date<sup>50</sup>is set|
|Pending Activation|• A status for a Participant Profile that has an effective activation date set<br>• The Participant<sup>51</sup>and Federal Reserve Bank can update the profile via the FedNow interface while in pending activation status<br>• Messages cannot be sent and/or received<br>• Status remains as pending activation until the FedNow Service cycle day rollover to the indicated effective date, typically 7:01 p.m.<br>ET|
|Active|• A status for a Participant Profile once the effective cycle day has commenced<br>• The Participant<sup>52</sup>and Federal Reserve Bank can update the profile via the FedNow interface while in active status<br>• Messages can be sent and/or received<br>• Participants that are Customer Credit Transfer Send and Receive or Receive Onlymust also sign onto the FedNow Service<sup>53</sup>|
|Pending Deactivation|• A status for a Participant Profile that has a deactivation date set<br>• The Participant<sup>54</sup>and Federal Reserve Bank can update the profile via the FedNow interface while in pending deactivation status<br>• Messages can be sent and/or received<br>• Status remains as pending deactivation until the FedNow Service funds transfer day rollover to the indicated deactivate date,<br>typicallyat 7:01p.m. ET|

- 48 See Participant Broadcast for additional details.

- 49 User’s ability to update profiles is controlled by subscriber-level access and permissions.

50 Effective date is decided by the Participant.

51 User’s ability to update profiles is controlled by subscriber-level access and permissions.

- 52 User’s ability to update profiles is controlled by subscriber-level access and permissions.

53 See the Participant Broadcast section for additional details about signing on.

- 54 User’s ability to update profiles is controlled by subscriber-level access and permissions.

<!-- page 31 -->

|Deactivated|• A deactivated status when the existing Participant Profile (RTN) is no longer in use for the FedNow Service and occurs when the<br>effective cycle day has commenced<br>• Messages cannot be sent and/or received<br>• Participant is unable to access the FedNow interface<br>• Participants that are Customer Credit Transfer Send and Receive or Receive Only will be signed off the FedNow Service<sup>55</sup><br>• Participant Profile can onlybe reactivated by goingthrough the onboarding process|
|---|---|
|Suspended|• A status that restricts<sup>56</sup>a Participant’s access to the FedNow Service for any reason<br>• Messages cannot be sent and/or received<br>• Participant is unable to access the FedNow interface<br>• Participants that are Customer Credit Transfer Send and Receive or Receive Only are signed off the FedNow Service<sup>57</sup><br>`o`<br>Once the suspension is lifted, the Participant Profiles need to sign back onto the FedNow Service to receive instant<br>payments|

> 55 See the Participant Broadcast section for additional details about signing on.

56 The Federal Reserve Banks maintain the right to terminate or restrict a Participant’s access to the FedNow Service for any reason.

- 57 See the Participant Broadcast section for additional details about signing on.

<!-- page 32 -->

# **8.2. Authorized Connection Profile**

- **a. Overview**

- **b. Parts of Authorized Connection Profile**

- **c. Authorized Connection Profile Status**

## a. Overview

The Authorized Connection Profile defines FedNow Service connectivity settings used to access the FedNow interface and send or receive messaging via the FedNow Service, on behalf of one or multiple Participants (RTNs). All Participants are required to own an Authorized Connection Profile or to be connected to one via Service Provider(s). The FedNow Service supports two methods of data exchange with Participants: Message Queueing (MQ) and Application Programming Interface (API).

#### **Message Queueing (MQ)**

MQ is the primary model for data exchange with the FedNow Service and other Participants. It is required for receiving and sending ISO Messages to and from the FedNow Service. To utilize MQ, Participants and Service Providers must have FedLine Advantage or FedLine Direct<sup>®</sup> with an Authorized Connection Profile, Connection Party, Connection Point and Queues (relationship depicted in Figure D below). All Participant Profiles must be connected to at least one Authorized

Connection Profile that supports MQ messaging. Additional details in the section below on each of these components.

#### **Figure D**

#### **Application Programming Interface (API)**

APIs are an optional model for data exchange with the FedNow Service. An API client is required for sending API requests and receiving a response from the FedNow Service. To utilize APIs, Participants and Service Providers must have FedLine Advantage or FedLine Direct with an Authorized Connection Profile, Connection Party, Connection Point and an API endpoint. APIs allow Participants and Service Providers to programmatically update or receive data via the FedNow

<!-- page 33 -->

Service with a seamless request and response. The message types supported by APIs are not inclusive of all messages needed to operate on the FedNow Service.<sup>58</sup>

## b. Parts of Authorized Connection Profile

#### **1. Connection Party**

- **Applicable to** : All Authorized Connection Profiles

- **Configured by** : Federal Reserve Banks, based on request from Participant or Service Provider. Components configured by the Federal Reserve Banks must be confirmed by Participants or Service Providers.

- **Viewable in** : FedNow interface

Each Authorized Connection Profile has a Connection Party that maps to one or more Participant Profiles. The Connection Party provides the Authorized Connection Profile a central connection for MQ setup, API setup and FedNow interface access. Each Participant Profile maps to a Connection Party, owned by an Authorized Connection Profile, allowing messages to flow to and from the FedNow Service, based on the Connection Party Permissions<sup>59</sup> enabled by the Participant Profile. The Connection Party is used to maintain all connection information, including queue names and message categories for MQ messaging and the API endpoint ID.

The Connection Party ID defaults to the RTN or ETI of the Participant or Service Provider. If the Connection Party ID needs to be changed, contact the Support Center. The Connection Party ID is used to identify the Authorized Connection Profile in either the To or From elements of the Business Application Header (bah.001) for every ISO 20022 message exchanged with the service, which depends on whether the Participant sends or receives the message, respectively.

There is a one-to-one relationship between an Authorized Connection Profile and a Connection Party.

#### **2. Connection Point**

- **Applicable to:** All Authorized Connection Profiles for MQ messaging and APIs.

- **Configured by:** Federal Reserve Banks, based on request from Participant or Service Provider. Components configured by the Federal Reserve Banks must be confirmed by Participants or Service Providers.

- **Viewable in:** FedNow interface

A Connection Point is a grouping of queues (also referred to as endpoints) maintained by a Connection Party that enables it to communicate with the FedNow Service. A Connection Party that operates independent data centers may use Connection Points to map queues to a specific data center, enabling data center affinity. A Connection Party with multiple Connection Points can disconnect or connect its Connection Points when conducting maintenance by sending a Participant Broadcast message (admi.004).<sup>60</sup>

The Participant or Service Provider that owns the Connection Party must name the Connection Point (a maximum of 35 alpha-numeric characters) and can name and configure queues that are outgoing from the FedNow Service (including the message categories they receive and applicable RTNs). The queue setup for each of the Connection Points for a single Connection Party is the same. The Connection Point ID is autogenerated by the FedNow Service.

There is a one-to-many relationship between the Connection Party and Connection Point.

> 58 See Operating Procedures section, FedNow Service Messaging – APIs, for the messages supported by API.

- 59 See the Connection Party permissions section below.

60 Participant Broadcast message admi.004 with code FPCD and FPCR. See the Participant Broadcast section for additional details.

<!-- page 34 -->

#### **3. Queues (Endpoints)**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

## c. Authorized Connection Profile Status

- **Applicable to:** All Authorized Connection Profiles

- **Configured by:** Federal Reserve Banks, determined by Participant, Service Provider or Federal Reserve Bank (dependent on situation)

- **Viewable in:** FedNow interface

Authorized Connection Profiles have different statuses that determine if the Participant or Service Provider can operate in the FedNow Service, send/receive

messages or access the FedNow interface. All Authorized Connection Profile status changes are handled by the Federal Reserve Banks.

|**Status**|**Description of Authorized Connection Profile Status**|
|---|---|
|Inactive|<br>• A status for an initial Authorized Connection Profile<br>• The Participant<sup>61</sup>and Federal Reserve Bank can update the Participant Profile via the FedNow interface while in inactive status<br>• Messages cannot be sent and/or received<br>• Status remains inactive until theprofile setupis complete and an effective date<sup>62</sup>is set|
|Pending Activation|• A status for an Authorized Connection Profile that has been assigned an effective activation date<br>• The Participant<sup>63</sup>and Federal Reserve Bank can update the Participant Profile via the FedNow interface while in pending<br>activation status<br>• Messages cannot be sent and/or received<br>• Status remains pending activation until the FedNow Service funds transfer day rollover to the indicated effective date, typically<br>7:01p.m. ET|
|Active|•<br>A status for an Authorized Connection Profile once the effective cycle day has commenced<br>•<br>The Participant<sup>64</sup>and Federal Reserve Bank can update the Participant Profile via the FedNow interface while in active status<br>•<br>Enables the Participant to use the FedNow Service if its Participant Profile is also active<br>•<br>If the Authorized Connection Profile has permissions to receive instant payments, the Authorized Connection Profile must also<br>sign onto the FedNow Service to begin receivinginstantpayments(pacs.008 andpacs.004)|
|Pending Deactivation|•<br>A status for an Authorized Connection Profile that has a deactivation date set<br>•<br>The Participant<sup>65</sup>and Federal Reserve Bank can update the Participant Profile via the FedNow interface while in pending<br>deactivation status<br>•<br>Messages can be sent and/or received<br>•<br>Status remains pending deactivation until the FedNow Service funds transfer day rollover to the indicated deactivation date,<br>typicallyat 7:01p.m. ET|

61 User’s ability to update profiles is controlled by subscriber level-access and permissions.

62 Effective date is decided by the Participant.

63 User’s ability to update profiles is controlled by subscriber-level access and permissions. 64 User’s ability to update profiles is controlled by subscriber-level access and permissions.

65 User’s ability to update profiles is controlled by subscriber-level access and permissions.

<!-- page 35 -->

|Deactivated|• A deactivated status when the existing RTN/ETI is no longer in use for the FedNow Service occurs when the effective cycle day<br>has commenced<br>• Participant Profiles mapped to the Authorized Connection Profile will no longer be able to use the connection<br>• Authorized Connection Profile subscribers cannot access the FedNow interface<br>• When an Authorized Connection Profile is deactivated but it has permission to receive instant payments, the FedNow Service<br>signs off those Participant Profiles<br>• An Authorized Connection Profile can be reactivated onlyby goingthrough the onboarding process|
|---|---|
|Suspended|<br>•<br>A status that restricts<sup>66</sup>a Participant’s access to the FedNow Service for any reason<br>•<br>Messages cannot be sent and/or received using this Authorized Connection Profile<br>•<br>Authorized Connection Profile subscribers cannot access the FedNow interface<br>•<br>When an Authorized Connection Profile is suspended but it has permission to receive instant payments, the FedNow Service<br>signs off those Participant Profiles<br>`o`<br>Once the profile is unsuspended, if the Authorized Connection Profile has permission to receive instant payments, the<br>Participant Profiles will need to sign back onto the FedNow Service to receive instant payments|

- 66 The Federal Reserve Banks maintain the right to terminate or restrict a Participant’s access to the FedNow Service for any reason.

<!-- page 36 -->

# **8.3. How to Configure or Request Profile Changes**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 37 -->

# **8.4. FedNow Profile Considerations (Service Providers and Multiple Profiles)**

- **a. Service Providers and Participants using Service Providers**

- **b. Participants using a Correspondent**

- **c. Participant with One Participant Profile Mapped to Multiple Connection Parties d. Participant with Multiple Participant Profiles**

## a. Service Providers and Participants using Service Providers

A Service Provider and its Participant financial institution (FI) need to coordinate ownership of activities related to profiles and connections. The Service Provider can be responsible for all Participant Profile management activities or play a more limited role.

#### **FedNow Interface Permissions**

The Service Provider(s) and Participant must coordinate how permissions and responsibilities are managed, especially if a Participant is using multiple Service Providers. This includes determining who can edit Participant Profile configurations through the FedNow interface, send and/or receive different message types, and request and receive reports. If the Service Provider has FedNow interface edit access for a Participant Profile, the Service Provider must inform the Participant about changes made in the FedNow interface on behalf of the Participant (e.g., if the maximum transaction value limit was modified), as needed.

Multiple Service Providers may have the ability to edit the FedNow interface for a Participant. It is the responsibility of the Participant and Service Provider(s) to manage the communication about changes made. A Participant that enables<sup>67</sup> a Service Provider(s) to edit the FedNow interface is allowing the Service Provider(s) to update its Participant Profile and request changes that the Federal Reserve Banks configure. If multiple Service Providers have view or edit access to a Participant profile in the FedNow interface, the Service Provider can view the other Service Provider’s Connection Party Name, ID and assigned permissions.

#### **Broadcast Messages and Reports**

The FedNow Service sends broadcast messages as well as end of day and adhoc reports for RTN activity to the Connection Party. The Service Provider is responsible for conveying all relevant messages and reports (or report alternatives) to its Participant(s).

#### **Suspension**

If a Participant Profile that connects via a Service Provider’s Authorized Connection Profile is suspended, the Support Center will work to inform the Service Provider of the suspension. The Service Provider also can see the profile is suspended using the FedNow interface. If the Participant is a Customer Credit Transfer Send and Receive or Receive Only Participant, the Service Provider receives a FedNow broadcast (admi.004) that the Participant has signed off.

b. Participants using a Correspondent

#### **Liquidity Management Transfers (LMT)**

For Participants using a Correspondent for settlement, its Correspondent may choose to allow LMT Send and Receive or LMT Receive Only participation types to be enabled for the respondent by reaching out to the Support Center. If LMT capabilities are allowed by the Correspondent, the respondent may request the desired LMT participation type to be enabled by contacting the Support Center.

67 See the Connection Party permissions in the FedNow Participant Profile section.

<!-- page 38 -->

#### **Net Send Limit (NSL)**

For Participants using a Correspondent for settlement, the Correspondent may choose to set a net send limit on the direct respondent’s instant payment activity by entering a threshold value in the FedNow interface. If a net send limit is set for the direct respondent, the direct respondent, including subaccounts and OSRTNs, can view the limit in the FedNow interface. Direct respondents should contact their Correspondents for any questions related to the net send limit and/or rejections observed due to the existence of a net send limit.

## c. Participant with One Participant Profile Mapped to Multiple Connection Parties

A Participant may have multiple Connection Parties mapped to a Participant Profile.

- Considerations for a Participant with multiple connection parties:

   - Only one Connection Party is permissioned for _Receiving Credit Transfer and Payment Return_ and _Nonvalue Message Receiving._ However, when the Receiving FI has multiple Connection Parties, the FedNow Service attempts to send certain nonvalue messages to the Connection Party related to the message flow which may be different than the Connection Party permissioned for _Receiving Credit Transfer and Payment Return_ and _Nonvalue Message_

      - _Receiving_ . See table in the _Queue_ section below for more information.

   - Only one Connection Party is permissioned for _Receiving LMT Messages._

   - Only two Connection Parties are permissioned for _Receiving Correspondent Debit/Credit Notification._

   - A Connection Party that is permissioned to receive EOD reporting receives reports containing **<u>all</u>** activity for the Participant, regardless of which Connection Party processed the messages.

   - • A Connection Party that is permissioned to access the FedNow interface via General Account Management permissions for a Participant can view some message details via the Adhoc Query Tool for **<u>all</u>** activity for the Participant, regardless of which Connection Party processed the messages.

For example, Financial Institution X has a Participant Profile with a participation type of Customer Credit Transfer (CCT) Send and Receive and Liquidity Management Transfer Send and Receive. Financial institution X is mapped to two Connection Parties. Both Connection Parties can send CCT (pacs.008 and pacs.004) and/or LMT (pacs.009). However, both Connection Parties cannot receive CCT or LMT messages. Only one Connection Party can have permissions to receive all CCT messages (including nonvalue messages) and one (either the same or different) can receive all LMT messages.

Figure F displays three examples of configuration options for a Participant with multiple Connection Parties.

<!-- page 39 -->

## d. Participant with Multiple Participant Profiles

A financial institution can have multiple Participant Profiles if it has multiple RTNs enabled on the FedNow Service. A financial institution with multiple Participant Profiles can have one or more Connection Party mapped to. Figure G shows two examples of configuration options for a financial institution with more than one Participant Profile.

<!-- page 40 -->



<!-- page 41 -->

# **9. FedNow Interface on FedLine Solution Overview**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

**10. Risk Mitigation**

The FedNow Service provides tools that allow Participants and/or Correspondents to implement risk mitigation functionality such as Correspondent net send limit and fraud mitigation tools. These tools are managed via the FedNow interface using the Risk Mitigation role and specific Connection Party permissions.

# **10.1. Correspondent Net Send Limit**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 42 -->

# **10.2. Fraud Mitigation Tools**

- **a. Overview**

- **b. Setup and Requirements**

- **c. Special Characters in Fraud Mitigation Tools**

- **d. Error and Warning Codes**

## a. Overview

The FedNow Service offers Participants tools to help mitigate fraud risk through the usage of a negative list or account activity thresholds. These tools are intended to augment the Participant’s internal fraud mitigation practices. The negative list and account activity thresholds provide Participants an opportunity to include an additional business validation check during payment processing to identify and reject certain value messages.

The negative list tool can reject a pacs.008 or pacs.004 going to or coming from an RTN and account number (an entry pair) in precise elements that match a specific entry pair included in the sending or receiving financial institution’s negative list. A Participant with a credit transfer participation type is eligible for usage of the negative list tool and will have a single negative list applicable for all of the Participant’s RTNs that belong to its managed RTN group.<sup>68</sup>

Account activity thresholds can reject pacs.008 sent across the FedNow Service by an eligible sender RTN<sup>69</sup> and account number which exceeds a defined set of criteria. These criteria reject credit transfers based on velocity (count) and/or cumulative value (whole dollar amount) totals that occur within a chosen time frame. Three cumulative value criteria are automatically populated with default configurations when a Participant chooses Credit Transfer Send and Receive as its participation type.

## b. Setup and Requirements

#### **Administrative RTN**

Financial Institutions select one RTN that is enabled on the FedNow Service to serve as the administrative RTN. The administrative RTN manages fraud risk mitigation functionality and ensures consistent fraud mitigation actions are applied across all the FI’s managed RTNs. An institution can decide to change the administrative RTN to another managed RTN, if needed, and any fraud tool configurations will persist.

#### **Managed RTN(s)**

Financial Institutions with credit transfer participation types are required to add all RTNs enabled on the FedNow Service as a managed RTN at the time of onboarding. The business validations related to fraud mitigation are performed on all RTNs that are members of an administrative RTN’s managed RTN group. A list of managed RTNs, including the administrative RTN, may be viewed within the Managed RTN Group via the FedNow interface. Addition or removal of RTNs can be requested through the FedNow Setup via FedLine Home.

#### **Connection Party Permissions**

Fraud mitigation tools are managed by Participants, or Service Providers on their behalf, via the FedNow interface. The Connection Party that is managing the tools, must have the below permissions enabled for the administrative RTN. Only the Connection Party with the below permissions to the administrative RTN can view or edit the fraud mitigation tools that are applied to all managed RTNs.

- 68 See FedNow interface How-To Guide for additional details.

> 69 See Setup and Requirements section for additional details.

<!-- page 43 -->

- To manage the negative list: _Negative List – Edit_ and _General Account Management_ – _Edit_ or the _General Account Management – View_

- • To manage Account Activity Thresholds: Account Activity Thresholds – Edit and _General Account Management_ – _Edit_ or the _General Account_

   - _Management – View_

#### **Risk Mitigation Role**

In addition to the Connection Party Permissions, the Connection Party managing the tools must have at least one subscriber with the Risk Mitigation access level. All credit transfer participation types are required to have a subscriber with the Risk Mitigation access level.

## c. Special Characters in Fraud Mitigation Tools

The account number field in the entry pair allows for acceptable characters to be included.<sup>70</sup> The majority of special characters are considered as part of the account number. As it relates to any spaces, dashes or forward slashes, these characters are considered differently. They can be included in the account number field when uploading the negative list in the FedNow interface or sending a value message; however, these characters are not considered as part of the account number for the negative list or account activity threshold validation checks during message processing.

If a Participant attempts to add multiple entry pairs to its negative list having the same RTN and account numbers that are identical except for included spaces, dashes or forward slashes, only one entry pair is included on the negative list. Any additional are rejected as duplicate entry pairs. If the sample of entry pairs below are uploaded to the FedNow interface as a negative list, the following table indicates the result.

|**Entry pair uploaded via FedNow**|**Upload Validation Result**|**Used during negative list validation in message**|
|---|---|---|
|**interface**||**processing**|
|RTN: 999999999|RTN: 999999999|RTN: 999999999|
|Account Number: 1-234-56-789|Account Number: 123456789 (accepted)|Account Number: 123456789|
|RTN: 999999999|RTN: 999999999|N/A|
|Account Number: 123/456/789|Account Number: 123456789 (rejected as duplicate)||

## d. Fraud Error and Warning Codes

When applicable messages are checked against the Sender FI’s negative list or account activity thresholds and rejected as a result of the validation, the Sender FI

receives a Message Reject (pacs.002) including an error code to inform it that the transaction was rejected because of fraud controls.

##### **For transactions that are rejected because of the Sender FI’s negative list controls:**

- Sender FI receives a pacs.002 rejection with reason code F002 indicating the rejection is due to the entry pair matching its own negative list with a send restriction.

**For transactions that are rejected because of other fraud controls:**

- Sender FI receives a pacs.002 rejection with reason code F101 indicating the rejection is because of a fraud control setting.

70 See FedNow Service ISO 20022 Implementation Guide for list of acceptable characters.

<!-- page 44 -->

##### **For transactions that are rejected because of a Sender FI’s cumulative value criteria:**

- Sender FI receives a pacs.002 rejection with reason code F008 indicating that the rejection is due to a transaction’s dollar value exceeding the allowed aggregated dollar amount within a specified time frame for an RTN, account number and account type — provided that the account type is specified by the Sender FI in the message.

##### **For transactions that are rejected because of a Sender FI’s velocity criteria:**

- Sender FI receives a pacs.002 rejection with reason code F009 indicating that the rejection is due to a transaction exceeding the allowed total count of transactions within a specified time frame for an RTN, account number and account type — provided that the account type is specified by the Sender FI in the message.

##### **Reporting of Rejected Messages**

Messages that were rejected due to negative list matches or account activity threshold breaches are listed in the Sender FI’s end-of-day Account Activity Details Report (F002, F101, F008, F009). In addition to the Account Activity Details Report (AADR), the Sender FI also can check the status of messages related to fraud checking via the Adhoc Query Tool in the FedNow interface.

##### **Messages that Bypass Fraud Mitigation Tools Validation**

Negative list and account activity threshold checks take place within the business validation phase of payment processing and are subject to a time threshold within the payment timeout clock.<sup>71</sup> If the checking process exceeds the time limitation for one, some or all of the fraud mitigation tools, the message is not checked against the tool that exceeded the time limitation and continues processing with the potential to settle. The FedNow Service logs a warning code<sup>72</sup> which is available for Participants using the fraud mitigation tools to view in the AADR or via the Adhoc Query Tool in the FedNow interface. Participants should review their AADR or use the Adhoc Query Tool in the FedNow interface to view these timeout warning codes.

If the FedNow Service is experiencing an operational issue and any of the fraud mitigation tools become unavailable for any reason, the Federal Reserve Banks will endeavor to inform any affected Participants with sufficient details regarding any sent or received transactions that were processed but not checked against the tool(s). Messages that are not checked by the fraud mitigation tools due to an operational issue, are not reflected as having missed the validation in the AADR or Adhoc Query Tool. The Support Center will endeavor to provide the information after the end-of-cycle-day rollover on which the affected tool was unavailable.

71 For additional details on timeout clock, see Value Messages section.

> 72 See Error and Warning Codes and Descriptions Appendix for more information.

<!-- page 45 -->

# **10.3. Fraud Mitigation Tools - Participant Negative List**

- **a. Overview b. Negative List – Functionality**

- **c. Processing Instant Payments Using the Negative List**

## a. Overview

The FedNow Service offers Participants an option to help mitigate fraud using a negative list. This option is intended to augment the Participant’s internal fraud mitigation practices. The negative list provides Participants an option to include an additional business validation check during payment processing to reject instant payment messages (pacs.008 and pacs.004) going to or coming from an RTN and account number (an entry pair) in precise elements that match a specific entry pair included in the sending or receiving financial institution’s negative list. Each Participant setup for fraud mitigation tools will have a single negative list applicable for all of that Participant’s managed RTNs.

The negative list is managed by Participants through uploading the file to the FedNow Service interface. The negative list is applied to transactions for any of the Participant’s in the managed RTN group; it is not applied to all transactions across the network. The FedNow interface provides appropriately credentialed subscribers the ability to look up an exact matching record of an entry pair within their negative list.

The FedNow Service determines which negative list(s) to apply to a given transaction by looking at the instructing agent RTN (Sender FI) and instructed agent RTN (Receiver FI). If neither the instructing agent RTN nor instructed agent RTN are members of a managed RTN group, then a negative list check does not occur for that transaction. When a message is sent, the FedNow Service validates the message against the entry pairs from a determined negative list by pulling the debtor agent RTN with Sender account number (Sender) and the creditor agent RTN with Receiver account number (Recipient). Within FedNow ISO 20022 messages, the instructing agent and debtor agent should be the same RTN and the instructed agent and creditor agent should be the same RTN.<sup>73</sup>

## b. Negative List – Functionality

Once setup, all instant payment messages sent to or from the managed RTN(s) are checked against the Participant’s negative list. For each entry pair, the Participant provides instructions for transfer restrictions, such as:

- **Restrict send only** (messages sent to this entry pair are rejected)

- **Restrict receive only** (messages received from this entry pair are rejected)

- **Restrict both send and receive activity** (messages where this entry pair is either the sender or the receiver are rejected)

A message rejected by the Sender FI’s negative list results in a pacs.002 message to the Sender FI with a code indicating that the Sender’s negative list was the reason for rejection. A message rejected by the Receiver FI’s negative list results in a pacs.002 to the Sender FI with a code indicating fraud controls were the reason for rejection. In a situation where the Receiver FI chooses only to restrict receiving messages from an entry pair, the Receiver FI is not made aware of a rejection via ISO message or reporting.

For managed RTN(s) setup for the negative list processing option, the negative list check occurs within a timed threshold during the FedNow Service validation phase of message processing. If the negative list checking process exceeds the time limitation, a warning code is logged to indicate a timeout, and the message is not checked against the negative list and continues processing **.** This check is performed within the payment timeout clock time restrictions.<sup>74</sup>

73 See the FedNow Service ISO 20022 Implementation Guide for details on debtor and creditor agents.

74 See the Payment Timeout Clock in the Value Messages section for complete details.

<!-- page 46 -->

The FedNow Service warning code (F004) is available for Participants setup for fraud mitigation tools, that may or may not have created a negative list, to view in the Account Activity Details Report (AADR) or via the Adhoc Query Tool in the FedNow interface<sup>75</sup> . Participants should review their AADR or use the Adhoc Query Tool in the FedNow interface to view these messages and any timeout warning codes.

#### **Negative List Maintenance**

An FI may view or update its negative list at any time via the designated administrative RTN. Participants setup for the negative list must ensure that they have sufficient subscribers for the administrative RTN to manage their negative list without support from the Federal Reserve Banks.

Participants designate specific entry pairs (RTNs and account numbers) from other financial institutions to be checked during the processing of all pacs.008 and pacs.004 messages for managed RTNs, which is designed to help mitigate risks due to a suspicious counterparty. The Participant is not permitted to add a negative list entry pair from its own institution, as the negative list is not designed to manage which accounts within an FI can send or receive transactions.

Entry addition or removal can occur at any time and become effective in near-real-time. For each entry pair added to the negative list, the following information is required:

- **Entry Pair** `o` Financial institution Routing Transit Number (RTN)

   - Account number (case-sensitive)

- **Transfer Restriction:** Indicates whether the identified entry pair cannot send and/or receive instant payment messages `o` **Restrict send only** (messages sent to this entry pair are rejected) `o` **Restrict receive only** (messages received from this entry pair are rejected) `o` **Restrict both send and receive activity** (messages where this entry pair is either the sender or the receiver are rejected)<sup>76</sup>

Participants can add or delete multiple entry pairs by logging in to the Participant Profile of the administrative RTN and uploading a batch file through the FedNow interface. If a change to an existing entry pair is required, it should be deleted in one batch file upload, then added with the new restrictions in a subsequent batch file upload. A template of the batch file is available for Participants to download via the FedNow interface. Participants can generate an export of their current negative list at any time through the FedNow interface.<sup>77</sup> Participants should review their negative list summary via the FedNow interface prior to — and after — uploading a new negative list so that changes between the two can be identified and/or confirmed. Before adding a new negative list, it is recommended that Participants should download their existing list. For additional historical data control, it is recommended for Participants to maintain previously uploaded negative lists.<sup>78</sup>

- While both the Sender FI’s and Receiver FI’s negative lists are checked during message processing, entries within each list are not shared with other Participants in the FedNow Service network.

As referenced in Operating Circular 8, the Federal Reserve Banks maintain the right to add or remove entries from a negative list for any reason, including to improve processing efficiency of the FedNow Service or address other operational issues.

> 75 In the unlikely event that a pacs.008 or pacs.004 message is sent through the FedNow Service and should be screened by a Sender or Receiver FI’s negative list but fails to do so, and a timeout warning message is not logged, the Federal Reserve Banks will endeavor to inform any affected Participants with sufficient details regarding any sent or received transactions that were processed but not checked against the negative list.

76 Refer to the FedNow Technical Specifications, available on the FedNow DevRel resource, for complete details. 77 See FedNow interface How-To Guide for additional details.

> 78 The negative list and any previous entry pairs are removed and irretrievable from the FedNow Service if, and when, all RTNs are removed from a managed RTN group.

<!-- page 47 -->

## c. Processing Instant Payments Using the Negative List

After FI setup and creation of the negative list by the administrative RTN, messages are checked for all managed RTNs.

|**Processing **<br>|<br>**steps using the negative list**<br>|
|---|---|
|<br>**Step 1:**|Sender FI sends pacs.008 or pacs.004 message to the FedNow Service.|
|<br>**Step 2:**|FedNow Service receives the instant payment message and begins the negative list checking process.|
|<br>**Step 3:**|<br>As part of the negative list checking process, the FedNow Service determines if either the Sender (instructing agent) RTN or Receiver<br>(instructed agent) RTN is in the managed RTN group for the negative list. Where one or both RTNs are in a managed RTN group, the<br>service performs a validation check of the entry pairs (with spaces, dashes and forward slashes omitted) in the message against the<br>negative list(s)established bythe FI(s)for the applicable RTN(s).|
|<br>**Step 4:**|The sender and receiver entry pairs (debtor agent and creditor agent RTNs) in the instant payment message<sup>79</sup>are checked against the<br>entry pairs in each Participant’s negative list. The service either forwards the message for processing or, if there is an exact entry pair<br>match, rejects the message according to the Participant’s specified transfer restrictions (Restrict Send Only, Restrict Receive Only or<br>Restrict Both Send and Receive).|
|<br>**Step 5a:**|<br>**If the pacs.008/pacs.004 message successfully passes negative list validation**(i.e., neither Sender FI nor Receiver FI has an exact<br>match in either negative list),the messagepasses through the remainingFedNow Service validations and continuesprocessing.|
|<br>**Step 5b:**|**If the negative list(s) processing exceeds the allotted time threshold before completing the negative list validation**, the message<br>bypasses the negative list validation and continues message processing.|
|**Step 5c:**|**If the pacs.008 or pacs.004 messages contain an entry pair that exactly matches an entry pair in an applicable negative list**, it is<br>rejected by the FedNow Service based on the specified transfer restrictions. The Sender FI receives a rejection (pacs.002) with the<br>appropriate error code (see below).<br>• If a Participant has questions about the processing or rejection of an instant payment message, it can contact the Support.|

> 79 For a pacs.004 to be checked against the negative list, the FI must populate the Debtor Agent element under the Party header of the ISO message.

<!-- page 48 -->

# **10.4. Fraud Mitigation Tools - Account Activity Thresholds**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 49 -->

# **11. Fraud Reporting**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 50 -->

# **12. Request for Payment Warranties and Expectations**

- **a. RFP Warranties**

- **b. Expectations on Sender FI**

- **c. Suspected Breaches of the RFP Warranty**

- **d. Process to Address Disputes and Seek a Return of Funds**

## a. RFP Warranties

A Request for Payment (RFP) allows a Participant, on behalf of itself or its end customer, to request a payment from another Participant or their end customer.<sup>80</sup> The Request for Payment (RFP) Warranty, which is set forth in the Operating Circular 8 section related to nonvalue messages, requires that RFPs are sent by Participants only for legitimate purposes.

Whether an RFP is sent for a legitimate purpose may depend on the nature of the underlying transaction for which payment is sought. If the customer of the Sender FI is a business, an RFP is not sent by the Sender FI for a legitimate purpose if its business customer seeks payment for anything other than: (i) a current sale or transaction; or (ii) an amount that is due, owed or otherwise previously agreed by the Receiver FI’s customer to be paid to the Sender FI’s business customer. Alternatively, if the customer of the Sender FI is an individual, an RFP is sent in breach of the RFP Warranty if it is not reasonable for the Receiver FI’s customer to have expected to receive the RFP. Further, for the avoidance of doubt, any use of RFP contrary to requirements under applicable law, including laws prohibiting unfair, deceptive, or abusive acts or practices, would not be for a legitimate purpose.

Dissatisfaction with the quality or delivery of goods and services should not give rise to a breach of the RFP Warranty unless additional circumstances indicate the RFP was not sent for a legitimate purpose.

## b. Expectations on Sender FI

Under Operating Circular 8, Sender FIs (FIs sending the RFP) are expected to monitor use of RFP to identify abuses by themselves and/or their customers. At minimum, monitoring must include risk-based procedures to track the volume of RFPs sent by customers to identify potential anomalous activity. In addition, Sender FIs must review, and incorporate into their monitoring, any reports or other information received regarding a customer’s use of RFP.

In addition to monitoring, Sender FIs must also have procedures in place to investigate anomalous activity related to RFP use by itself or its customers. Such procedures must include, at a minimum, an inquiry with the relevant customers to confirm that the customers’ use of RFP aligns with requirements established by the Sender FI. In addition, such procedures should provide for remedial action that may be taken to address misuse of RFP by customers.

c. Suspected Breaches of the RFP Warranty

If a Participant receives an RFP, sends a corresponding credit transfer (pacs.008) that is settled, and subsequently determines that the RFP warranty was breached, the Participant may seek a return of funds by sending an ISO 20022 Request for Return (camt.056) (code **WNTB** ) message. Return Request (camt.056) messages sent with a WarrantyBreach ( **WNTB** ) reason code are not cancellation requests for purposes of UCC Article 4A.

If the Participant does not have the camt.056 message enabled, the Participant may contact the Support Center to obtain instructions for an alternative means for seeking a return of funds.

80 See Request for Payment (RFP) (pain.013) section for additional details.

<!-- page 51 -->

If applicable, the Participant must also report any instances of suspected fraud,<sup>81</sup> per Appendix C of the Operating Circular in accordance with the procedures outlined in the section, Fraud Reporting: Submission Methods.

## d. Process to Address Disputes and Seek a Return of Funds

Participants may seek a return of funds sent in response to an RFP that they reasonably believe was in breach of the RFP Warranty. This is done via Return Request (camt.056) or through alternative procedures obtained by contacting the Support Center. Both processes are designed to relay information between FIs regarding whether an RFP was sent in breach of the RFP Warranty. The claim must be submitted within 95 calendar days of the date the credit transfer was settled.

If no credit transfer was sent in response to an RFP that the Receiver FI believes may have been sent in breach of the RFP Warranty, the Receiver FI should

nevertheless inform the Sender FI of the allegedly breaching RFP to enable the Sender FI to incorporate the report into its monitoring procedures.

If the process outlined below is insufficient to resolve the dispute, the matter must be addressed outside the FedNow Service. Note, the Reserve Banks will not

make any determination regarding the sufficiency of a claim that an RFP Warranty was breached, or otherwise evaluate claims.

Prior to initiating a claim for breach of the RFP Warranty, the Receiver FI must make a determination, based on facts collected through reasonable diligence, that the RFP Warranty was breached.

The table below provides instructions for the process to seek a return of funds.

|**Method**|**Required Steps**|
|---|---|
|**Return Request**<br>**(camt.056)**<br>**Message**<sup>**82**</sup>|<br> <br> <br> <br> <br> <br>**Receiver of the RFP**:<br>1. Initiate a Return Request (camt.056)<sup>83</sup>to request a return of funds associated with an alleged breach of warranty within 95 calendar<br>days of the date the underlying credit transfer settled. Within the camt.056, the Participant must set the reason code to “**WNTB**” and<br>additionally include:<br>1.<br>ISO Message ID of the underlying Credit Transfer.<br>2.<br>End-to-End ID of the underlying Credit Transfer.<br>3.<br>Relevant contact information at the Receiver FI that is responsible for receiving messages concerning this request.<br>4.<br>In the Additional Information element of the camt.056 message, include:<br>a.<br>Any information from its end customer, the Receiver FI’s diligence or elsewhere which supports its claim.<br>b.<br>The reason why the Receiver FI determined that the RFP Warranty was, in fact, breached.<br>c.<br>If the Receiver FI believes the RFP Warranty was breached for a reason that includes fraud, also include the associated<br>Fraud Type Code<sup>84</sup>.<br>1.<br>Any information that cannot be accommodated within the camt.056 should be communicated bilaterally between the Receiver FI and<br>the Sender FI outside of the FedNow Service.|
||<br>**Sender of the RFP**:<br>2.<br>Investigate the claim of the breach of the RFP Warranty.|

- 81 See Fraud Reporting section for additional details.

- 82 See Payment Return and Return Request section for additional details.

- 83 Refer to the Return Request section of the FedNow Service Operating Procedures. This process will be the same but must be sent within 95 calendar days of the date the

- corresponding credit transfer was sent.

- 84 As defined in Section 12.b Fraud Reporting: Preparation

<!-- page 52 -->

- a. To obtain any information not included within the camt.056 message, the Sender FI should refer to the contact information included in the camt.056 message provided by the Receiver FI.

3. Respond to the claim within 20 business days of receipt of the camt.056 with one of the following responses:

   - a. Accept the return request:

   - I. Respond with a Return Request Response Accepted (IPAY) via camt.029 and include relevant contact information of the Sender FI who is responsible for receiving messages concerning the claim.

   - II. Return the funds with a corresponding payment return (pacs.004) or return the funds outside the FedNow Service.

   - b. Reject the return request: I. Respond with a Return Request Response (RJCR) via camt.029 and include relevant contact information of the Sender FI who is responsible for receiving messages concerning the claim, as well as:

      - a. A statement as to why RFP Warranty was not breached; or

      - b. A statement, and any supporting information, if available, that the Sender FI has already provided the Receiving FI a remedy in at least the full amount of the payment. The statement should have sufficient specificity to allow the Receiver FI to confirm that the remedy was provided.

**CSV File to Receiver of the breached RFP** : **Support Center** 1. Create a CSV file for the claim using a template obtained by contacting the Support Center. The template includes the following data elements:

   - a. ISO Message ID of the underlying Credit Transfer

   - b. End-to-End ID of the underlying Credit Transfer

   - c. Relevant contact information at the Receiver FI who is responsible for receiving messages concerning this request. d. Information supporting the claim, including:

      - I. Any information from its end customer, the Receiver FI’s diligence, or elsewhere which supports its claim.

      - II. The reason why the Receiver FI determined that the RFP Warranty was, in fact, breached.

   - e. If the Receiver FI believes the RFP Warranty was breached for a reason that includes fraud, also include the associated Fraud Type Code.

2. Save the file using the following format: ParticipantIdentifier_SubmissionDate a. ParticipantIdentifier is the Participant RTN that is submitting the file. b. SubmissionDate should follow the format: MM-DD-YYYY

3. Email the CSV file to the Support Center – <u>supportcenter@frb.org</u>

   - a. The email must come from an email address associated with your institution.

- b. _Do not include any sensitive or account information such as account numbers and account holder information. Providing a valid ISO message ID is sufficient for the Federal Reserve Banks to retrieve relevant payment information._

- 4. On receipt of the email, the initiating Participant receives an email acknowledgment of receipt. If the Participant does not receive the acknowledgment of receipt, they should contact the Support Center.

- **Support Center:**

5. Notifies an authorized representative of the Sender FI of the claim and forwards all the information provided by the Receiver FI in the CSV file.

- **Sender of the RFP** :

6. Investigate the claim of the breach of the RFP Warranty.

<!-- page 53 -->

- a. To obtain any information not included in the CSV file, the Sender FI should refer to the contact information included in the CSV file.

7. Respond to the claim within 20 business days of receipt of the CSV file directly to the FI that submitted the claim with one of the following responses:

   - a. Return the funds with a corresponding payment return (pacs.004) or return the funds outside the FedNow Service. I. Include reference to the original pacs.008.

   - b. Using the contact information included in the CSV file, provide to the relevant contact:

      - I. A statement as to why RFP Warranty was not breached.

      - II. A statement, and any supporting information, if available, that the Sender FI has already provided the Receiving FI a remedy in at least the full amount of the payment. The statement should have sufficient specificity to allow the Receiver FI to confirm that the remedy was provided.

<!-- page 54 -->

# **13. FedNow Service Messaging**

The FedNow Service offers two methods for exchanging data with the FedNow Service: APIs and MQ. Both of these methods of data exchange support specific

messages: API requests and FedNow ISO 20022 messaging. Currently, APIs are optional, while FedNow ISO 20022 messaging is required.

# **13.1. FedNow Service Messaging – APIs**<sup>**85**</sup>

      - **a. Overview b. System Preparation for APIs**

      - **c. APIs**

   - a. Overview

- All API requests sent to the FedNow Service must follow the FedNow Service Technical Specifications, including the REST API Technical Documentation (available on the FedNow DevRel resource) to ensure that the request passes FedNow Service validations.

   - b. System Preparation for APIs

- System preparation applies to all Participants intending to send API requests and receive responses from the FedNow Service; therefore, these requirements must be implemented and integrated into Participant applications before sending API requests. System preparation and requirements for APIs are as follows:

      - Connection to the FedNow Service, including meeting technical, operational and security protocols.

      - API certificate.

      - Active public key(s) for API signature.

      - Connection Party enabled for APIs and FedNow Endpoint ID included in API request header.

   - c. APIs

APIs supported by the FedNow Service are listed in the table below.

|<br>**APIs**|**Used by**|**Functionality**|
|---|---|---|
|**Ping**|Participants|<br>The Ping API provides confirmation of the Participant’s connectivity to the FedNow Service’s API.|
|**Participant List**|Participants|<br>Provides the Participant List (admi.998) on demand.<sup>86</sup>The Participant List API can be called at any<br>time, although the list changes only at the start of each FedNow Service cycle day.|
|**FedNow Account Balance**|Participants|<br>Provides account balance reports for Master Accounts and a subset of the account balance report for<br>subaccounts.|

> 85 API usage is optional for FedNow Service Participants and Service Providers.

> 86 See Participant List section for additional details.

<!-- page 55 -->

# **13.2. FedNow Service Messaging - FedNow ISO 20022 Messages**<sup>**87**</sup>

   - **a. Overview**

   - **b. System Preparation for ISO 20022 Messages**

   - **c. Duplicate Messages d. Business Application Header**

   - **e. Value Messages f. Nonvalue Messages**

   - **g. System Messages h. Reporting Messages**

- a. Overview

All messages sent to the FedNow Service must follow FedNow Service ISO 20022 message specifications<sup>88</sup> and FedNow Service Technical Specifications<sup>89</sup> to ensure the messages pass the FedNow Service validations. This section provides a general description of the ISO 20022 messages in scope for the FedNow Service. These are split into four categories: value, nonvalue, system and account reporting messages.

b. System Preparation for ISO 20022 Messages

System preparation applies to all Participants intending to receive or send and receive ISO 20022 messages to the FedNow Service and therefore, these requirements must be implemented and integrated into Participant applications before sending or receiving messages. System preparation and requirements to send and receive ISO 20022 messages over the FedNow Service are as follows.

##### **When sending ISO 20022 Messages, ensure:**

- Accuracy of the message contents prior to sending the message to the FedNow Service.

- Participant Profile (RTN) has an active status and is enabled to send or receive the message.

- Connection to the FedNow Service, including meeting technical, operational and security protocols.

- Message queues (endpoints) are established with the FedNow Service.

- Active public key(s) for message signature.

- Use of a reliable time server.

- A unique message identifier,<sup>90</sup> also referred to as the unique message ID, assigned to each new message.

- Message follows message size requirements.

- XML syntax is followed.

- Sender FI is an authorized sender.

- FedNow Service ISO 20022 schema rules are followed.

- Sending and Receiving FIs are FedNow Participants.

> 87 FedNow ISO 20022 messaging is required for FedNow Service Participants and Service Providers.

> 88 Published on the Federal Reserve Financial Services’ <u>MyStandards web portal.</u>

89 See the FedNow Service Technical Specifications, available on the FedNow DevRel resource, which provide additional details that are required to send a completed FedNow Service message.

90 See the ISO 20022 Specifications for additional details.

<!-- page 56 -->

##### **When receiving ISO 20022 Messages, ensure:**

- Message is signed with an active FedNow Service public key.<sup>91</sup>

- Message has a unique message ID in the Business Applications Header.<sup>92</sup>

- XML syntax is followed<sup>93</sup> .

## c. Duplicate Messages

##### **Duplicate Messages from Participants**

FedNow Participants must use a unique message identifier for ISO 20022 messages, including when resubmitting a message that was previously rejected. The FedNow Service rejects messages that do not have a unique ID, responding with a message reject (admi.002) and applicable reason code.<sup>94</sup> If the Participant is unsure of the message status after the payment timeout clock<sup>95</sup> has expired, the Participant should take the following actions before submitting another message:

1. Inquire about the message status using a payment status request (pacs.028) to the FedNow Service or search function in the Adhoc Query Tool via the FedNow interface. If the FedNow Service has received and processed the message, the Participant receives a message status update via a pacs.002 or the Adhoc Query Tool.<sup>96</sup> If additional details on the message are needed, use the Adhoc Query Tool or the Account Activity Details Report (AADR).

2. If the payment status request (pacs.028) returns an error indicating no message was found or if the Adhoc Query Tool search does not return the message, the FedNow Service likely did not process the message. If the Participant wants to resend the message then they should ensure it includes a new unique message ID.

3. If issues persist, the Participant should call the Support Center to inquire about the status.

##### **Duplicate Messages from the FedNow Service**

Participants must validate that all messages received from the FedNow Service have a unique message ID in the Business Application Header. There is a potential for Participants to receive a duplicate message for any message type from the FedNow Service. Participants must be prepared to recognize and not process such messages in order to avoid processing the message more than once. The duplicate message will be an identical copy of the previously delivered message, including the Business Application Header<sup>97</sup> and the message ID in the Business Application Header. Participants must take the following steps to ensure the message is unique:

1. Confirm the message ID in the Business Application Header is unique.

   - a. If unique, continue processing.

   - b. If a duplicate message, do not process:

      - For instant payments: Participants must match the original payment message (pacs.008 or pacs.004) with the settlement notification (pacs.002). If the Participant receives a duplicate settlement notification, the duplicate must be ignored.

      - For Liquidity Management Transfers: The Sender FI must match the original payment message (pacs.009) with the settlement notification (pacs.002). The Receiver FI must review the message ID of the pacs.009 and confirm it is not a duplicate before posting.

      - For nonvalue and system messages: Participants must review the message ID and ignore duplicates.

91 For steps to follow if not signed with an active public key, see Message Signing section.

92 For steps to follow if not unique message ID, see Duplicate Messages from the FedNow Service section.

93 For steps to follow if not in proper format, see Error Code and Description section.

94 See Error and Warning Codes and Descriptions for additional details.

- 95 See Value Message Overview Section for timeout clock details.

- 96 See Adhoc Query Tool section for additional details.

97 The Possible Duplicate warning will not be indicated in the BAH.

<!-- page 57 -->

## d. Business Application Header

A Business Application Header (BAH) is required for all ISO 20022 messages sent through the FedNow Service, whether sent by FedNow Participants or the FedNow Service.

|**ISO 20022 Message**|**Used by**|**Message Functionality**|
|---|---|---|
|<br>**head.001**|FedNow|Contains information the FedNow Service or Participant uses to determine appropriate processing of|
|Business Application Header (BAH)|Service<br>Participants|the business message (pacs.008, pain.013, etc.). It is used to serve as a bridge between the business<br>content of an ISO 20022 message and the protocols (technical and connectivity requirements) used to<br>98<br>transmit the message.|

## e. Value Messages

Value messages initiate a funds transfer and are processed and settled through the FedNow Service via the Master Account of the Participant or its Correspondent.

|**ISO 20022 Message**|**Used by**|**Message Functionality**|
|---|---|---|
|<br>**pacs.008**<br>Customer Credit Transfer|Participants|<br>Instructs the FedNow Service about a single instant payment where either the initial sender or final<br>receiver, or both, are not FIs.|
|**pacs.004**<br>Payment return|Participants|<br>Return of previously received funds.|
|<br> <br>**pacs.009**<br>Liquidity Management Transfer|Participants|Instructs a single payment where both sender and receiver are financial institutions.|

## f. Nonvalue Messages

Nonvalue messages are used to request payment, report the processing status of previously exchanged funds transfer messages, request returns, request more information, and respond to those various requests.

The FedNow Service groups nonvalue messages into an inquiry sub-category. This additional category is used for queue management when sending inquires to the FedNow Service that do not require another Participant to respond – account report requests (camt.052) and payment status requests to FedNow Service (pacs.028).

|**ISO Message**|**Used by**|**Message Functionality**|
|---|---|---|
|**pain.013**<br>RFP|Participant|<br>Request funds on behalf of a recipient.|
|**pain.014**<br>RFP response|Participant|Processing status of an RFP previously sent through the FedNow Service.|

98 Reference the FedNow Service ISO 20022 Implementation Guide for additional details on the Business Application Header and the FedNow Service Technical Specifications, available on the FedNow DevRel resource, for additional details on the protocols.

© 2022-2025 Federal Reserve Banks. Materials are not to be used or shared without consent.

<!-- page 58 -->

|<br>**camt.055**<br>RFP cancellation request|Participant|<br>Request to cancel a previously sent RFP (pain.013).|
|---|---|---|
|<br>**camt.029**<br>RFP cancellation request response|Participant|<br>Processing status of an RFP cancellation request.|
|<br>**camt.026**<br>Information request|Participant|<br>Request the Participant or customer to provide further information on a previously sent Customer<br>Credit Transfer (pacs.008), payment return (pacs.004) or request for payment instruction (pain.013).|
|<br>**camt.029**<br>Information request response|Participant|<br>Processing status of a previously received information request (camt.026).|
|<br>**camt.028**<br>Additional payment information|Participant|<br>Respond to an information request (camt.026) with additional information about the initial Customer<br>Credit Transfer (pacs.008), return of funds (pacs.004) or request for payment instruction (pain.013).|
|<br>**camt.056**<br>Return request|Participant|<br>Request a Participant to return some or all of a previously settled instant payment or LMT. Also, may<br>be used to meet fraud reporting obligations by indicating a fraudulent transaction using the fraudulent<br>(FRAD) reason code.|
|<br>**camt.029**<br>Return request response|Participant|Processing status of a previously sent return request (camt.056).|
|<br>**pacs.028**<br>Payment status request|Participant|<br>Request the processing status of a previously sent pacs.008, pacs.009 or pacs.004 message from the<br>FedNow Service.|
|**pacs.028**<br>Payment status request|Participant|<br>Request the processing status of a previously sent pacs.008, pacs.004 or pain.013 message from<br>another Participant.|
|<br>**pacs.002**<br>Participant payment status|Participant|In response to a previously received instant payment (pacs.008/pacs.004), inform the FedNow Service<br>about the processing status of a previously received instant payment (pacs.008/pacs.004).|
|<br>**pacs.002**<br>FedNow payment status|FedNow<br>Service|Informs the recipient of the processing status of a value message (pacs.008, pacs.009, pacs.004).|

## g. System Messages

System and administrative messages are used by either the FedNow Service or Participants to communicate Participant status, events or the rejection of messages sent through the FedNow Service...

|**ISO Message**|**Used by**|**Message Functionality**|
|---|---|---|
|<br>**admi.002**<br>Message reject|Participant|Inform the FedNow Service that the Participant cannot process the message sent by FedNow Service.|
|<br>**admi.002**<br>Message reject|FedNow<br>Service|Inform the Participant that the FedNow Service has rejected the message.|
|<br>**admi.004**|FedNow|Notify FedNow Participants via their Connection Party(ies) of a FedNow Service or|
|FedNow broadcast|Service|<br>FedNow Participant event.|
|<br>**admi.004**<br>Participant broadcast|Participant|<br>Notify the FedNow Service of a Participant event or query whether there is a connection (ping) to the<br>FedNow Service.|

<!-- page 59 -->

|<br>**admi.011**<br>FedNow system response|FedNow<br>Service|<br>Respond to a FedNow Participant broadcast (admi.004).|
|---|---|---|
|<br>**admi.007**<br>Receipt acknowledgement|FedNow<br>Service|<br>When sent by the FedNow Service, informs the Participant that a previously sent message was<br>successfully processed by the FedNow Service and delivered to the intended receiver.|
|**admi.007**|Participant|When sent by a Participant, informs Sender FI that a previously sent message has been received by|
|<br>Receipt acknowledgement||the Receiver FI.|
|<br>**admi.998**|FedNow|A list of active Participants and the FedNow services enabled, including the ability to send and/or|
|FedNow Participant file|Service|receive Customer Credit Transfers and receive requests for payment.|

## h. Reporting Messages

The FedNow Service provides reports on each RTN’s activity, including value and nonvalue messages. Reports can be provided at the master/primary RTN, subaccount RTN or other secondary RTN (OSRTN) levels.

|**ISO 20022 Message**|**Used by**|**Message Functionality**|
|---|---|---|
|<br> <br>**camt.060**<br>Account Reporting Request (Participant<br>and Correspondent)|Participant|<br>Request the FedNow Service to send one of the following account reports.<br>•<br>**Account Balance Report:**Provides account balance reports for Master Accounts and a<br>subset of the account balance report for subaccounts.<br>•<br>**Account Activity Totals Report:**Provides account activity totals, including value messages<br>and nonvalue messages.<br>•<br>**Intraday Account Activity Totals Report:**Provides account activity totals on demand<br>throughout a cycle day, including value messages and nonvalue messages.<br>•<br>**Account Activity Details Report:**Provides account activity details, including value<br>messages and nonvalue messages.<br>•<br>**Correspondent Account Activity Totals Report:**Provides Correspondents with total<br>account activity for all value messages successfully processed for all respondents.<br>•<br>**Correspondent Intraday Account Activity Totals Report:**Provides account activity totals<br>on demand throughout a cycle day, including value messages.<br>•<br>**Correspondent Account Activity Details Report**: Provides Correspondents with details on<br>account activity for all value messages successfully processed within the Correspondent’s<br>account.|
|<br>**camt.052**<br>Account Reports (Totals and Details)|FedNow<br>Service|Provides the requested report based on report code to the Participant or Correspondent.|
|<br>**camt.054**<br>Account Debit/Credit Notification|FedNow<br>Service|Provides a Correspondent with real-time notification of a value message (pacs.008, pacs,004 and<br>pacs.009) that was settled by the FedNow Service for its respondent.|

<!-- page 60 -->

# **14. System Messages**

System and administrative messages are used by either the FedNow Service or Participants to communicate Participant status, events or the rejection of messages sent through the FedNow Service. All ISO messages, including system messages, are subject to the FedNow Service ISO 20022 rules and guidelines, security procedures and processing standards. System preparation and requirements<sup>99</sup> for ISO 20022 messages apply to all Participants intending to send system messages to the FedNow Service and therefore should be implemented before sending messages.

99 See the FedNow ISO 20022 Messages section for details on requirements.

<!-- page 61 -->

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
|**PING**<sup>**100**</sup>|**Connection Check**|FedNow Participant checks connection to the FedNow Service|<br>• Following initial setup on FedNow Service<br>• Only as required to check connectivity|
|**FPOF***|**Participant Offline**|A FedNow Participant or FedNow Service Connection Party<br>signing off from the FedNow Service|• As needed|
|**FPON***|**Participant Online**|A FedNow Participant or FedNow Service Connection Party<br>signingon to the FedNow Service|• When first signing onto the FedNow Service<br>• As needed after signing off|
|**FPCD**|**Connection Point**<br>**Disconnect**|A FedNow Participant disconnecting a Connection Point from<br>the FedNow Service|• Required for additional Connection Points<sup>101</sup><br>• As needed|
|**FPCR**|**Connection Point**<br>**Reconnect**|A FedNow Participant reconnecting a Connection Point to the<br>FedNow Service|• As needed after disconnecting|

_* A Participant event that results in a FedNow Service broadcast message to all other Connection Parties._

#### **Connectivity Check (Ping)**

The connectivity check message (admi.004 code PING) can be used to ping the FedNow Service to verify connectivity. If the Participant is connected, the FedNow Service responds within seconds with a FedNow Service system response (admi.011). The ping (admi.004) is the first message Participants send to the FedNow Service to validate their initial active connections. The ping message may be used if a Participant did not receive the expected message to confirm connectivity. However, Participants are not expected to ping the FedNow Service with any regularity. The FedNow Service does not validate the message signature of a ping.

> 100 Ping for API Connection is also available. See the FedNow Service Technical Specifications, including the REST API Technical Documentation, available on the FedNow DevRel resource.

> 101 Need to disconnect until setup is completed.

<!-- page 62 -->

#### **Participant/Connection Party Sign On or Sign Off**

The functionality of signing on and off (via admi.004 code FPON or FPOF) is reserved for Participants and Connection Parties<sup>102</sup> that are enabled (via Participation Type and Connection Party Permissions<sup>103</sup> ) to receive instant payments (pacs.008 and pacs.004). Therefore, only these Participants and Connection Parties are required to be signed on to the FedNow Service. LMT only or Settlement only Participants do not need to sign onto the FedNow Service to receive and/or send messages. If a Participant or Connection Party without receive-enabled Customer Credit Transfers tries to sign on, the FedNow Service rejects the message. When an instant payment is sent to a Participant, the FedNow Service validates that both the Participant Profile and Connection Party are signed on; if either is signed off, the instant payment is rejected.

Upon activation, all Participant Profiles are signed off by default and therefore must be signed on before the Participant can start receiving instant payments. Upon activation, all Connection Parties are defaulted to signed on. An initial sign on message is not needed for the Connection Party.

After initially signing on via admi.004 code FPON, a Connection Party or Participant can sign off via admi.004 code FPOF or via the FedNow interface. When ready to sign back on to the FedNow Service, this must be done via admi.004 code FPON and cannot be done via the FedNow interface.

A Participant Profile or Connection Party may use the sign off message (admi.004 code FPOF) during maintenance windows or other events when it cannot receive and respond to instant payment messages (pacs.008 and pacs.004). Signing off from the FedNow Service instructs the FedNow Service to reject any instant payments to a Receiver FI that is an impacted RTN. All other messages continue to flow to the RTN, and the RTN may initiate any message while signed off, including value messages. A Participant or Connection Party should limit the time that it is signed off.

When an individual Participant Profile is signed on/off, a FedNow broadcast (admi.004 code FPON or FPOF) is sent to all Connection Parties including the Participant Profile’s Connection Party, informing them of the sign on/off. When a Connection Party is signed on/off, a FedNow broadcast (admi.004 code FPON or FPOF) is sent to all other Connection Parties listing the RTNs, the Connection Party that signed on/off is not sent the FedNow broadcast. The Connection Party is required to communicate with the Participants they support as needed.

Participants and their Service Providers should check to see if the Receiving FI is active on the service and not signed off before sending a value message to the FedNow Service. While other messages are sent to the signed-off Participant, processing and responding to other types of messages potentially may be delayed if the FI is performing maintenance, with potential implications for the customer experience.

The guidelines to distinguish signing on/off via a Participant broadcast (admi.004 code FPON or FPOF) to a Participant Profile (RTN) versus a Connection Party:

||**How to sign**|**on: Sign-on via ISO message (admi.004 FPO**|**N):**|
|---|---|---|---|
|**Profile Type**|**Message Details**|**Additional Information**|**Example**|
|Participant Profile|The Event Parameter element<br>must contain the Routing Transit<br>Number (RTN) that needs to be<br>signed on|<br>Signs on the Participant Profile listed in the<br>Event Parameter element.|<EvtInf><br><EvtCd>FPON</EvtCd><br><EvtParam>XXXXXXXXX</EvtParam><br><EvtTm>2022-09-27T15:13:06.5872283-<br>04:00</EvtTm><br></EvtInf>|
|Connection Party|The Event Parameter element<br>must be left blank|<br>Signs on the Connection Party and all<br>applicable Participant Profiles under that|<EvtInf><br><EvtCd>FPON</EvtCd>|

102 A Connection Party can be owned either by a Participant or Service Provider. See the Authorized Connection Profile section for additional details. 103 See the FedNow Profile section for additional details.

<!-- page 63 -->

||**How to sig**|<br>Connection Party that were not signed off at<br>a Participant Profile level.<br><br>If the Participant Profile was signed off prior<br>to signing on the Connection Party, the<br>Participant Profile remains signed off until a<br>sign-on is sent with the RTN in the Event<br>Parameter element.<br>**n off: Sign-off via ISO message (admi.004 FPO**|<EvtTm>2022-09-27T15:13:06.5872283-<br>04:00</EvtTm><br></EvtInf><br>**F):**|
|---|---|---|---|
|**Profile Type**|**Message Details**|**Additional Information**|**Example**|
|Participant Profile|The Event Parameter element<br>must contain the RTN that needs<br>to be signed off|<br>Signs off the Participant Profile listed in the<br>Event Parameter element.|<EvtInf><br><EvtCd>FPOF</EvtCd><br><EvtParam>XXXXXXXXX</EvtParam><br><EvtTm>2022-09-27T15:13:06.5872283-<br>04:00</EvtTm><br></EvtInf>|
|Connection Party|The Event Parameter element<br>must be left blank.|<br>Signs off the Connection Party and all<br>applicable Participant Profiles under that<br>Connection Party.|<EvtInf><br><EvtCd>FPOF</EvtCd><br><EvtTm>2022-09-27T15:13:06.5872283-<br>04:00</EvtTm><br></EvtInf>|

##### If necessary, the Federal Reserve Banks will sign off a Participant or Connection Party on their behalf.

|**Sce**<br>Tra<br>|**nario**(All scenarios assume the Connection Party has Credit<br>nsfer and Payment Returnpermissions)<br>|**Result after last step**<br>|
|---|---|---|
|1.<br>2.|RTN (Participant Profile) is signed on<br>Connection Partysigns off|Status of Participant is signed off<br>Instantpayments sent to RTN are rejected|
|1.|RTN is signed on|Status of Participant is signed on|
|2.|Connection Party signs off|Instant payments sent to RTN are NOT rejected|
|3.|Connection Partysigns back on||
|1.|RTN is signed on|Status of Participant is signed off|
|2.<br>3.|Connection Party signs off<br>RTN signs off|Instant payments sent to RTN are rejected|
|4.|Connection Partysigns back on||
|1.|RTN is signed off|Status of Participant is signed off|
|2.|Connection Partysigns on|Instantpayments sent to RTN are rejected|
|3.|RTN is signed off|Status of Participant is signed on|
|4.<br>5.|Connection Party signs on<br>RTN signs on|Instant payments sent to RTN are NOT rejected|

<!-- page 64 -->

#### **Connection Point Disconnect/Reconnect**

The purpose of the Connection Point disconnect/reconnect (via admi.004 code FPCD or FPCR) is to allow a Connection Party with multiple connection points to perform maintenance on a Connection Point while allowing messages to flow to its other Connection Points. While the Connection Point is disconnected, the FedNow Service sends new messages to other Connection Points associated with the Connection Party. If a Connection Party with only one Connection Point tries to disconnect, the admi.004 is rejected by the FedNow Service.

To disconnect, the Connection Party sends an admi.004 with code FPCD, which the FedNow Service acknowledges with an admi.011 message. The Connection Party reconnects its Connection Point by sending an admi.004 with code FPCR and the FedNow Service responds with an admi.011 message. Connection Point disconnections and reconnections can occur only via ISO messaging, not the FedNow interface. The FedNow Service does not send a broadcast message to other Connection Parties about a connect or disconnect.

Connection Points default to connected. If a Connection Party that is operating in the production environment adds an additional Connection Point, these Connection Points must be disconnected until the setup is complete. This is done by sending an admi.004 with code FPCD.

## c. Participant Broadcast Message Flows

#### **Connectivity Check (Ping)**

|**Who**|**Required Steps**|
|---|---|
|**Sender FI**|Sends a Participant broadcast message (admi.004) to the FedNow Service to check connectivity, include the appropriate report identification code<br>**PING.**|
|**FedNow**<br>**Service**|<br> <br>If connected, the FedNow Service:<br>1.<br>Receives the broadcast message from the Participant.<br>2.<br>Within seconds, sends a FedNow Service system response (admi.011) to the Participant to confirm its connection to the FedNow Service.<br>Limited validations are run on the ping message.<br>If not connected,the FedNow Service does not respond.|

#### **Sign On/Off**

Sign-off is denoted throughout in parenthesis

|**Who**|**Required Steps**|
|---|---|
|**Sender FI**|<br>Send a broadcast message to the FedNow Service to sign on (or sign off).<br>Include the appropriate report identification code**FPON**for sign on (**FPOF**for sign off).|
|**FedNow**<br>**Service**|<br>Receives broadcast message (admi.004) from Sender FI and runs through all applicable validations:<br><br>Valid message signature<br><br>Valid message size<br><br>XML Syntax<br><br>Authorized sender<br><br>Confirm unique message ID<br><br>FedNow Service ISO 20022 schema rules are followed<br><br>Valid participation type if signing on/off an RTN<br><br>Valid connection party permission if signing on/off a connection party<br><br>Event time not future dated|

<!-- page 65 -->

||If message fails validations, the FedNow Service rejects the message immediately and send the Sender FI a**Message Reject (admi.002)**with the<br>appropriate reason code.|
|---|---|
|**FedNow**<br>**Service**<br>**nnection P**<br>connect is de|<br> <br>If message passes validations:<br>1.<br>Signs the Participant on (off) the FedNow Service and updates its profile and status in the FedNow interface.<br>2.<br>Sends a FedNow Service response (admi.011) to the Participant to confirm the successful sign on (sign off) to the FedNow Service.<br>3.<br>Sends a FedNow Service broadcast (admi.004) to all other Connection Parties to inform them that the Participant<sup>104</sup>is now signed on (off).<br>**oint Disconnect/Reconnect**<br>noted throughout in parenthesis|
|**Who**|**Required Steps**|
|**Sender FI**|Send a broadcast message to the FedNow Service to disconnect (reconnect) a Connection Point.<br>Include the appropriate report identification code**FPCD**(**FPCR**reconnect).|
|**FedNow**<br>**Service**|<br>Receives broadcast message (admi.004) from Sender FI and runs through all applicable validations<br><br>Valid Message Signature<br><br>Valid Message Size<br><br>XML Syntax<br><br>Authorized Sender<br><br>Confirm Unique Message ID<br><br>FedNow Service ISO 20022 Schema Rules followed<br><br>Not disconnecting only (or last) connection point; at least one connection point must remain connected<br><br>Event time not future dated<br>If message fails validations, FedNow Service rejects the message immediately and send a**Message Reject (admi.002)**with the appropriate<br>reason code to the Sender FI.|
|**FedNow**<br>**Service**|<br>If message passes validations:<br>1.<br>Disconnects (reconnects) the indicated Connection Point.<br>2.<br>Sends a FedNow Service system response (admi.011) to the FedNow Participant to confirm the successful Connection Point disconnect<br>(reconnect) from the FedNow Service.<br>3.<br>The FedNow Service routes new messages from the disconnected Connection Party to one of the other Connection Points associated with<br>the Connection Party. When reconnected,the FedNow Service routes messages to anyof the connected Connection Points.|

#### **Connection Point Disconnect/Reconnect**

##### Reconnect is denoted throughout in parenthesis

> 104 If the Connection Party is signing off, the FedNow broadcast does not go to the signed off Connection Party.

<!-- page 66 -->

# **14.2. FedNow Service Broadcast Messages (admi.004)**

- **a. Overview**

- **b. Additional Details**

## a. Overview

A FedNow Service broadcast message notifies FedNow Participants via their Connection Parties of a FedNow Service or Participant event. Connection Parties are expected to share relevant information with their Participants. FedNow broadcast messages have unique message IDs; Participants with multiple Connection Parties may receive multiple broadcast messages with the same message ID. Connection Parties should automatically ingest these messages into your system and take necessary action.

If the FedNow Service’s broadcast message is unavailable at any point in time, it is possible that broadcast messages will then be sent out of sequence. It is recommended that Participants note the time stamp of broadcast messages in order to take any necessary action.

## b. Additional Details

#### **Broadcast Message Events**

The table below outlines events that would require the FedNow Service to send broadcast messages, which are sent to all Connection Parties regardless of permissions.

|**Code**|**Event**|**Description**|**Occurrence**|
|---|---|---|---|
|**FPOF**|**Participant**<br>**Offline**|A FedNow Participant has signed off and cannot receive instant payments messages<br>(pacs.008 and pacs.004).|As needed|
|**FPON**|**Participant**<br>**Online**|<br>A FedNow Participant has signed on to the FedNow Service and can receive instant<br>payments (pacs.008 and pacs.004).|As needed|
|**EXTN**|**System**|The FedNow Service cycle day has been extended.|As needed|
||**Extension**|Note: Only one broadcast message is sent to inform of an extension.||
|**ROLL**|**System Rollover**|The FedNow Service has rolled over to the next cycle day.|Daily|
|**FNKY**|**FedNow Keys**|The FedNow Service has established a new key for message signing.|As needed|

#### **Participant Offline and Online**

To avoid rejections, Sender FIs should not send instant payments to signed-off Participants when they receive a FedNow Service broadcast message indicating the Participant has signed off. Once the Participant signs back on again, a new FedNow Service broadcast message informs all Connection Parties that instant payments can again be sent to the Participant.

If a Participant or ACP is suspended, the FedNow Service signs them off, as applicable. A FedNow Service broadcast for Participant Offline (FPOF) is sent and includes the list of RTNs that use this ACP to receive credit transfers (pacs.008 and pacs.004).

<!-- page 67 -->

#### **System Rollover and Extension**

When the FedNow Service rolls to the next cycle day, a FedNow Service broadcast is sent at approximately 7 p.m. ET to inform all Connection Parties about the cycle roll. If the FedNow Service cycle day is extended (e.g., due to a Fedwire extension), a FedNow Service broadcast message informs Connection Parties but does not indicate new timing. Instead, a second system rollover broadcast is sent when the cycle day rolls.

#### **FedNow Keys**

Connection Parties receive a broadcast message when the FedNow Service establishes a new key pair. When Participants receive the FedNow Broadcast message informing of a new key, they should check if any FedNow Service public keys have expired or were revoked. The FedNow Service may start using the

new key immediately, so Participants should be prepared to use it to validate messages sent by the FedNow Service. See the required actions below:

|**Who**|**Required Steps**|
|---|---|
|**FedNow**|1.<br>Establishes a new key pair|
|**Service**|<br>2.<br>Sends a FedNow Broadcast message (admi.004) to all Connection Parties with code FNKY|
|**FedNow**|3.<br>Receive FedNow Broadcast message (admi.004)|
|**Participant**|4.<br>Retrieve the latest active FedNow public keys via the FedNow interface or send_Get FedNow Service active keys_MQ message<sup>105</sup>|

105 See the Technical Specifications, available on the FedNow DevRel resource, for additional details.

<!-- page 68 -->

# **14.3. FedNow Participant List (admi.998)**

- **a. Overview**

- **b. Additional Details**

- a. Overview

The FedNow Participant list (admi.998) is the message that provides a daily list of all active<sup>106</sup> FedNow Participants who can receive or send and receive instant payments (pacs.008 and pacs.004) or receive requests for payment. The FedNow Service automatically sends the Participant list at the start of the FedNow Service cycle day. The Participant List can also be retrieved via the FedNow interface or API request.<sup>107</sup>

- b. Additional Details

#### **Participant List Content**

The list captures all RTNs activated on the FedNow Service that are enrolled in specific participation types (listed below). Details in the Participant list include:

- FI Name

- FI RTN

- Enrolled participation in at least one of the following:

   - **Customer Credit Transfer Receive Only (CTRO):** Participants allowed to receive instant payments (pacs.008 and pacs.004) through the FedNow

      - Service or send payment returns (pacs.004) through the FedNow Service.

   - **Customer Credit Transfer Send and Receive (CTSR):** Participants that may both send and receive instant payments (pacs.008 and pacs.004)

      - through the FedNow Service.

         - **Request for Payment Receive (RFPR):** _If applicable,_ Participants can receive a request for payment (pain.013), present it to the end customer and respond to the request for payment (pain.014). Without this service enabled, an RFP message sent to the Participant is rejected by the FedNow Service.

Participant list does **not** include:

- RTNs only enabled for Liquidity Management Transfers (LMTs) or Settlement Only

- Signed-on or signed-off Status

   - This status is communicated with a FedNow Service broadcast message (admi.004) to all Participants

   - Once a Connection Party is activated on the FedNow Service, the Participant Broadcast message (admi.004) (FPON/FPOF) is used to determine and continuously track the signed-on or signed-off status of other Participants.

#### **Participant List Implementation**

The Participant list is used to identify active FedNow Participants and specific enrolled services. To ensure a Receiver FI is enabled to receive a given message type, Sender FI systems should check the latest Participant list and FedNow broadcast (admi.004) messages before sending instant payments or RFP messages to the FedNow Service.

For new Participants, their RTN and Participation Type details are available on the Participant List the day the profile is activated. Once activated, they must send a sign-on broadcast in order to start receiving any instant payments. For current Participants, their RTN and Participation Type details are available on the Participant

106 Includes Participants with the Participant Profile status of active, suspended or pending deactivation. 107 See the FedNow Service Technical Specifications, including the REST API Technical Documentation, available on the FedNow DevRel resource.

<!-- page 69 -->

List when their profile is in an active state. They may sign off and on the FedNow Service at any time throughout the day. All Participants should store their latest

sign on/off status to check before sending instant payments or RFP messages to the FedNow Service.

#### **Delivery of Participant List**

The Participant list is delivered to all Connection Parties at the start of a new FedNow Service cycle day. Delivery of the report from the FedNow Service is expected to be no longer than 10 minutes following the cycle day rollover. Connection Parties are expected to share the list with all Participants they connect to the FedNow Service as needed. Connection Parties cannot request the Participant list via intraday messaging. The Participant list can be downloaded in XML format via the FedNow interface, and Participants or Service Providers may obtain the details at any time, although the list changes only at the start of each FedNow Service cycle day.

If a Participant changes their participation type intraday, a Sender FI receives a rejection if the new participation type does not support the message sent. For example, if a Participant changes from Customer Credit Transfer Send and Receive with RFP to Customer Credit Transfer Send and Receive intraday, the participation type change is effective immediately and is reflected in the Participant list at the start of the new cycle day. If a Sender FI tries to send an RFP (pain.013) after the participation type has changed, the message is rejected by the FedNow Service. The Sender FI should check the Participant list at the start of the next cycle day.

<!-- page 70 -->

# **14.4. Receipt Acknowledgement (admi.007)**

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

## b. Receipt Acknowledgement from the FedNow Service

A receipt acknowledgement (admi.007) sent by the FedNow Service to the Sender FI confirms the sender’s nonvalue message passed the required FedNow Service validations, was successfully processed and delivered to the intended Receiver FI. If the Sender FI does not receive this receipt acknowledgement, the FedNow Service likely did not process the message. The Sender FI should send a new request with a unique message ID. If the Participant repeatedly does not receive the admi.007 from the FedNow Service, the Participant should check the connection to the FedNow Service with a ping (admi.004) message.

c. Receipt Acknowledgement from the Receiver FI

A receipt acknowledgement (admi.007) sent by the Receiver FI to the Sender FI acknowledges message receipt. For messages that require additional responses and more time, the recommended response times should be followed in addition to the required admi.007 (for example, the responses in relation to an RFP are still recommended in addition to the admi.007).

The admi.007 sent by the Receiver FI must reference an ISO message the FedNow Service has record of for the FedNow Service to send the admi.007 to the Sender FI.

If the Participant does not receive a receipt acknowledgement from the Receiver FI, the Sender FI should assume the Receiver FI did not receive the message. This could be caused by Receiver FI downtime that causes the message to expire or be dropped from the Receiver FI queue. If the Participant did not receive an admi.007 as expected, follow the guidelines below:

<!-- page 71 -->

- For requests (pain.013, camt.055, camt.026, camt.056 or pacs.028 messages) the Sender FI can send a new request with a unique message ID.

- • For request responses (pain.014, camt.029 and camt.028) the Participant does not need to send an additional response. The Sender FI is responsible for retrieving and reviewing response messages.

If the Participant does not receive any admi.007s from various Receiver FIs or the FedNow Service, the Participant should check its connection to the FedNow Service with the ping (admi.004) message.

d. Receipt Acknowledgement in the Operating Procedures Multiple message flows described in these Operating Procedures include receipt acknowledgement (admi.007) sending and receiving from both the FedNow Service and Receiver FI. The admi.007 is not included in the step-by-step flows. Instead, see the callout at the beginning of the applicable message flows.

<!-- page 72 -->

# **15. Value Messages**

- **a. Value Message**

- **b. Payment Timeout Clock**

- **c. FedNow Service Rejections**

- **d. Accept Without Posting (ACWP)**

- **e. Payment Status Request**

## a. Value Messages

Value messages instruct funds to be moved between Participants and are processed and settled through the FedNow Service in the Master Account of the Participant or its Correspondent. It is recommended that Participants enable all accounts at their institution to receive value payments, but it is at the discretion of the financial institution.

All ISO 20022 messages, including value messages, are subject to FedNow Service ISO rules and guidelines, security procedures and processing standards. System preparation applies to all Participants intending to send or receive FedNow Service value messages and therefore must be implemented before sending messages. This includes following the requirements for all ISO 20022 messages<sup>108</sup> and additional value message requirements:

   - Ensure an active Participant Profile is set to one of the below, as appropriate:

      - Customer Credit Transfer Send and Receive OR Customer Credit Transfer Receive Only.

      - LMT Send and Receive OR LMT Receive Only.

   - Reference the Participant list and Broadcast Messages to validate that the intended Receiver FI is active and signed on.

   - Include the time stamp(s) to determine start of the timeout clock. The time stamp<sup>109</sup> is indicated either in the message header or a creation date time element in the BAH if a time stamp<sup>110</sup> if not in the message header.

   - Adhere to the FedNow Service network limits.

   - Ensure that the value message is $0.01 or greater.

   - Implement system to support defined receiver response time rules and guidelines.

   - Validate that all messages received from the FedNow Service have a unique message ID in the Business Application Header.

- b. Payment Timeout Clock

All value messages (pacs.008, pacs.004 and pacs.009) are subject to the FedNow Service payment timeout clock, which sets expectations for those involved in the transaction.

For instant payments, the payment timeout clock starts based on the time stamp included in the message header or the business application header and ends when the FedNow Service receives a response from the Receiver FI, as long as the payment timeout clock has not expired. If the payment timeout clock expires before sending to the Receiver FI, the FedNow Service rejects the message and sends a message reject (pacs.002) to the Sender FI. If the clock expires after the

- 108 See the FedNow ISO 20022 Messages section for details on requirements.

109 Note: the creation date time element in the BAH is always required.

- 110 See the Technical Specifications, available on the FedNow DevRel resource, for additional details.

<!-- page 73 -->

Receiver FI receives, and potentially responds, to the instant payment but before settlement occurs, the FedNow Service sends a message reject (pacs.002) to the Receiver FI as well.

For LMT (pacs.009) messages, the payment timeout clock starts based on the time stamp included in the message header or the business application header and ends when the FedNow Service settles the transaction.

If the payment timeout clock expires on a value message due to a Sender FI, Receiver FI or the FedNow Service, the payment is rejected and Participants receive

- a rejection message. If the Sender FI wants to resend the payment message they should ensure it includes a new unique message ID.

   - c. FedNow Service Rejections

If a message fails validation(s), the FedNow Service can reject value messages using message reject (admi.002) or the payment status report (pacs.002) with code RJCT. The message used depends on the reason for the rejection. All rejection messages from the FedNow Service include an error code(s) to inform the Participant why the message was rejected.<sup>111</sup>

d. Accept Without Posting (ACWP)<sup>112</sup>

Accept Without Posting (ACWP) is one of the three available responses a Receiver FI can use in its initial response to an instant payment (pacs.008 or pacs.004). When ACWP is used in response to an instant payment, the FedNow Service settles the transaction with finality recording a Participant or Correspondent Master Account debit and credit to the Sender FI and Receiver FI.

Some Participants conduct real-time screening of transactions processed through the FedNow Service for legal or compliance reasons. If a Participant’s screening software generates a match that could indicate the identified recipient is not entitled or permitted to receive the payment, the Participant may respond with an Accept Without Posting (ACWP) transaction in response to a request for confirmation of the credit transfer message (pacs.008/004). As a result of its ACWP response, the Participant is relieved of its corresponding obligation to make funds immediately available to its customer, providing an opportunity for it to investigate.

The Federal Reserve Banks require a Participant using the ACWP response to reject the transaction (and return funds) or make funds available to the intended recipient by midnight Eastern Time of the next standard business day<sup>113</sup> (Monday through Friday, except holidays), unless the Participant continues to be concerned that the recipient is not entitled to receive the payment and taking either action would be impermissible under applicable law. In this case, the Federal Reserve Banks require the Participant to provide a status of pending (PDNG) response to the FedNow Service sender by the ACWP availability deadline. A status update also is required upon resolution of the Participant’s investigation and in response to inquiries from the FedNow Service sender.

111 See the Error and Warning Codes and Descriptions section for additional details.

112 See the Anti-Money Laundering and Sanction Compliance section for additional details.

113 The FedNow Service sends the pacs.008 to the FedNow Receiver for response (ACTC, RJCT, ACWP). If the FedNow Receiver responds with Accept Without Posting (ACWP) at 11:59 p.m. ET on a Wednesday (that is not a holiday), the FedNow Receiver has to investigate and resolve the concerns it had identified with the related pacs.008 by midnight ET on the next FedNow Service Funds Transfer Business Day (in this example, Thursday, that is not a holiday), unless the FedNow Receiver believes it would be or might be impermissible to reject or accept the Instant Payment Message under applicable law.

<!-- page 74 -->

## e. Payment Status Request

The payment status request (pacs.028) is used to inquire on the status of a previously sent message.<sup>114</sup> The pacs.028 can either be sent to the FedNow Service or to the Receiver FI.

When inquiring on a value message, a Participant should only send a pacs.028 after the payment timeout clock has elapsed plus a few additional seconds to allow for the message to complete processing. The FedNow Service rejects the pacs.028 if the payment status request is sent while the message is still in process or before the timeout clock expires.

If the Participant needs to retrieve details of the message, the Participant should use the Adhoc Query Tool or the Account Activity Details Report (AADR).

#### **Payment Status Request to the FedNow Service**

A pacs.028 can be sent by a Participant to the FedNow Service to inquire on the status of a previously sent pacs.008, pacs.004 or pacs.009. In addition, a pacs.028 can be sent by a Participant to the FedNow Service to inquire on the status of a previously received pacs.008 or pacs.004. The FedNow Service runs through validations of the pacs.028, which includes checking that the requesting FI was a party in the original message and that the original message was sent on the current or previous calendar day. After successful completion of the validations, the FedNow Service responds to the request with a pacs.002 within seconds.

In response to a pacs.028 sent to the FedNow Service, the pacs.002 response contains the status when the FedNow Service completed processing the payment message. For example, if a Receiver FI response to a pacs.008 message is Accept Without Posting (ACWP), and the FedNow Service settled the transaction and confirmed with status ACWP, then, this status is the FedNow Service response to the pacs.028, even if the Receiver FI in the meantime offered a subsequent status update (PDNG, BLCK, etc.).

#### **Payment Status Request to another Participant**

A pacs.028 can be sent to the Receiver FI to inquire on the status of a previously sent pacs.008, pacs.004 or pain.013. The Receiver FI should respond to a payment status request immediately.

In response to a pacs.028 sent to the Receiver FI, the pacs.002 or pain.014 response contains the latest status that the Receiver FI has. For example, if a pacs.008 message was accepted by a Receiver FI with an ACWP status, the follow-up status will either be PDNG, BLCK, RJCT or ACCC. If the Receiver FI cannot trace the payment for which a status update is requested, then the Participant should send a pacs.002 RJCT with reason code AG09 (Payment Not Received) or NARR (Narrative).<sup>115</sup>

114 Can only be used to inquire on the status of a value message or RFP.

> 115 Codes from the ISO 20022 externalized _StatusReason1Code_ list. For more information refer to the FedNow Service ISO 20022 Implementation Guide.

<!-- page 75 -->

# **15.1. Customer Credit Transfer (pacs.008)**

- **a. Overview**

- **b. How to Process a Customer Credit Transfer (pacs.008)**

## a. Overview

The Customer Credit Transfer message (pacs.008) is designed to send funds between financial institutions' end-user customers. To process a payment across the

FedNow Service, the Federal Reserve Banks transfer funds between Master Accounts of the Participants or Participants’ Correspondent.

- b. How to Process a Customer Credit Transfer (pacs.008)

Processing of pacs.008 occurs in four sequential stages. Steps within each stage are detailed below, along with expected outcomes, potential outcomes if

exceptions or errors occur,<sup>116</sup> and Participant system actions that can resolve the issues described.

#### **1. Validation Stage**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Sender FI**|<br>Sends the CCT<br>(pacs.008) to the<br>FedNow Service.<br>(See system and<br>message preparation<br>requirements in the<br>value messages<br>section of these<br>Operating Procedures.)|FedNow Service<br>receives pacs.008<br>from Sender FI.|FedNow Service does not receive pacs.008<br>from Sender FI.|Sender FI should wait a minimum of 25 seconds<br>from the payment message time stamp to inquire<br>about its status. This can be done by:<br>1.<br>Sending a payment status request to the<br>FedNow Service (pacs.028) or searching in<br>the FedNow interface Adhoc Query Tool<br>a.<br>Status is provided if the message was<br>received and processed by the FedNow<br>Service.<br>b.<br>If FedNow Service responds, “message<br>is not found,” Participant can resend the<br>message with the same message ID<br>used for the previously sent message.<br>c.<br>If FedNow Service does not respond,<br>check connection via Ping (admi.004)<br>message.<sup>117</sup><br>2.<br>If issuespersist,contact the Support Center.|
|**FedNow**<br>**Service**|Receives CCT<br>(pacs.008) message<br>from Sender FI and<br>runs through all|Message passes<br>all validations and<br>is sent to the<br>Receiver FI.|Message fails a validation. Depending on the<br>reason, the FedNow Service:<br>1. Rejects the message immediately and<br>sends a message reject (admi.002) with the<br>appropriate reason code to the Sender FI.|119<br>1.<br>Review the error code description.<br>2.<br>Correct the identified error to ensure<br>subsequent messages sent to the service<br>meet requirements.|

116 The list of exceptions is not exhaustive.

117 See the Participant Broadcast section for additional details.

119 See Error and Warning Codes and Descriptions section of these Operating Procedures.

<!-- page 76 -->

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
||applicable validations<br>listed below.||2. Continues processing through validations to<br>collect any additional errors. The FedNow<br>Service then sends a payment status<br>message (pacs.002) with the<br>consolidated<sup>118</sup>appropriate error reason<br>code(s).|3.<br>If needed, send a new message with a new<br>unique message ID.|

##### **Validations for Customer Credit Transfer**

- Valid message signature

- Valid message size

- XML syntax

- Authorized sender

- Confirm unique message ID

- FedNow Service ISO 20022 schema rules followed

- Sending and Receiving FIs are FedNow Participants

- Payment timeout clock has not been exceeded

- Message is not future dated

- Within Receiver FI reserved response time

- Within FedNow Service network transaction limit or Sender FI transaction limit, if configured to be less than the FedNow Service limit

- Receiver FI is active/signed on and profile is set to send/receive or receive only for CCT

- Sender FI is active and profile is set to send and receive CCT

- Sender and Receiver FIs have valid settlement relationships

- **_If enabled:_** _Negative list, account activity threshold and Correspondent net send limit check(s)_

#### **2. Response** **<u>Stage</u>**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Receiver FI**|<br>Receives and begins to<br>validate CCT<br>(pacs.008) message<br>from FedNow Service.|<br>Able to open and<br>read the pacs.008<br>from the FedNow<br>Service.|<br>Unable to validate the FedNow Service<br>message (e.g., unable to read, technical error).<br>Receiver FI sends message reject (admi.002)<br>to the FedNow Service.<sup>120</sup>|<br>Receiver FI:<br>1. Checks to ensure the FedNow Service public<br>keys list is up to date.<br>2. Responds to the message with the Message<br>Reject (admi.002) indicating the received<br>message was rejected.<br>3. If issuespersist,contact the Support Center.|
|**Receiver FI**|<br>Reviews message and<br>responds with:<br>• (ACTC) Accept<br>• (ACWP) Accept<br>Without Posting<br>• (RJCT) Reject|Receiver FI<br>indicates its<br>planned<br>acceptance by<br>sending a<br>payment status<br>report(pacs.002)|If the Receiver FI does not accept, the<br>Receiver FI could:<br>1. Indicate its planned rejection by sending a<br>payment status report (pacs.002) with code<br>RJCT to the FedNow Service along with the<br>reason for rejection. The FedNow Service|N/A|

118 The FedNow Service consolidates validation failures when possible.

120 Receiver FI should also call the Support Center with notification that it rejected with an admi.002. Initially, the FedNow Service does not respond to or process admi.002 messages sent from Participants.

<!-- page 77 -->

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
||<br>Receiver FI should be<br>prepared to send a<br>response to the<br>FedNow Service within<br>its configured reserved<br>response time.<br>Retains the pacs.008 to<br>use for reconciliation.|with code ACTC to<br>the FedNow<br>Service before the<br>payment timeout<br>clock expires.|<br> <br>then forwards the message rejection to the<br>Sender FI.<br>2. Send a payment status report (pacs.002)<br>with code ACWP to the FedNow Service to<br>indicate the CCT (pacs.008) requires further<br>investigation.<br>3. Not respond before the payment timeout<br>clock or allowable reserved time expires and<br>then the FedNow Service rejects the<br>payment.<br>The Receiver FI can send a reject message to<br>provide additional details, this is passed onto<br>the Sender FI.||

#### **3. Settlement Stage**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**FedNow**<br>**Service**|Processes pacs.002<br>from the Receiver FI<br>and runs through all<br>applicable validations.|Message passes<br>all applicable<br>validations.|<br>• Message (pacs.002) failed one or more of<br>the validations.<br>• Receiver FI receives a reject message<br>(admi.002) based on the failed error codes.|<br> <br> <br>If there is ample time remaining on the payment<br>timeout clock, the FedNow Service sends the<br>rejection message only to the Receiver FI to<br>provide the opportunity to:<br>•<br>Review failed validations.<br>•<br>Correct error(s).<br>•<br>Resend a valid pacs.002.<br>If there is not ample time remaining, the FedNow<br>Service sends a rejection message to both the<br>Sender FI and Receiver FI. If the Sender FI<br>wants to resend the message they must use a<br>unique message ID.|
|**FedNow**<br>**Service**|<br>Checks that the<br>payment timeout clock<br>has not expired for the<br>CCT (pacs.008).<br>**_Payment Timeout_**<br>**_Clock Stops_**|<br>FedNow Service<br>prepares to settle<br>transaction.|FedNow Service rejects Customer Credit<br>Transfer (pacs.008) due to timeout and sends<br>Payment Status Report (pacs.002) with<br>rejection code indicating the payment timeout<br>clock expiration to Sender FI and Receiver FI.|Sender FI should send a Customer Credit<br>Transfer (pacs.008) message with a new unique<br>message ID.|
|**FedNow**<br>**Service**|<br>Confirms settlement<br>relationships, assigns a<br>settlement date and<br>settles the transaction<br>by recording it.|The transaction<br>settles with finality<br>when the FedNow<br>Service records<br>the respective|<br>Unable to verify settlement relationship(s) and<br>sends pacs.002 with rejection code to Sender<br>FI and Receiver FI.|Sender and Receiver FI should use the FedNow<br>interface to confirm an accurate settlement<br>account is associated with the applicable RTN<br>within the message.|

© 2022-2025 Federal Reserve Banks. Materials are not to be used or shared without consent.

<!-- page 78 -->

|Master Account<br>debit and credit for|
|---|
|the Sender FI,|
|Receiver FI or|
|their respective|
|Correspondents.<br>121|

#### **4. Notification Stage (post-settlement)**

The table below outlines the notification stage for two separate scenarios – when the Receiver FI responded with “accept” or ““accept without posting” response to a

Customer Credit Transfer (pacs.008). _Each of these are separate flows._

|**Who**<br>**_Process if R_**<br>|**Required Steps**<br>**_(required unless_**<br>**_otherwise noted in_**<br>**_orange text)_**<br>**_eceiver FI Accepted (ACTC_**<br>|**If No Exceptions**<br>**Occur**<br>**_) pacs.008_**<br>|**If Exceptions Occur**<br>|**Action(s) to Correct Failure**<br>|
|---|---|---|---|---|
|**FedNow**<br>**Service**|Sends payment status<br>report (pacs.002) with<br>code ACSC, within<br>seconds, as<br>confirmation to Sender<br>and Receiver FIs<br>(acknowledgment to the<br>Sender FI and advice of<br>credit to the Receiver<br>FI).|<br>Sender FI and<br>Receiver FI<br>receive pacs.002<br>confirmation that<br>the Customer<br>Credit Transfer<br>settled.<br>The pacs.002 and<br>pacs.008 are both<br>used to reconcile<br>the transaction.|Sender or Receiver FI does not receive<br>pacs.002 message.|<br> <br> <br> <br>The Participant (either Sender or Receiver FI)<br>should wait a minimum of 25 seconds from the<br>payment message creation date/time stamp to<br>inquire about its status.<br>1.<br>Sending a payment status request to the<br>FedNow Service (pacs.028) or searching in<br>the FedNow interface Adhoc Query Tool.<br>a.<br>If message was received and processed<br>by the FedNow Service, a status is<br>provided.<br>b.<br>If no response from the FedNow Service,<br>check connection via Ping (admi.004)<br>message.<sup>122</sup><br>_2._<br>If issues persist, contact the Support Center.|
|**FedNow**<br>**Service**|**_If applicable and_**<br>**_enabled,_**<sup>**_123_**</sup>_sends_<br>_respective_<br>_Correspondent(s) an_<br>_account debit/credit_<br>_notification (camt.054)_|<br>Notifies<br>Correspondent in<br>real time that<br>respondent activity<br>settled in the<br>Correspondent’s<br>Master Account.|<br>Correspondent does not receive the camt.054.|Correspondent can look up settled messages in<br>the activity reports after end-of-day processing is<br>complete.|

121 Timing of debits and/or credits in the Master Accounts may lag payment settlement.

122 See the Participant broadcast section for additional details.

- 123 Only applicable for Correspondents.

<!-- page 79 -->

|**Who**|**Required Steps**<br>**_(required unless_**<br>**_otherwise noted in_**<br>**_orange text)_**|**If No Exceptions**<br>**Occur**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Sender FI**|<br>**_Best practice_: **_Upon_<br>_receipt of_<br>_acknowledgment_<br>_(pacs.002)_,_notify end_<br>_customer of successful_<br>_or unsuccessful_<br>_transaction._|End customer is<br>made aware of<br>status of the<br>payment transfer.|<br>End customer is not made aware of the status<br>of the payment.|N/A|
|**Receiver FI**|Upon receipt of advice<br>of credit (pacs.002) and<br>matching it to the<br>pacs.008, makes the<br>funds available to the<br>recipient<br>immediately.<sup>124</sup>|Funds are<br>available.|N/A|N/A|
||<br>**_Best practice:_**_Notify_<br>_recipient of funds_<br>_availability._|<br>Recipient is made<br>aware of transfer<br>and funds<br>availability.|Recipient is not made aware of the transfer<br>and funds availability.|N/A|
||<br>**_Best practice:_**_Send_<br>_payment status report_<br>_(pacs.002) with code_<br>_ACCC to the FedNow_<br>_Service indicating funds_<br>_have been made_<br>_available to the end_<br>_recipient (confirmation_<br>_of posting)._|<br>FedNow Service<br>receives pacs.002,<br>validates<br>message. If<br>successful,<br>provides status<br>update to Sender<br>FI.|FedNow Service is not aware that the funds<br>have been made available and therefore,<br>cannot inform Sender FI.<br>**-or-**<br>Message (pacs.002) fails validation.|<br>Receiver FI can:<br>1.<br>Review the error code description.<sup>125</sup><br>2.<br>Correct the identified error(s) to ensure<br>subsequent messages sent to FedNow<br>Service meet requirements.<br>3.<br>As needed, send a new message with a new<br>unique message ID.|
|**FedNow**<br>**Service**|If provided by Receiver<br>FI, delivers the<br>confirmation of posting<br>payment status report<br>(pacs.002) with code<br>‘ACCC’ to the Sender<br>FI regarding availability<br>of funds<sup>126</sup>.|FedNow Service<br>sends message to<br>the Sender FI that<br>recipient has<br>received funds<br>from the<br>transaction.|<br>Sender FI does not receive a message to<br>confirm funds were received.|N/A|

- 124 As soon as practicable, but no longer than a few seconds. 125 See Error and Warning Codes and Descriptions section of these Operating Procedures.

126 Can only happen if the Receiver FI has informed FedNow Service in step above.

<!-- page 80 -->

|**Who**<br>|**Required Steps**<br>**_(required unless_**<br>**_otherwise noted in_**<br>**_orange text)_**<br>|**If No Exceptions**<br>**Occur**<br>|**If Exceptions Occur**<br>|**Action(s) to Correct Failure**<br>|
|---|---|---|---|---|
|**Sender FI**|<br>**_Best practice:_**_Notify_<br>_end customer of_<br>_payment status after_<br>_receiving the final_<br>_confirmation of posting_<br>_(pacs.002) from the_<br>_FedNow Service._<sup>_127_</sup>|<br>End customer<br>knows recipient<br>received funds.|End customer is not aware of the completed<br>transaction and funds availability.|N/A|

|**Who**<br>**_Process if Re_**<br>|**Required Steps**<br>**_(required unless_**<br>**_otherwise noted in_**<br>**_orange text)_**<br>**_ceiver FI Responds with A_**<br>|**If No Exceptions**<br>**Occur**<br>**_ccept Without Post_**<br>|**If Exceptions Occur**<br>**_ing (ACWP)_**<br>|**Action(s) to Correct Failure**<br>|
|---|---|---|---|---|
|**FedNow**<br>**Service**|Sends payment status<br>report (pacs.002) with<br>code ACWP, within<br>seconds, as<br>confirmation to Sender<br>and Receiver FIs<br>(acknowledgment to the<br>Sender FI and advice to<br>the Receiver FI).|Sender FI and<br>Receiver FI<br>receive<br>confirmation that<br>the Customer<br>Credit Transfer<br>settled with a<br>status of ACWP.|Sender or Receiver FI does not receive<br>pacs.002 message.|<br> <br> <br> <br>The Participant (either Sender or Receiver FI)<br>can inquire on the status but should wait a<br>minimum of 25 seconds from the payment<br>message creation date/time stamp.<br>1.<br>Sending a payment status request to the<br>FedNow Service (pacs.028) or searching in<br>the FedNow interface Adhoc Query Tool<br>a.<br>If message was received and processed<br>by the FedNow Service, a status is<br>provided.<br>b.<br>If no response from the FedNow Service,<br>check connection via Ping (admi.004)<br>message.<sup>128</sup><br>2.<br>If issuespersist,contact the Support Center.|
|**Receiver FI**|Investigate CCT<br>(pacs.008) and provide<br>a status update<br>(pacs.002) (ACCC,<br>BLCK, RJCT, PDNG) to<br>the FedNow Service by<br>midnight (ET) of the|<br>FedNow Service<br>receives pacs.002,<br>validates message<br>and provides to<br>Sender FI for a<br>status update.|FedNow Service does not receive pacs.002 so<br>the Sender FI and customer are not aware of<br>transaction status.<br>**-or-**<br>Message (pacs.002) fails validation(s).|<br>Sender FI should submit a payment status<br>request (pacs.028) to the Receiver FI if it has not<br>received the status before the initial deadline.|

127 Can only happen if the Receiver FI has informed the FedNow Service in the step 2 lines above. 128 See Participant Broadcast for additional details.

<!-- page 81 -->

|**Who**|**Required Steps**<br>**_(required unless_**<br>**_otherwise noted in_**<br>**_orange text)_**|**If No Exceptions**<br>**Occur**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
||<br>next standard day (M-F,<br>except holidays).||||
|**Receiver FI**|<br>**_Applicable if a_**<br>**_payment status_**<br>**_request (pacs.028) is_**<br>**_sent by the Sender FI_**<br>Must respond to a<br>payment status request<br>(pacs.028) sent by the<br>Sender FI regarding a<br>Customer Credit<br>Transfer (pacs.008)<br>with a status of<br>‘ACWP.’|<br>FedNow Service<br>sends receipt<br>acknowledgement<br>(admi.007) to the<br>sender of<br>pacs.028 and<br>passes the status<br>update through to<br>the Sender FI.<br>Receiver FI<br>provides latest<br>status.|Receiver FI does not respond to pacs.028 and<br>the Sender FI is not aware of the status of the<br>transaction.|<br>Sender FI can submit another payment status<br>request (pacs.028) to the Receiver FI if it has not<br>received a response.|
|**Receiver FI**|After review is<br>complete, if the<br>Receiver FI accepts the<br>transaction, it sends<br>payment status report<br>(pacs.002) with code<br>‘ACCC’ to FedNow<br>Service.|Receiver FI makes<br>funds available to<br>end customer and<br>process above for<br>“accepted”<br>(ACCC) is<br>followed.|Receiver FI chooses to block the funds and<br>sends Payment Status Report (pacs.002) with<br>code ‘BLCK’ to FedNow Service.<br>-or-<br>Rejects transaction and sends Payment Status<br>Report (pacs.002) with code ‘RJCT’ to FedNow<br>Service.<br>-or-<br>Receiver FI never finalizes the ACWP status of<br>a transaction.|<br> <br>•<br>If Receiver FI blocks or rejects the pacs.008,<br>it should include justification reason in<br>pacs.002 message for Sender FI to review.<br>FIs can discuss as needed.<br>•<br>If Receiver FI rejects the pacs.008, it must<br>also return the funds. Funds should be<br>returned via a payment return (pacs.004)<br>message that includes reference to the<br>original Customer Credit Transfer (pacs.008)<br>message and justification.|

<!-- page 82 -->

# **15.2. Return Request (camt.056) and Payment Return (pacs.004)**

- **a. Overview b. Additional Details**

- **c. How to Process a Return Request d. How to Process a Payment Return**

## a. Overview

- The FedNow Service supports exception handling process to return funds from a previously received Customer Credit Transfer (pacs.008) or liquidity management transfer (pacs.009).

A Customer Credit Transfer (pacs.008) can be returned either when a FedNow Participant decides to honor a return request (camt.056) message or when the FedNow Participant cannot apply the funds it received, for example, when rejecting a payment after initially responding with an accept without posting status. If needed, a return request (camt.056) should be sent within 60 calendar days<sup>129</sup> from when the Customer Credit Transfer (pacs.008) settled. Once a payment return

(pacs.004) is initiated, the message follows the same end-to-end processing across the FedNow Service as a Customer Credit Transfer (pacs.008).

- A liquidity management transfer (pacs.009) can be returned if Participants determine it is necessary. When returning a settled LMT (pacs.009), a new LMT (pacs.009) is used.

Payment returns for funds initially sent via the FedNow Service should be returned via the FedNow Service to facilitate reconciliation processes. If the Participant decides to accept the return request, the return can either be for the full amount of the original payment received or a portion of it.

- b. Additional Details

#### **Eligible FedNow Service Participation Types**

To send a payment return, a Participant’s profile must be configured to include one of the below participation types:

- Customer Credit Transfer Send and Receive

- Customer Credit Transfer Receive Only

- If returning LMT – LMT Send and Receive

#### **Message Description Details**

The message descriptions below explain how payment return and return request messages work within the FedNow Service, including details on the functionality of message types related to the payment return process.

**Note:** Each of these messages are independent of one another. The Participant that sends the return request (camt.056) is responsible for appropriately referring to the original Customer Credit Transfer within the message.

|<br>**ISO 20022 Message**|<br>**Message Descriptions**|
|---|---|
|**Return request**(camt.056)|Participants use a return request to ask another Participant to return a portion or full amount of a previously settled Customer Credit|
||<br>Transfer (pacs.008) or LMT (pacs.009).|

129 Camt.056 messages used to report fraud or an RFP warranty breach are not subject to the 60-day guideline. Additional information on expectations for these use cases can be found in the Fraud Reporting and Request for Payment Warranties and Expectations sections, respectively.

© 2022-2025 Federal Reserve Banks. Materials are not to be used or shared without consent.

<!-- page 83 -->

|<br>**Return request response**<br>(camt.029)|<br>The FedNow Service<sup>130</sup>or Participant uses a return request response to communicate:<br>• Return request accepted (IPAY) and funds will be returned.<br>• Return request rejected (RJCR) and funds will_not_be returned.<br>• Return request pending investigation (PDCR) by the financial institution.<br>• Partially executed return request (PECR) where a portion of requested funds will be returned.|
|---|---|
|<br>**Payment return**(pacs.004)|<br>A Participant uses a payment return message to return funds of a previously accepted Customer Credit Transfer to another<br>Participant. Payment return can be used after accepting a return request or it can be initiated without first receiving a return request,<br>such as when a Participant cannot apply the funds it previously received (even if a return request was not received).|
|**Liquidity management**<br>**transfer**(pacs.009)|<br>To return a previously received LMT, a new LMT (pacs.009) must be sent instead of payment return message (pacs.004). The<br>Participant can reference the original pacs.009 in the End To End reference or in the remittance information.|

#### **Payment Return Value Limit Validation**

A payment return (pacs.004) is validated against the FedNow Service network limit. The payment return is not validated against the Participant’s value limit even if this is less than the network limit.

#### **Fraud Reporting with Return Request**

A return request (camt.056) message also can be used to report fraud. If a Participant sends an instant payment and later identifies fraud, it can send a camt.056 and include reason code FRAD. This message is processed as noted in Section C below and fulfills the FedNow Service fraud reporting requirement.<sup>131</sup> Camt.056 messages used to report fraud or an RFP warranty breach are not subject to the 60-day guideline.

#### **Return Request with RFP Warranty Claim**

If a reportable transfer is sent in response to a Request for Payment (RFP), and the return request is being sent to initiate a claim of breach of RFP warranty, the appropriate code for breach of warranty (WNTB) is used. In addition to the WNTB code,<sup>132</sup> use the fraud classifier code in the “Additional Information” element to indicate the type of suspected fraud and the suspicious actor, consistent with use of the “FRAD” code when reporting fraud on a customer credit transfer.<sup>133</sup>

#### **Response Time**

The table below outlines the strongly recommended response guidelines for messages related to the payment return process. This table does not include the required receipt acknowledgement (admi.007) that is sent by the FIs receiving the return request (camt.056) and return request response (camt.029). Participants should consider that the response times may differ if the Participant receiving the message is signed off or otherwise not able to respond due to maintenance or other conditions.

||**Return**|**Request & Response Ti**|**me Guidelines**|
|---|---|---|---|
|<br>**Participant Action**|**ISO 20022 Message**|**Response Code**|**Response Guideline**|
|<br>Participant sends return request|Return request<br>(camt.056)|N/A|A return request should be sent within 60 days of the credit transfer<br>settlement.|

> 130 A negative return request response is sent by the FedNow Service if the return request fails business validations.

> 131 See the Fraud Reporting section for additional details, including alternative options for reporting confirmed fraud. 132 See Request for Payment Warranties section for additional details.

> 133 See the Fraud Reporting section for additional details, including alternative options for reporting confirmed fraud.

<!-- page 84 -->

|<br>FI that receives the return request<br>should provide a response within<br>the given time frame to the FI that<br>sent the request.|Return request response<br>(camt.029)|<br> <br> <br>Return request accepted<br>-or-<br>(IPAY)<br>Partially executed return<br>request<br>(PECR)|(Final response) - As soon as possible, but no later than midnight(ET)<br>of the next standard business day (M-F, except holidays). Participant<br>should immediately:<br>1. Provide final response (either IPAY or PECR)<br>2. Simultaneously, initiate a payment return|
|---|---|---|---|
|||<br>Return request rejected<br>(RJCR)|(Final response) - As soon as possible, but no later than midnight<br>(ET) of the next standard business day (M-F, except holidays)|
|||<br>Return request pending<br>(PDCR)|(Initial response) - As soon as possible, but no later than midnight<br>(ET) of the next standard business day (M-F, except holidays)<br>• (Final response) - Final response to PDCR will be IPAY, PECR or<br>RJCR as soon as the FI has concluded the investigation for<br>further information, or within 10 standard business days (M-F,<br>except holidays)|

## c. How to Process a Return Request (camt.056)

This outlines the process for a return request (camt.056) and is followed by the return process in Section D below if the request was accepted.

Processing of return requests (camt.056) occurs in three sequential stages. Steps within each stage, expected outcomes and potential outcomes if exceptions or errors occur<sup>134</sup> are explained below. Return request is a nonvalue message, and Participant requirements are detailed in the nonvalue message section. Below is an example of a Participant that sent the Customer Credit Transfer (pacs.008) and later requests to have the payment returned by sending a return request (camt.056).

_Not included in the message flow_ : The FedNow Service sends a receipt acknowledgement (admi.007) to the FedNow Sender to acknowledge processing of specific nonvalue messages (including camt.029 and camt.056). Additionally, the Receiver FI is required to send a receipt acknowledgement (admi.007) to the Sender FI acknowledging the receipt of the nonvalue message (including camt.029 and camt.056).<sup>135</sup>

#### **1. Validation Stage**

|**Who**<br>|**Required Steps**<br>|**If No Exceptions**|**If Exceptions Occur**<br>|**Action(s) to Correct Failure**<br>|
|---|---|---|---|---|
|**Sender FI**|<br>Sends the return request<br>(camt.056) to the<br>FedNow Service,<br>including:<br>• Return request<br>Reason code.<br>• Message details for<br>the original Customer<br>Credit Transfer|FedNow Service<br>receives camt.056<br>from Sender FI.|FedNow Service does not receive camt.056<br>from Sender FI.|•<br>If the admi.007 is not received, the Sender<br>FI should resend the camt.056 .<br>•<br>If multiple admi.007 are not received,<br>Sender FI should check its connection to the<br>FedNow Service with a ping (admi.004).|

134 The list of exceptions is not exhaustive.

135 See the receipt acknowledgement (admi.007) section for additional details.

<!-- page 85 -->

||(pacs.008) or LMT<br>(pacs.009).||||
|---|---|---|---|---|
|<br>**FedNow**<br>**Service**|<br> <br>Receives return request<br>(camt.056) message<br>from Sender FI and runs<br>through all applicable<br>validations listed below.|<br>Message passes all<br>validations and is<br>sent to the Receiver<br>FI.|<br> <br> <br>Message fails validation. Depending on the<br>reasons, the FedNow Service:<br>1. Rejects the message immediately and<br>sends a message reject (admi.002) with<br>the appropriate reason code to the<br>Sender FI.<br>2. Continues processing through validations<br>to collect any additional errors. The<br>FedNow Service sends a negative return<br>request response (camt.029) with all<sup>136</sup><br>applicable error reason codes.|<br>The Participant should:<br>1.<br>Review the error code description.<sup>137</sup><br>2.<br>Correct the identified error(s) to ensure all<br>subsequent messages sent to FedNow Service<br>meet requirements.<br>3.<br>If needed, send a new message with a new<br>unique message ID.|

##### **<u><mark>Validations for Return Request</mark></u>**

- Valid Message Signature

- Valid Message Size  XML Syntax

- Authorized Sender

- Confirm Unique Message ID

 FedNow Service ISO 20022 Schema Rules followed

#### **<u>2. Response Stage</u>**

|<br>**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Receiver FI**|<br>Receives return<br>request (camt.056)<br>message from FedNow<br>Service and begins to<br>validate the message|<br>Able to open and<br>read the camt.056<br>from the FedNow<br>Service.|<br>Not able to validate message from FedNow<br>Service (unable to read, digital signature,<br>technical error, etc.).<br>Receiver FI sends message reject (admi.002)<br>138<br>to the FedNow Service.|<br>1. Ensure the Participant’s internal FedNow<br>Service public keys list is up to date.<br>2. Respond with a message reject (admi.002)<br>indicating the received message was rejected.<br>3. If issues persist, contact the Support Center.|
|**Receiver FI**|<br>Reviews message to<br>determine if it intends<br>to accept the message|<br>Sends FedNow<br>Service a return<br>request response<br>(camt.029) with<br>code**IPAY**<br>indicating it<br>intends to accept<br>the return<br>request.<br>**-or-**<br>Sends FedNow<br>Service a return<br>request response|<br> <br>Intends to reject return request (camt.056) and<br>responds to the FedNow Service with return<br>request response (camt.029) with code**RJCR**<br>to FedNow Service along with the reason for<br>rejection.<br>**-or-**<br>Return request (camt.056) requires further<br>review and responds to the FedNow Service<br>with return request response (camt.029) with<br>code**PDCR**to FedNow Service.|<br>N/A|

136 FedNow Service consolidates validation failures when possible.

137 See Error and Warning Codes and Descriptions section of these Operating Procedures. 138 Receiver FI should also call the Support Center with notification that it rejected with an admi.002. Initially, the FedNow Service does not respond to or process admi.002 messages sent from Participants. The FedNow Service anticipates being able to process the admi.002 message at a later date.

<!-- page 86 -->

|||<br>(camt.029) with<br>code**PECR**<br>indicating it<br>intends to<br>partially accept<br>the return<br>request.|||
|---|---|---|---|---|
|**FedNow**<br>**Service**|<br>Validate return request<br>response (camt.029)<br>from Receiver FI and<br>passes through to<br>Sender FI.|<br>Sender FI is<br>informed of the<br>status of the<br>return request.|<br> <br>Return request response (camt.029) fails<br>validations.<br>**-or-**<br>Sender FI does not receive the return request<br>response (camt.029).|<br> <br>If the request response (camt.029) fails<br>validations, the Receiver FI should:<br>1.<br>Review the error code description.<sup>139</sup><br>2.<br>Take necessary steps to correct the error<br>identified and ensure that all subsequent<br>messages sent to FedNow Service meet<br>requirements.<br>3.<br>Send a new message, as needed, with a new<br>unique message ID.<br>**-or-**<br>If the message receipt (admi.007) has been<br>received from the Receiver FI, the Sender FI<br>should wait for the receiving FedNow Participant<br>to respond with a camt.029 message indicating<br>their intention to either honor or reject the request<br>or communicate that a request is still pending. If<br>no response is received by midnight (ET) of the<br>next standard business day (M-F, except<br>holidays), then another return request (camt.056)<br>may be sent.|

#### **3. Payment Return Stage**

**_For the return request message flow, this stage is only applicable if the Receiver FI responded with IPAY or PECR._** If the Receiver FI intends to return the payment, they should initiate a payment return (pacs.004) message immediately. If the Receiver FI responded with reject (RJCR), then the Payment Return process has concluded at the Response Stage.

Payment returns for funds initially sent via the FedNow Service should be returned via the FedNow Service to facilitate reconciliation processes.

## d. How to Process a Payment Return (pacs.004)

Processing of payment returns (pacs.004) occurs in four sequential stages. Initiating and subsequent message flow for a payment return (pacs.004) follows the same end-to-end processing across the FedNow Service as a Customer Credit Transfer (pacs.008). See _How to Process a Customer Credit Transfer (pacs.008)_ for the steps, exceptions and Participant system actions that can resolve the issues described.

139 See Error and Warning Codes and Descriptions section of these Operating Procedures.

<!-- page 87 -->

# **15.3. Liquidity Management Transfer (Financial Institution Credit Transfer) (pacs.009)**

- **a. Overview b. Additional Details**

- **c. How to Process an LMT (pacs.009)**

## a. Overview

A Liquidity Management Transfer (LMT), also referred to as a Financial Institution Credit Transfer, is used to transfer funds between the Master Accounts or Correspondent account(s) of two FedNow Participants, or between a FedNow Participant’s Master Account and a joint account. Excess Balance Account (EBA) agents may also use LMTs to transfer funds between an EBA account and the EBA agent’s Master Account, in support of liquidity needs associated with instant payment activity.

## b. Additional Details

#### **Usage and Availability of LMT**

LMTs (pacs.009) are limited to transfer liquidity between FIs in support of liquidity needs associated with instant payments activity. The FI that is receiving the LMT (pacs.009) is not required to respond to the transfer with an accept or reject. They receive a pacs.009 when the payment has been settled in their Master Account, if the pacs.009 passes all FedNow Service validations.

Liquidity Management Transfers are allowed during specific windows.<sup>140</sup> The FedNow Service offers the option for FIs to participate in the FedNow Service for the sole purpose of supporting liquidity management transfers and funding or defunding Participants’ joint account.

#### **Joint Account Funding**

FIs who participate in a private-sector instant payment service backed by a joint account maintained by the Federal Reserve Banks may use the FedNow Service for sending and receiving LMTs to and from a Master Account or Correspondent account, and the joint account. The joint account agent needs to request the enablement of the liquidity management transfer feature of the FedNow Service to send, receive and settle LMT messages sent through the FedNow Service. FIs in the private-sector service need to enable the LMT Participation Type in their FedNow Service Participant Profile to receive or send and receive FedNow Service LMTs.

#### **Returning an LMT**

If a Participant needs to return a previously received pacs.009 the Participant must initiate a new pacs.009. This can be after receiving a return request (camt.056) or if the initial Receiver FI determines that the LMT must be returned. The Participant can reference the original pacs.009 in the End To End reference or in the remittance information.

#### **LMT Specific Risk Mitigant Controls**

   - Liquidity Management Transfer (LMT) Maximum Transaction Value Limit<sup>141</sup>

      - pacs.009 messages that contain a dollar value that exceeds the limit are rejected by the FedNow Service.

      - Participants can configure their maximum LMT limit to be less than the Network limit set by the FedNow Service.

- 140 See Network Limits section for additional details.

- 141 See Network Limits for LMT Maximum Transaction Value Limit.

<!-- page 88 -->

- LMT Cumulative Daily Limit.<sup>142</sup>

   - A cumulative daily value limit an FI is eligible to send via the FedNow Service. The limit is set by the Federal Reserve Banks and monitored for breaches of the daily cumulative limit on an ex-post basis. The cumulative daily value limit is based on the FedNow Service cycle day, not LMT hours.

## c. How to Process an LMT (pacs.009)

Processing of LMTs (pacs.009) occurs in three sequential stages. Steps within each stage are detailed below, along with a column with expected outcomes, potential outcomes if exceptions or errors occur,<sup>143</sup> and Participant system actions that can resolve the issues described.

**Note:** Unlike the process for Customer Credit Transfers, the FedNow Service does _not_ seek confirmation of Receiver FI’s intention to accept before settling an LMT. The FedNow Service delivers a pacs.009 to confirm processing and as an advice of credit to the Receiver FI.

#### **1. Validation Stage:**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Sender FI**|Sends the LMT<br>(pacs.009) to the<br>FedNow Service.<br>See system and<br>message preparation<br>guidelines in the value<br>messages section of<br>these Operating<br>Procedures.|FedNow Service<br>receives pacs.009<br>from the Sender<br>FI.|<br>FedNow Service does not receive pacs.009<br>from the Sender FI.|<br> <br> <br> <br> <br>The Sender FI should wait a minimum of 25<br>seconds from the payment message creation<br>date/time stamp to check message status by:<br>1.<br>Sending a payment status request to the<br>FedNow Service (pacs.028) or searching in<br>the FedNow interface Adhoc Query Tool<br>a.<br>If the message was received and<br>processed by the FedNow Service, a<br>status is provided.<br>b.<br>If the response message is not found,<br>the Participant can resend it with the<br>same message ID as the previously<br>sent message.<br>c.<br>If no response from the FedNow<br>Service, check connection via Ping<br>(admi.004) message.<sup>144</sup><br>2.<br>If issues persist, contact the Support<br>Center.|

> 142 See Network Limits for LMT Maximum Transaction Value Limit.

> 143 The list of exceptions is not exhaustive.

- 144 See the Participant broadcast section for additional details.

<!-- page 89 -->

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Service**<br>**FedNow**|Receives (pacs.009)<br>message from Sender<br>FI and runs through all<br>applicable validations<br>listed below.|Message passes<br>all validations and<br>is sent to the<br>Receiver FI.|Message fails a validation. Depending on the<br>reason, the FedNow Service:<br>1. Rejects the message immediately and<br>sends a Message reject (admi.002) with the<br>appropriate reason code to the Sender FI.<br>2. Continues processing through validations to<br>collect any additional errors. The FedNow<br>Service then sends a Payment Status<br>Message (pacs.002) with the<br>consolidated<sup>145</sup>error reason codes.|The Participant should:<br>1.<br>Review the error code description.<sup>146</sup><br>2.<br>Correct the identified error(s) to ensure<br>subsequent messages service meet<br>requirements.<br>3.<br>If needed, send a new message with a new<br>unique message ID.|

|**Validations for LMT**||
|---|---|
|Valid message signature|Within the FedNow Service transaction limit for LMT or the Sender FI transaction|
|Valid message size|limit for LMT if configured for less than the FedNow Service limit|
|XML syntax|Receiver FI is active and profile is set to Send and Receive or Receive Liquidity|
|Authorized sender|Management Transfers|
|Confirm unique message ID|Sender FI is active and profile is set to Send and Receive Liquidity Management|
|FedNow Service ISO 20022 schema rules followed|Transfers|
|Sending and Receiving FIs are Participants|Sender and Receiver FIs have valid settlement relationships|
|Payment timeout clock has not been exceeded|LMT is sent within the valid LMT window|
|Message is not future dated|**_If enabled:_**_Correspondent net send limit check_|

#### **2.** **<u>Settlement Stage</u>**

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**FedNow**<br>**Service**|<br>Confirms settlement<br>relationships, assigns a<br>settlement date and<br>settles transaction by<br>recording it.<br>**_Payment_**<br>**_Timeout Clock Stops_**|The transaction<br>settles with finality<br>when the FedNow<br>Service records<br>the debit and<br>credit to the<br>Sender FI and<br>Receiver FI<br>designated master|N/A|N/A|

145 FedNow Service consolidates validation failures when possible. 146 See the Error and Warning Codes and Descriptions section of these Operating Procedures.

<!-- page 90 -->

or joint accounts, respectively.<sup>147</sup>

#### **<u>3.</u> Notification Stage** **<u>(Post-Settlement)</u>**

|**Who**|**Required Steps**|**If No Exceptions**<br>**Occur**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**FedNow**<br>**Service**|<br>Sends Payment Status<br>Report (pacs.002) with<br>code ACSC, within<br>seconds, as<br>confirmation to Sender<br>FI and LMT (pacs.009)<br>to the Receiver FI.|Sender FI and<br>Receiver FI<br>receive pacs.002<br>and pacs.009,<br>respectively, from<br>the FedNow<br>Service.|Sender or Receiver FI does not receive<br>pacs.002 or pacs.009 messages from the<br>FedNow Service.|To inquire about the status of an LMT<br>(pacs.009), the Sender FI can send a payment<br>status request (pacs.028) but would receive a<br>response only after the payment timeout clock<br>has elapsed plus a few additional seconds to<br>allow for the message to complete processing.<br>The Receiver FI can use the Adhoc Query Tool<br>for details on the message or can contact the<br>Sender FI for additional information.|

147 Timing of debits and/or credits in the Master Accounts may lag payment settlement.

<!-- page 91 -->

# **16. Nonvalue Messages**

## a. Nonvalue Messages

The FedNow Service processes nonvalue messages that do not generate an accounting entry. Nonvalue messages include request for payment, request for information, request for return of funds, request for payment cancellation, and other administrative messages and can be sent from a Participant either to another Participant or to the FedNow Service. All ISO 20022 messages, including nonvalue messages, are subject to the FedNow Service ISO rules and guidelines, security procedures and processing standards. System preparation and compliance with ISO message requirements<sup>148</sup> apply to all Participants intending to send nonvalue messages to the FedNow Service.

148 See the FedNow ISO 20022 Messages section for details on requirements.

<!-- page 92 -->

# **16.1. Request for Payment (RFP) (pain.013)**

- **a. Overview b. Zero-dollar RFP**

- **c. RFP and RFP Cancellation Request Usage**

- **d. RFP Processing Recommended Response Time Guidelines**

- **e. How to Process an RFP f. How to Process and RFP Cancellation Request**

- a. Overview

A Request for Payment (RFP) allows a Participant, on behalf of itself or its end customer, to request a payment from another Participant or their end customer. If accepted, the Participant must initiate a Customer Credit Transfer (pacs.008). All Participants enabled for Customer Credit Transfers can send an RFP to a Receiver FI. The Receiver FI must have the appropriate FedNow Service participation type enabled to receive RFPs, i.e., Customer Credit Transfer Send and Receive with Receive Request for Payment and have the ability to present the RFP to the end customer.

b. Zero-dollar RFP

The zero-dollar RFP market practice provides end users (e.g., billers) an opportunity to assess other end users' (e.g., customers) readiness to receive and act upon RFPs prior to sending them actual RFPs. While it is not required, the use of zero-dollar RFP messages prior to sending regular RFPs is recommended to improve the overall biller/customer experience with RFP onboarding. The zero-dollar RFP market practice is based on the existing RFP message flow and uses a subset of the RFP (pain.013) and RFP response (pain.014) messages.<sup>149</sup>

The processing of a zero-dollar RFP is similar to processing RFPs, with some simplified steps. A few of the differences are listed below. For full details on the processing of zero-dollar RFPs, see the Zero-dollar RFP Market Practice Guide.<sup>150</sup>

1. Admi.007 messages: admi.007 is not required from the Receiver FI, but the FedNow Service will still send the admi.007 upon receipt of pain.013 and pain.014.

2. Recommended response timelines: Zero-dollar RFP response should be sent instantly (whereas the response to regular RFPs may depend on the requested execution date, among other things).

3. Message codes: Only two response codes are used for zero-dollar RFP responses: Accepted (ACTC) and Rejected (RJCT). FIs should not use the codes: Received (RCVD) and Presented (PRES) for Zero-Dollar RFPs, since the RFP is not actually presented to the end user.

- c. RFP and RFP Cancellation Request Usage

Below is a high-level description of RFP messages, potential use cases and message status codes.<sup>151</sup>

149 The FedNow Service applies the same validation for zero-dollar RFPs as for regular RFP messages. Absence or presence of elements that are required or not desired, respectively, from a zero-dollar RFP market practice or regular RFP message, will not cause the FedNow Service to reject the message.

- 150 The FedNow Service zero-dollar RFP market practice guide available on the MyStandards web portal.

- 151 See the FedNow Service ISO 20022 Implementation Guide for additional details.

- © 2022-2025 Federal Reserve Banks. Materials are not to be used or shared without consent. Page 92 |

<!-- page 93 -->

|**Message**|**RFP Message Description**|**Potential Usage**<sup>**152**</sup>|
|---|---|---|
|Request for payment<br>(RFP) (pain.013)|<br>Sender FI requests funds.|A Sender FI can initiate an RFP on behalf of itself or its end customer, which can be:<br>•<br>Individuals<br>•<br>Businesses<br>•<br>Government agencies<br>…for services that include:<br>•<br>Payment or repayment of a debt between two individuals<br>•<br>Bill pay<br>•<br>Tax or fee collection.<br>RFPs can request an immediate payment or payment in the future.|
|<br>RFP response (pain.014)|Receiver FI informs Sender FI about an RFP<br>message’s processing status.|RFP response options:<br>•<br>Received (RCVD): Confirms RFP was received by the Receiver FI.<br>•<br>Presented (PRES): RFP was presented to the end customer for response.<br>•<br>Accepted (ACTC): Forthcoming payment via Customer Credit Transfer<br>(pacs.008).<br>•<br>Rejected (RJCT): Account ineligible, an issue with the RFP or end customer<br>rejected/will not pay, etc.|

Below is a high-level description of RFP Cancellation Request messages, potential use cases and status codes.<sup>153</sup>

|**Message **|**RFP Cancellation Message Description**|<br>**Potential Usage**<sup>**154**</sup>|
|---|---|---|
|<br> <br>RFP cancellation request<br>(camt.055)|Sender FI asks to cancel a previously sent<br>RFP (pain.013).|An RFP cannot be changed. Instead, Sender FI must cancel the initial RFP and<br>submit a new RFP to address:<br>•<br>Duplicate RFP.<br>•<br>Error in initial RFP.<br>•<br>RFP is no longer applicable.<br>•<br>RFP was paid via another channel, etc.|
|RFP cancellation request<br>response<sup>155</sup>(camt.029)|<br>Receiver FI informs Sender FI about the<br>processing status of a previous RFP<br>cancellation request (camt.055).|RFP cancellation request response options:<br>•<br>Cancelled (CNCL): RFP was cancelled by Receiver FI.<br>•<br>Rejection of cancellation (RJCR): Either the RFP will be sent by the Receiver<br>FI, or the RFP was previously rejected.<br>•<br>Pending investigation (PDCR): Additional messages to follow.|

152 Not all inclusive.

153 See the FedNow Service ISO 20022 Implementation Guide for additional details.

154 Not all inclusive.

155 Participant can inquire about the status using an information request (camt.026). See the Information Request section for additional details.

<!-- page 94 -->

## d. RFP Processing Recommended Response Time Guidelines

|<br>**Key Term**<sup>156</sup>|**Description**|
|---|---|
|Expiry date|<br> <br>Indicates the date – or date and time (ET) – by which the end customer or Receiver FI should accept or reject the RFP. An expiration<br>date without a time has a default value of midnight ET on the specified date. This action is based on calendar date, not cycle day.<br>For example, an RFP with a requested expiry date of Friday, Oct. 15, the Receiver FI should allow the end customer to act upon the<br>RFP until 23:59:59 ET on Friday, Oct. 15. Note this date/time may be later than or equal to the requested execution date to<br>accommodate latepayments,for example.|
|Requested execution<br>date|<br>Indicates the date – or date and time (ET) – by which the end customer or Receiver FI should initiate the Customer Credit Transfer<br>(pacs.008), assuming the RFP was accepted. This action is based on calendar date, not cycle day. This is similar to the due date.|

Below, see guidelines for Participants to respond to RFP and RFP cancellation request messages. These guidelines are a strong recommendation for Participants responding to the indicated message. Response times may differ if the Participant receiving the message is signed off from the service or unable to respond due to maintenance or other conditions.

|||**RFP**<br> <br>|<br>**Response Time Guidelines**<br>|
|---|---|---|---|
|<br>**Participant Action**|**Message**|**Response**<br>**Code**<sup>**157**</sup>|**Recommended Response Time**|
|<br>Receiver FI provides an initial<br>RFP response to the Sender FI.<br>**_This optional step is_**<br>**_recommended_**|<br>Initial RFP<br>Response<br>(pain.014)|Received<br>(RCVD)|<br>• Immediately: Receiver FI should inform the Sender FI that the request for payment was<br>received.<br>• <sup>Follow up as soon as possible after status is determined: When the initial RFP response</sup><br>(pain.014) is RCVD, the Receiver FI should provide a status update to the Sender FI when<br>the Accepted (ACTC) or Rejected (RJCT) status is determined.<br>If automatically accepted: If automatic approval is enabled between the Receiver FI and its<br>customer, there is no need to include the interim received or presented responses.|
|||Presented<br>(PRES)|<br>•<br>As soon as possible: Receiver FI should inform the Sender FI once the RFP (pain.013) is<br>presented.<br>•<br>Follow up as soon as possible after status is determined: When the initial RFP response<br>(pain.014) is Presented (PRES), the Receiver FI should provide a status update to the<br>Sender FI when the Accepted (ACTC) or Rejected (RJCT) status is determined.<br>If automatically accepted: If automatic approval is enabled between the Receiver FI and its<br>customer, there is no need to include the interim received or presented responses.|
|Receiver FI provides a final RFP<br>response to the Sender FI.|Final RFP<br>Response<br>|Accepted<br>(ACTC)|Up to the RFP expiry date (pain.013), the Receiver FI must send the Customer Credit Transfer<br>(pacs.008) immediately or by the requested execution date.|
||(pain.014)|Rejected<br>(RJCT)|<br>• Immediately, if the Receiver FI is the rejecting party (include the reason code<sup>158</sup>).<br>• As soon as possible, if the Receiver FI’s end customer is the rejecting party (include reason<br>code).|

156 See the FedNow Service ISO 20022 Implementation Guide for additional details. 157 See the FedNow Service ISO 20022 Implementation Guide for additional details.

158 See the FedNow Service ISO 20022 specifications for a list of reason codes.

<!-- page 95 -->

||**RFP**|**Cancellatio**|**n Request Response Time Guidelines**|
|---|---|---|---|
|<br>**Participant Action**|**ISO 20022**<br>**Message**|**Response**<br>**Code**|**Recommended Response Time**|
|<br>Sender FI asks Receiver FI to<br>cancel a previous RFP.|RFP cancellation<br>request<br>(camt.055)|<br>N/A|A Sender FI can request an RFP cancellation if the payment has not been made.|
|Receiver FI provides an initial<br>response to the Sender FI.<br>**_This optional step is_**<br>**_recommended._**|Initial RFP<br>cancellation<br>request<br>response<br>(camt.029)|Pending<br>(PDCR)|Immediately: Receiver FI should inform the Sender FI that the request is being investigated.|
|Receiver FI provides a final<br>response to Sender FI that|Final RFP<br>cancellation|Cancelled<br>(CNCL)|Immediately or up to the requested execution date of the initial RFP (pain.013).|
|payment has been executed.|request<br>response<br>(camt.029)|Rejected<br>(RJCR)|•<br>Immediately on confirmation from the customer/Receiver FI.<br>•<br>Required if status is PDCR pending.|

## e. How to Process an RFP

Requests for payment and requests for payment response requirements are detailed in the nonvalue message section of these Operating Procedures.

_Not included in the message flow below_ : The FedNow Service sends a receipt acknowledgement (admi.007) to the FedNow Sender to acknowledge successful processing of specific nonvalue messages, including pain.013 and pain.014. Additionally, the Receiving FI is required to send a receipt acknowledgement (admi.007) to the FedNow Sender acknowledging the receipt of the nonvalue messages, including pain.013 and pain.014.<sup>159</sup>

|**1.**<br>**Sendi**|**ng and Validation Stage**|
|---|---|
|**Who**|**Required Steps**|
|**Sender FI**|<br>Sends the RFP (pain.013) to the FedNow Service.|
|**FedNow**<br>**Service**|1.<br>Receives RFP (pain.013) from the Sender FI and runs through all applicable validations listed below.<br>2.<br>If the message passes all validations, the pain.013 is sent to the Receiver FI.<br>3.<br>If the message fails validation, depending on the reason, the FedNow Service:<br>`o`<br>Rejects the message immediately and sends a Message Reject (admi.002) with the appropriate reason code to the Sender FI.|

159 See the receipt acknowledgement (admi.007) section for additional details.

<!-- page 96 -->

- Continues processing through additional validations to collect any additional errors and send a negative RFP Response (pain.014) <u>with the consolidated</u><sup>160</sup> <u>appropriate error reason codes.</u><sup>161</sup>

##### **Validations for RFP** **<mark>(p</mark> ain.013** **<mark>)</mark>**

- Valid message signature  Authorized sender

- Valid message size  Confirm unique message ID  XML syntax  FedNow Service ISO 20022 schema rules followed

#### **2. Response** **<u>Stage</u>**

|**Who**|**Required Steps**|
|---|---|
|**Receiver FI**|<br>1.<br>Receives the RFP (pain.013).<br>2.<br>Validates the message content based on the Receiver FI’s criteria. The Receiver FI can reject the message for technical or business reasons<br>(e.g., wrong account or invalid account number).<br>3.<br>Notifies the end customer of the RFP (pain.013) as soon as possible following the response time guidelines:<br>•<br>Respond to the Sender FI with an RFP response (pain.014) indicating the RFP (pain.013) has been received (RCVD).<br>**And (as separate message) / or**<br>•<br>Respond to the Sender FI with an RFP response (pain.014), including its Presented (PRES) status to indicate the end customer has<br>viewed the RFP.|
|**Receiver FI**<br>**_accepts the_**<br>**_RFP_**|1.<br>The end customer informs the Receiver FI that it accepts the RFP.<br>2.<br>The Receiver FI sends a pain.014 with the ACTC code to the FedNow Service.<br>3.<br>The pain.014 must pass all validations before the FedNow Service forwards it to the Sender FI.<br>4.<br>The Receiver FI prepares and sends the Customer Credit Transfer (pacs.008) to the Sender FI by midnight ET of the requested execution<br>date in the original RFP.<br>_This completes the RFP transaction. No further action is necessary on the pain.013 or pain.014 messages._|
|**Receiver FI**<br>**_rejects the_**<br>**_RFP_**|1.<br>The end customer informs the Receiver FI that it rejects the RFP.<br>2.<br>The Receiver FI sends a pain.014 with the RJCT code and reason code(s) to the FedNow Service.<br>3.<br>The pain.014 must pass all validations before the FedNow Service forwards it to the Sender FI.<br>_This completes the RFP transaction. Any additional discussion between the Sender and Receiver FI should occur offline._|

## f. How to Process an RFP Cancellation Request

- Requirements for RFP cancellation requests and RFP cancellation request response are detailed in the nonvalue message section.

- 160 The FedNow Service consolidates validation failures when possible. 161 See the Error and Warning Codes and Descriptions section for additional details.

<!-- page 97 -->

_Not included in the message flow below_ : The FedNow Service sends a receipt acknowledgement (admi.007) to the Sender FI to acknowledge successful processing of specific nonvalue messages, including camt.055 and camt.029. Additionally, the Receiver FI is required to send a receipt acknowledgement (admi.007) to the FedNow Sender acknowledging the receipt of the nonvalue message, including camt.055 and camt.029.<sup>162</sup>

#### **1.** **<u>Sending and Validation Stage</u>**

|**Who**|**Required Steps**|
|---|---|
|**Sender FI**|1.<br>The Sender FI or its end customer wants to cancel the RFP it initiated. Before sending a cancellation…<br>2.<br>The Sender FI should confirm the initial RFP (pain.013) has either:<br>•<br>Not been accepted or rejected by the Receiver FI or its end customer; status is either Received (RCVD) or Presented (PRES).<br>•<br>Been accepted by the Receiver FI (or end customer), but the subsequent Customer Credit Transfer (pacs.008) was not received.<br>3.<br>Sender FI verifies the expiry date has not elapsed or been exceeded, then sends an RFP cancellation request (camt.055) to the FedNow<br>Service.|
|**FedNow**<br>**Service**|1.<br>Receives an RFP cancellation request (camt.055) from the Sender FI and runs through all applicable validations listed below.<br>2.<br>If the message passes all validations, the FedNow Service sends the camt.055 to the Receiver FI.<br>3.<br>If the message fails validation, the FedNow Service:<br>`o`<br>Rejects the message immediately and sends a message reject (admi.002) with the appropriate reason code(s) to the Sender FI.<br>`o`<br>Continues processing through additional validations to collect any additional errors and send a negative RFP Cancellation Request<br>Response (camt.029) with the consolidated<sup>163</sup>appropriate error reason code(s).<sup>164</sup><br>|

##### **Validations for RFP Cancellation Re** **<mark>q</mark> uest** **<mark>(</mark> camt.055** **<mark>)</mark>**

- Valid message signature

- Valid message size  XML syntax

||Authorized sender|
|---|---|
||Confirm unique message ID|
||FedNow Service ISO 20022 schema rules followed|

#### **2. Response** **<u>Stage</u>**

|**Who**|<br>**Required Steps**|
|---|---|
|**Receiver FI**|1.<br>Receives the RFP cancellation request (camt.055).<br>2.<br>Verifies the initial RFP (pain.013) was not rejected or accepted – or if accepted, the subsequent Customer Credit Transfer (pacs.008) has not<br>yet been sent.|
||3.<br>It is recommended that the Receiver FI sends an RFP cancellation request response (camt.029) of pending (PDCR) if an immediate accept<br>(CNCL) or reject (RJCR) is not possible.|

- 162 See the receipt acknowledgement (admi.007) section for additional details.

- 163 The FedNow Service consolidates validation failures when possible. 164 See the Error and Warning Codes and Descriptions section for details on error codes.

<!-- page 98 -->

|**Receiver FI**<br>**_honors the_**<br>**_cancellation_**<br>**_request_**|The Receiver FI should:<br>1.<br>Cancel the original RFP (pain.013) it received.<br>2.<br>Send an RFP cancellation request response (camt.029) with a cancelled (CNCL) response code to the FedNow Service.<br>3.<br>If the message passes all validations, the FedNow Service forwards the camt.029 to the Sender FI.|
|---|---|
|**Sender FI**|1.<br>The Sender FI receives the RFP cancellation request response (camt.029) message with the RFP cancellation request response code CNCL<br>indicating the request was cancelled.<br>2.<br>The Sender FI should notify its end customer of the request status.<br>_No further action is needed._|
|**Receiver FI**<br>**_does not_**<br>**_honor the_**<br>**_cancellation_**<br>**_request_**|1.<br>The Receiver FI sends an RFP cancellation request response (camt.029) with a rejection (RJCR) response code to the FedNow Service<br>indicating the initial RFP cancellation request is rejected.<br>2.<br>If the message passes all validations, the FedNow Service forwards the camt.029 message to the Sender FI.|
|**Sender FI**|<br>1.<br>The Sender FI receives the RFP cancellation request response (camt.029) with the RFP cancellation request response code RJCR indicating<br>the request was rejected.<br>2.<br>The Sender FI should notify its end customer of the request status.<br>_Any additional discussion between the Sender and Receiver FI should occur offline. If the payment was sent, the Sender FI may use the payment_<br>_return (pacs.004) process to return the Customer Credit Transfer (pacs.008)._|

<!-- page 99 -->

# **16.2. Information Request (camt.026)**

- **a. Overview b. Additional Details**

- **c. Information Request Processing Recommended Response Time Guidelines d. How to Process an Information Request (camt.026)**

- a. Overview

An information request is used by a Sender FI, Receiver FI or on behalf of their end customer to communicate with another Participant for more information on an instant payment (pacs.008 or pacs.004) or an RFP (pain.013).

- b. Additional Details

#### **Information Request Overview and Usage**

Below is a high-level description of information request messages, potential use cases and message status codes.<sup>165</sup> Subsequent sections provide the more detailed message flow.

|**ISO 20022 Message**|**Message Descriptions**|<br>**Potential Usage**<sup>**166**</sup>|
|---|---|---|
|Information<br>Request (camt.026)|Receiver FI asks the Sender FI to provide further information<br>on a previously sent Customer Credit Transfer (pacs.008),<br>payment return (pacs.004) or RFP instruction (pain.013).|For a Customer Credit Transfer (pacs.008) or payment return (pacs.004),<br>the Receiver FI or end customer:<br>•<br>Responds with Accept Without Posting (ACWP) and needs more<br>information for further investigation due to legal or compliance<br>reasons.<br>•<br>Responds with accept (ACTC) but requires more information about the<br>payment source or amount.<br>For the RFP (pain.013), the Receiver FI or end customer:<br>•<br>Finds the payment request contains missing or incorrect information.<br>•<br>Requires further information on the payment amount or payment<br>request expiry date.<br>•<br>Requests an extension of the expiration date.|
|Information<br>Request Response<br>(camt.029)|<br>Sender FI informs the Receiver FI about the processing<br>status of a previously received information request<br>(camt.026) message.|Information request response options:<br>•<br>Pending (PDNG): Information request is being reviewed.<br>•<br>Payment instruction is duplicate (IDUP).<br>•<br>Additional information will be sent (INFO) in an additional payment<br>information message (camt.028)|

165 See FedNow Service ISO 20022 Implementation Guide for additional details.

166 Not all inclusive.

<!-- page 100 -->

|•<br>Payment initiated (IPAY)|
|---|
|•<br>No further information available (NINF)|

Additional Payment Sender FI provides additional information to the Receiver FI. Used to provide additional information to the Receiver FI before or at the Information same time as an information request response message (camt.029). (camt.028)

## c. Information Request Processing Recommended Response Time Guidelines

The table below outlines response guidelines for information request process messages. These guidelines are a strong recommendation for Participants responding to the indicated message. Participants should consider that the response time may differ if the Participant receiving the message is signed off from the service or not able to respond due to maintenance or other conditions.

||**Information Req**|**uest Response Time Guidelines**||
|---|---|---|---|
|<br>**Participant Action**|**ISO 20022 Message**|**Response Code**|**Response Guideline**|
|Sender FI provides initial response to<br>Receiver FI, if needed.|Initial information request<br>response<br>(camt.029)|Pending (PDNG)|As soon as possible, but no later than midnight (ET) of<br>the next standard business day (M-F, except holidays).<br>•<br>Update every five standard business days (M-F,<br>except holidays)until final response isprovided.|
|<br>Sender FI provides a response to the<br>Receiver FI.|Initial or final information<br>request response<br>(camt.029)|Additional information sent (INFO)<br>No further information available<br>(NINF)|<br>As soon as possible, but no later than midnight (ET) of<br>the next standard business day (M-F, except holidays).|
|||Duplicate payment (IDUP)||
|||<br>Payment initiated (IPAY)|<br>As soon as possible, but no later than midnight (ET) of<br>the next standard business day (M-F, except holidays).<br>•<br>In case of IPAY, a payment must be initiated<br>immediately.|
|Sender FI provides response to the<br>Receiver FI if camt.029 code INFO was<br>previously sent.|Additional Payment<br>Information (camt.028)|<br>Additional Information Sent<br>(INFO)|Simultaneously with the information request response<br>(camt.029).|

## d. How to Process an Information Request (camt.026)

Requirements for information request, information request response and additional payment information are detailed in the nonvalue message section.

<!-- page 101 -->

_Not included in the message flow below_ : The FedNow Service sends a receipt acknowledgement (admi.007) to the Sender FI to acknowledge successful processing of specific nonvalue messages, including camt.026, camt.029 and camt.028. Additionally, the Receiver FI is required to send a receipt acknowledgement (admi.007) to the FedNow Sender acknowledging the receipt of nonvalue messages, including camt.026, camt.029 and camt.028.<sup>167</sup>

|**1.**<br>**Send**<br>**Who**|**ing and ValidationStage**<br>**Required Steps**|
|---|---|
|**Receiver FI**|Sends an information request (camt.026) to the Sender FI to obtain more information about pacs.008, pacs.004 or pain.013 messages.|
|**FedNow**<br>**Service**|<br>1.<br>Receives information request (camt.026) from the Receiver FI and runs through all applicable validations listed below.<br>2.<br>If the message passes all validations, sends the camt.026 to the Sender FI.<br>3.<br>If the message fails validation, the FedNow Service rejects the message immediately and sends a message reject (admi.002) with the<br>appropriate reason code to the Sender FI.|

|**Validations for Information Request Messages**<br><br>Valid message signature|<br>Authorized sender|
|---|---|
|<br>Valid message size|<br>Confirm unique message ID|
|<br>XML syntax|<br>FedNow Service ISO 20022 schema rules followed|

|**2.**<br>**Respo**|**nse Stage**|
|---|---|
|**Who**|**Required Steps**|
|**Sender FI**|1.<br>Receives the information request (camt.026) from the Receiver FI.<br>2.<br>Notifies the end customer of the information request (camt.026).<br>3.<br>Responds to the Receiver FI with an information request response (camt.029) message with information request response codes.<br>4.<br>If the Sender FI responds with INFO, the information request response (camt.029) should be followed by an additional payment information<br>(camt.028) message with the details.<br>Note: If the Sender FI is unable to retrieve or find the message specified in the camt.026 using the message ID, the Sender FI should respond<br>with another camt.026 to explain that the message ID was not found and include the case identification of the original camt.026.|
|**FedNow**<br>**Service**|1.<br>Receives the information request response (camt.029) from the Sender FI and runs through all applicable validations (see above).<br>2.<br>If the message passes all validations, the camt.029 is sent to the Receiver FI.<br>3.<br>If the message fails validation, the FedNow Service rejects the message immediately and sends a message reject (admi.002) with the<br>appropriate reason code to the Sender FI.|
|**Receiver FI**|1.<br>The Receiver FI and end customer determine action based on information received from the Sender FI.<br>2.<br>A Receiver FI can reach out to the Sender FI offline for more information.|

167 See the receipt acknowledgement (admi.007) section for additional details.

<!-- page 102 -->

# **16.3. Account Credit/Debit Notification (camt.054)**

- **a. Overview**

- **b. How to Process an Account Credit/Debit Notifications (camt.054)**

- a. Overview

The FedNow Service offers account debit/credit notifications<sup>168</sup> on an opt-in basis for Correspondents that have enabled a Participant Profile. The FedNow Service uses an account credit/debit notification (camt.054) message to provide these Correspondents with real-time notice of a value payment (pacs.008, pacs.009, pacs.004) that was processed and settled by the FedNow Service. If the Correspondent enables the account credit/debit notification option, the Correspondent may permit up to two Connection Parties per Participant Profile to receive the credit/debit notifications.

The credit/debit notification (camt.054) shows settlement of funds. Transactions that are rejected and not settled do not generate a credit/debit notification (camt.054), nor will the transaction be included in Correspondent activity details/totals reports, as it has not been settled in the Master Account.

b. How to Process an Account Credit/Debit Notifications (camt.054)

The table below depicts the message flow of an account debit/credit notification via a one-way message from the FedNow Service directly to a Correspondent, as well as ways the Participant’s system can resolve issues.

|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions**<br>**Occur**|**Action(s) to Correct Failure**|
|---|---|---|---|---|
|**Correspondent**|<br>Within the FedNow Service profile, enable<br>credit/debit notifications (camt.054) to<br>support reconciliation of respondents’<br>activity.|Correspondent receives<br>notifications for each credit or<br>debit transaction settled across<br>the FedNow Service for activity<br>on its respondents’RTNs.|No<br>notifications<br>are received.|<br>Confirm the credit/debit notifications<br>(camt.054) service is enabled for the<br>desired respondent RTN via the<br>correspondent’s Participant Profile<br>settings and permissions.|
|**Respondent**|Sends or receives an instant payment<br>message (pacs.008 or pacs.004) or a LMT<br>(pacs.009) to be processed via the FedNow<br>Service.|The FedNow Service processes<br>and completes settlement of the<br>transaction.|N/A|N/A|
|**FedNow Service**|Settles the transaction and notifies both the<br>Sender and Receiver FIs of the transaction<br>settlement.|<br>The respondent receives the<br>payment status notification<br>(pacs.002 or pacs.009).|N/A|N/A|
||<br>Sends the Correspondent an account debit<br>credit notification (camt.054 with<br>identification ADCN) to confirm funds<br>settlement, but not to indicate ACSC or<br>ACWP status.|<br>Correspondent receives the<br>camt.054.|Correspondent<br>does not<br>receive the<br>notification.|Confirm the credit/debit notifications<br>(camt.054) service is enabled for the<br>respondent/Correspondent<br>settlement relationship via their<br>FedNow Service Participant Profile<br>settings and permissions.|

168 Also referred to as correspondent notifications.

<!-- page 103 -->

# **17. Reports and Reconciliation**

## a. System Preparation for Sending Report Requests

The FedNow Service provides reports about RTN activity, including value and nonvalue messages. Reports can be retrieved via ISO 20022 messaging or the FedNow interface.

All ISO 20022 messages, including reporting messages, are subject to FedNow Service ISO rules and guidelines, security procedures and processing standards. System preparation applies to all Participants intending to send or receive FedNow Service reporting messages and therefore, must be implemented before sending or receiving messages. This includes following the requirements for all ISO 20022 messages<sup>169</sup> and additional reporting message requirements:

- Include the appropriate report identification code to ensure the FedNow Service responds with the appropriate report.

|**Code**|**Participant Report Name**|**Code**|**Correspondent Report Name**|
|---|---|---|---|
|**ABAR**<br>**AATR**<br>**AADR**<br>**IATR**|•<br>Account balance report<br>•<br>Account activity totals report<br>•<br>Account activity details report<br>•<br>Intraday activity totals report|**CATR**<br>**CADR**<br>**CITR**|<br> <br>•<br>Correspondent activity totals report<br>•<br>Correspondent activity details report<br>•<br>Correspondent intraday totals report|

-

   - Identify single or multiple RTNs for the requested report.

- For an account balance report, identify the type of account, such as master (M) or single routing number (S).

- Identify who is requesting the report:

   - Account owner.

   - Service Provider on behalf of a Participant.

   - Correspondent on behalf of itself.

   - Correspondent on behalf of a respondent.

- Identify FedNow Service cycle day or range of dates for the activity totals/activity details report.

169 See the FedNow ISO 20022 Messages section for details on requirements.

<!-- page 104 -->

# **17.1. FedNow Service and Accounting Reports**

- **a. Overview b. Additional Details**

- **c. List of Available Reports (FedNow Service and Accounting) d. How to Initiate a FedNow Service Report Request (camt.060)**

- a. Overview

The FedNow Service provides reports so Participants can reconcile their FedNow Service activities. Participants must monitor their balances to ensure appropriate funding because the FedNow Service does not check balances before processing transactions. Correspondents also can receive reports on their respondents’ activities.

All reports can be requested via camt.060 messages, and reports are provided via camt.052 messages. Reports with the same information contained in the camt.052 message can be accessed via the FedNow interface. Four report categories support reconciliation of FedNow Service activity: FedNow Service reports, Correspondent reports, Adhoc Query Tool, and Accounting reports (which include FedNow account activity). Report access limitations via ISO messaging and the FedNow interface are based on Connection Party permissions.

## b. Additional Details

#### **Seven-day Accounting and Reconciliation**

The FedNow Service operates on a seven-day accounting model, including weekends and holidays. Individual FIs are not required to adopt this model _._ Reports provided by the FedNow Service and accounting aid in account reconciliation.

#### **Receiving FedNow Service Reports at EOD or On Demand**

Participants may choose to receive account activity totals (AATR), account activity details (AADR), Correspondent activity totals (CATR) and/or Correspondent activity details (CADR) reports automatically at the end of the day via the FedNow interface setting. Account balance (ABAR), intraday activity totals (IATR) and Correspondent activity totals (CITR) reports can be requested intraday using ISO 20022 messaging (camt.060). Reports can be downloaded via the FedNow interface.<sup>170</sup> Account balance can also be retrieved via API request.<sup>171</sup>

Only Participants that have the setting enabled and have an active profile will receive EOD reports automatically. If the setting is enabled to receive EOD reports, or if a Participant requests an intraday report and the Participant has had no activity on the FedNow Service for a given cycle day, a report is generated with zeroes in all fields.

#### **Access to FedNow Service Reports**<sup>**172**</sup>

Access to Account Balance Report (Camt.052 (ABAR) or API) is available for master/primary account or subaccount. All other FedNow Service Reports are available to all account types.

- 170 See FedNow interface How-To Guide for additional details.

- 171 See the FedNow Service Technical Specifications, including the REST API Technical Documentation, available on the FedNow DevRel resource.

- 172 Reference the Participant Profile section for additional details.

<!-- page 105 -->

Participants may view their own account activity and that of RTNs associated with their accounts. In order to receive a report, the Participant must have Connection Party permissions related to request origination and/or EOD report receiving enabled.

- A FedNow Participant Profile with multiple Connection Parties (owned by different Service Providers) may choose to allow multiple Service Providers report access. The reports include all activity for the Participant Profile (RTN), not specific to the activity through one Connection Party as reports are filtered at the Participant level and not by Connection Party.

- A Connection Party mapped to multiple Participant Profiles can obtain activity reports for all Participant Profiles that have enabled the permission for the Connection Party.

When requesting a report via ISO message for an RTN without permissions enabled, the request is rejected. If requesting for multiple RTNs and some have permissions enabled, the reports are provided for the permissioned RTNs only.

Correspondents with a FedNow Participant Profile may receive account balance reports (camt.052) on demand and can automatically receive end-of-day Correspondent activity totals and activity detail reports, if enabled. Correspondents may choose to establish a settlement-only Participant Profile for the sole purpose of accessing these reports. Correspondents also may enable real-time credit/debit notifications (camt.054) for near-real-time reconciliation. Correspondents that do not have a Participant Profile or are not connected to the FedNow Service only receive reports related to FedNow Service activity for their respondent(s)’ activity via Accounting Reports.

#### **Account Activity Details Report Delivery via ISO Messaging**

The Account Activity Details Report includes the transaction level information per RTN. The specifications for this report call for pagination.

- Currently, pagination for the details report is not available. Until pagination is available, the details report follows the below:

   - The AADR is provided as one page in an ISO message (camt.052), regardless of message count.

   - If an RTN has more than 15,000 messages in the cycle day, the details report is not available via ISO messaging (either at EOD or by request).

      - If the Participant is enabled to receive the report automatically and it is over 15,000 messages, the report is not delivered.

      - `o` If the Participant sends an ISO camt.060 request for the report and the report is over 15,000 messages, the request is rejected with a message reject (admi.002) and error code E301.

   - If an RTN has more than 15,000 messages in the cycle day, the full report can be downloaded via the FedNow interface.

#### **Obtaining Historical FedNow Service Reports**

Historical FedNow Service reports can be obtained via the account activity report request (camt.060 with code AATR, AADR, CATR, CADR) for the previous 90 cycle days.

The Adhoc Query Tool in the FedNow interface provides some details for historical messages for the previous seven cycle days.

If an AATR or AADR report request includes multiple dates or RTNs, the FedNow Service provides individual reports by RTN for each cycle day.

- Guidelines for requesting historical account activity totals or detail reports for a specific date or range of dates:

|**Reporting Request**|**Result**|
|---|---|
|1.<br>Request sent when the profile is active for cycle day(s) reports when the|Separate report is sent for each cycle day.|
|<br>Participant Profile was active and had FedNow Service activity.||

<!-- page 106 -->

|2. Request sent when the profile is active for a cycle day(s) report when the<br>Participant Profile was active status but did not have FedNow Service activity.|Separate report for each cycle day reflects zeroes in all fields.|
|---|---|
|3. Request sent when the profile is active, but for cycle day(s) when the<br>Participant Profile was in inactive, pending activation, suspended or<br>deactivated.|Separate report for each cycle day reflects zeroes in all fields.|
|4. Request sent when the profile is active, for cycle days that include dates<br>when the Participant Profile was active and other dates when it was inactive,<br>pendingactivation, suspended or deactivated.|Separate report for each cycle day, report has zeroes in all fields if no<br>activity or profile status for day is inactive, pending activation, suspended<br>or deactivated.|

#### **Accounting Reports**

Appropriately credentialed Participants may access information about their FedNow Service activity via Accounting Reports offered through Account Management Information (AMI) with proper credentialing. For further information, see the <u>Account Management Guide</u> on <u>FRBservices.org.</u>

#### **FedNow Service Reporting During Cycle Day Rollover**

Participants or their Service Providers may request account balances and FedNow Service intraday activity totals at any time. When the cycle day rolls to a new cycle day at approximately 7:01 p.m. ET, a provisional balance for the account balance report may be provided until accounting has completed its end-of-day cycle process. On non-standard business days, such as weekends and holidays, the provisional balance remains until the next standard business day.

The FedNow Services adheres to daylight saving time, impacting the timing of cycle day rollover and related EOD reporting activities, when applicable. The time stamps used in the various messages originated by the FedNow Service always contain the offset from UTC, making easier for Participants to properly identify the time stamp.

#### **Real-Time Notifications**

Immediate reconcilement functions are supported by real-time advices, acknowledgments and notifications of credit/debit activity using the below. When Participants receive these, they must validate that the message ID is unique.<sup>173</sup>

   - For instant payments (pacs.008 and pacs.004) - advice of credit and acknowledgments (pacs.002).

   - For liquidity management transfer – acknowledgment (pacs.002) and liquidity management transfer (pacs.009).

   - For Correspondents - Credit/debit notifications (camt.054) show respondent settlement activity<sup>174</sup> for both instant payment and LMT.

- 173 See Duplicate Messages in FedNow ISO 20022 ISO Messages section for additional details. 174 See Account Credit Debit Notification section for additional details.

<!-- page 107 -->

## c. List of Available Reports (FedNow Service and Accounting)

|**Report Name**<br>**FedNow Service Repo**|<br>**Default FedNow Profile**<br>**Setting**<br>**rts**<br>Available via Accoun|<br>**Reporting**<br>**Availability**<br>t Report Request (c|**Report Details**<br>amt.060) or the FedNow interface|
|---|---|---|---|
|Account Balance<br>Report ((camt.052) or<br>API)<br>Report code: ABAR|N/A|<br>Intraday by<br>request<br>Download PDF<br>via the FedNow<br>interface|<br>Data for each RTN is provided in real time at a summary level, including account<br>balance and related information for the Master Account RTN and subaccount(s).<br>This report includes balance information for:<br>• FedNow Service<br>• Fedwire Funds Service<br>• Fedwire Securities Service<br>• National Settlement Services<br>• Prefunded ACH<br>• All other activity settling in the account<br>Account balance reports are not available to Service Providers or subaccount holders<br>unless the accounting form is completed to grant affiliate access to the Master Account.|
|Account activity totals<br>report (camt.052)<br>Report code: AATR|Enabled for automatic<br>end-of-day distribution<br>by default; can be<br>disabled by Participants<br>and/or Service<br>Providers.|Generated after<br>cycle day<br>rollover and<br>typically<br>distributed by<br>7:30 p.m. ET<br>(unless the cycle<br>date is<br>extended)<br>Download XML,<br>CSV or PDF via<br>the FedNow<br>interface|Data is at a summary level per RTN.<br>Account activity totals reports include both value messages and nonvalue messages.<br>Account activity totals report data elements:<br>• Total debit amount accepted<br>• Total number of debit transactions accepted<br>• Total number of value messages rejected<br>• Total credit amount accepted<br>• Total number of credit transactions accepted<br>• Total number of rejected value messages sent<br>• Value messages include:<br>•<br>Instant payments (pacs.008 and pacs.004)<br>•<br>LMT (pacs.009)|
|Intraday account<br>activity totals report<br>(camt.052)<br>Report code: IATR|N/A|<br>Intraday by<br>request<br>Download XML,<br>CSV or PDF via<br>the FedNow<br>interface|• Total number of nonvalue messages received<br>• Total number of nonvalue messages sent<br>• Nonvalue messages include:<br>•<br>Return request (camt.056) and return request response (camt.029)<br>•<br>RFP (pain.013) and RFP response (pain.014)<br>•<br>RFP cancellation request (camt.055) and RFP cancellation request (camt.029)<br>•<br>Information request (camt.026) and information request response (camt.029)<br>•<br>Additional payment information (camt.028)|

<!-- page 108 -->

|Account activity<br>details report<br>(camt.052)<br>Report code: AADR|Disabled for automatic<br>end-of-day distribution<br>by default; can be<br>enabled by Participants<br>and/or Service<br>Providers.|Generated after<br>cycle day<br>rollover and<br>typically<br>distributed by<br>9:00 p.m. ET<br>(unless the cycle<br>date is<br>extended)<br>Download XML<br>via the FedNow<br>interface|Data is at the transaction level per RTN. Includes successfully processed and rejected<br>messages within the cycle day.<br>Includes both value messages and nonvalue messages**.**Value messages and nonvalue<br>messages are the same as in the account activity totals report:<br>• Message identification<br>• Message type<br>• Creation date/time<br>• Business processing date/time<br>• Acceptance date/time<br>• Instructing agent<br>• Instructed agent<br>• Amount<br>• Message status<br>• Additional information<sup>175</sup>|
|---|---|---|---|
|Correspondent<br>account activity totals<br>report (camt.052)<br>Report code: CATR|<br>Enabled for automatic<br>end-of-day distribution<br>by default; can be<br>disabled by Participants<br>and/or Service<br>Providers.|Generated after<br>cycle day<br>rollover and<br>typically<br>distributed by<br>7:30 p.m. ET<br>(unless the cycle<br>date is<br>extended)<br>Download XML,<br>CSV or PDF via<br>the FedNow<br>interface|<br>Correspondents can receive a Correspondent account activity totals report with all their<br>respondent RTN totals:<br>•<br>Sub-totaled by each direct respondent RTN.<br>•<br>Includes only the value messages that were successfully settled in<br>the Correspondent’s account.<br>Correspondents can request either their own activities report (AATR/IATR) or<br>respondents’ reports (CATR/CITR) using the account report request message<br>(camt.060) or via the FedNow interface. If requesting for respondent’s activity, the report<br>includes activity for all respondents. If Correspondents have enabled automatic end-of-<br>day distributions, they receive both AATR and CATR reports.|
|Correspondent<br>intraday account<br>activity totals report<br>(camt.052)<br>Report code: CITR|N/A|<br>Intraday by<br>request<br>Download XML,<br>CSV or PDF via<br>the FedNow<br>interface||

> 175 For Participants using the negative list, the additional information field shows fraud rejection codes (F002, F101, F008, F009) or a timeout warning code (F004, F010, F011). See Fraud Mitigation Tools section for more information.

<!-- page 109 -->

|Correspondent<br>account activity<br>details report<br>(camt.052)<br>Report code: CADR<br>**Accounting Reports**<br>For details on how to|Disabled for automatic<br>end-of-day distribution<br>by default; can be<br>enabled by Participants<br>and/or Service<br>Providers.<br> <br>access these reports,see t|Generated after<br>cycle day<br>rollover, and<br>typically<br>distributed by<br>9:00 p.m. ET<br>(unless the cycle<br>date is<br>extended)<br>Download XML<br>via the FedNow<br>interface<br>he Account Manage|Report contains the same account information as the Participant report above, except it<br>only includes value messages that were successfully settled within the Correspondent’s<br>account. Includes an individual report for each Correspondent/Respondent RTN<br>relationship.<br>Correspondents may request reports on their own activities (AADR), reports for all<br>their respondents (CADR) or a single respondent’s report (CADR) using the account<br>report request message (camt.060) or FedNow interface. If a Correspondent has<br>automatic end-of-day distribution enabled, they receive their AADR and all their<br>respondents’ CADR.<br>ment Guideon FRBservices.org**_._**|
|---|---|---|---|
|Daily statement of<br>account|Automatically provided<br>to Master Accounts;<br>Non-Account Holders<br>(including Subaccounts<br>and Other Secondary<br>RTNs) must subscribe<br>via the Accounting<br>Information Services<br>(AIS)form.||• Available to Master Account holders and subscribing non-account holders.<br>• Provides summary debit and credit totals (for all services) at the transaction code<br>and RTN level (e.g., by their own, subaccount RTNs, other secondary RTNs<br>(OSRTNs) and respondent RTNs.|
|Financial institution<br>reconcilement data<br>file<br>FIRD file|Must subscribe to<br>receive. In addition,<br>must request to have<br>FedNow Service detail<br>included.||<br>• Available to subscribing Master Account holders.<br>• Allows automation of internal reconcilement and posting functions for Participants’<br>convenience.<br>• Designed to interface with an institution’s internal accounting system.<br>• Includes all transaction data in:<br>• Daily statement of account<br>• Fedwire Funds<br>• Fedwire Securities<br>• FedNow Service details can be included by subscription.|
|Statement of<br>account<br>spreadsheet file<br>SASF|Must subscribe to<br>receive. In addition,<br>must request to have<br>FedNow Service detail<br>included.||• Available to subscribing Master Account holders.<br>• Statement provided in spreadsheet format to assist with reconcilement functions.<br>• Includes:<br>• Credit/debit activity posted by Federal Reserve Banks<br>• Detailed information about transactions for Master Accounts<br>• Respondent activity for Correspondent FIs<br>• Fedwire Funds, Fedwire Securities and FedNow Service details can be included<br>within subscription|

<!-- page 110 -->

## d. How to Initiate a FedNow Service Report Request (camt.060)

While FedNow Service reports vary in their timing, content and purpose, report requests and retrieval offer similar message flow and issue resolutions:

|**1.**<br>**Sendin**|**g and Validation Stage**||||
|---|---|---|---|---|
|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions Occur**|**Action(s) to Correct Failure**|
|**Sender FI**|<br>Sends the report request (camt.060) <br>to the FedNow Service.|FedNow Service<br>receives request<br>with all necessary<br>details.|Request cannot be processed due to missing<br>or incorrect details.|1.<br>Review the error code<br>description.<sup>176</sup><br>2.<br>Correct the identified error(s) to<br>ensure all subsequent|
|**FedNow**<br>**Service**|Receives ) message from Sender FI <br>and runs through all applicable<br>validations listed below.|<br> Message passes<br>all validations.|<br>Message fails validation. The FedNow Service<br>rejects the message immediately and sends a<br>Message Reject (admi.002) with the<br>appropriate reason code to the Sender FI.|messages sent to FedNow<br>Service meet requirements.<br>3.<br>If needed, send a new<br>message.|

**Validations for Account Re** **<mark>p</mark> ort Re** **<mark>q</mark> uest** **<mark>(</mark> camt.060** **<mark>)</mark>**

- Valid message signature  FedNow Service ISO 20022 schema rules followed

- Valid message size  Valid reporting period, as applicable  XML syntax  Valid profile status  Authorized sender

|**2.**<br>**Respo**|**nse Stage**||||
|---|---|---|---|---|
|**Who**|**Required Steps**|**If No Exceptions**|**If Exceptions**<br>**Occur**|**Action(s) to Correct Failure**|
|**FedNow**<br>**Service**|The FedNow Service delivers the requested<br>camt.052 report with corresponding report code<br>Report options.|Report(s) is received by<br>Participant within<br>seconds.|Report(s) is not<br>received by<br>Participant.|<br>The Participant should send a new request<br>or can download the report via the FedNow<br>interface.<br>Note: If the request includes multiple<br>historical reports, response from the<br>FedNow Service could take longer.|

176 See the Error and Warning Codes and Descriptions section.

<!-- page 111 -->

# **17.2. Adhoc Query Tool**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 112 -->

# **Appendix**

- **a. Consolidated Response Times b. Support**

- **c. Network Limits**

- **d. Error and Warning Codes and Descriptions**

- **e. FedNow Service Required Test Cases for Certification f. FedNow Service ISO Messaging Charts**

- **g. Service Level Expectations**

# **A. Consolidated Response Times**

This section provides a consolidated view of the required and recommended response times for Participants on the FedNow Service. Information below is also included in the corresponding sections.

Below are message response requirements. The requirements are enforced by the FedNow Service and Federal Reserve Banks.

|||**Instant Payment R**<br>|**esponse Time Requirements**<br>|
|---|---|---|---|
|<br>**Participant Action**|**ISO 20022**<br>**Message**|**Response Code**|**Response Guidelines**|
|<br>Participant responds to the<br>instant payment within the<br>specified time frame.|<br>Customer Credit<br>Transfer<br>(pacs.008)|Accept (ACTC)<br>Reject (RJCT)|<br>(Final response) - Within Receiver FI reserved response time.|
||<br>or<br>Payment Return<br>(pacs004)|Accept Without<br>Posting (ACWP)|<br>(Initial response) - Within Receiver FI reserved response time.|
||.|Pending (PDNG)<br>Reject (RJCT)<br>Block (BLCK)<br>Accept (ACCC)|<br>(Final response, after ACWP) - No later than midnight (ET) of the next standard<br>business day (M-F, except holidays), unless investigation is still pending. If<br>investigation is ongoing response of pending (PDNG) must be provided.|

Below are message response guidelines that we strongly recommend Participants follow. Participants should consider that response times may differ if the Participant receiving the message is signed off from the service or not able to respond due to maintenance or other conditions. If an initial response or the admi.007 is not received after sending nonvalue message, the Participant can send a payment status request (pacs.028) or an information request (camt.026) at midnight (ET) of the next standard business day (M-F, except holidays).

||**R**|**eturn Request & Resp**|**onse (camt.029) Time Guidelines**|
|---|---|---|---|
|<br>**Participant Action**|**ISO 20022**<br>**Message**|**Response Code**|**Response Guidelines**|

<!-- page 113 -->

|<br>Participant sends return request|Return request<br>(camt.056)|N/A|A return request should be sent within 60 days<sup>177</sup>of the credit transfer settlement.|
|---|---|---|---|
|<br>Participant responds to the<br>return request sender within the<br>specified time frame.|Return request<br>response<br>(camt.029)|Return request<br>accepted (IPAY)<br>Partially executed<br>return request<br>(PECR)|<br> <br>(Final response) - As soon as possible, but no later than midnight (ET) of the next<br>standard business day (M-F, except holidays).<br>Participant should immediately:<br>1.<br>Provide final response (either IPAY or PECR).<br>2.<br>Simultaneously, initiate a payment return.|
|||<br>Return request<br>rejected (RJCR)|<br> <br>(Final response) - As soon as possible, but no later than midnight (ET) of the next<br>standard business day (M-F, except holidays).|
|||<br>Return request<br>pending (PDCR)|<br>(Initial response) - As soon as possible, but no later than midnight (ET) of the next<br>standard business day (M-F, except holidays).|
||||<br>(Final response) - Final response to PDCR will be IPAY, PECR or RJCR as soon as the<br>FI has concluded its investigation, or within 10 standard business days (M-F, except<br>holidays) of receiving the camt.056.|

|||**RFP Response(p**<br>|<br>**ain.014) Time Guidelines**<br>|
|---|---|---|---|
|<br>**Participant Action**|**Message**|**Response Code**<sup>**178**</sup>|**Recommended Response Time**|
|Receiver FI provides an initial<br>RFP response to the Sender FI.|<br>Initial RFP<br>Response<br>(pain.014)|Received (RCVD)|• Immediately: Receiver FI should inform the Sender FI that the request for payment<br>was received.<br>Follow up as soon as possible after status is determined: When the initial RFP|
|**_This optional step is a_**<br>**_recommended best practice._**|||<br> <br>response (pain.014) is RCVD, the Receiver FI should provide a status update to the<br>Sender FI when the Accepted (ACTC) or Rejected (RJCT) status is determined.<br>If automatically accepted (ACTC): If automatic approval is enabled between the<br>Receiver FI and its customer, there is no need to include the interim received or<br>presented responses.|
|||Presented<br>(PRES)|<br>•<br>As soon as possible: Receiver FI should inform the Sender FI once the RFP<br>(pain.013) is presented.<br>•<br>Follow up as soon as possible after status is determined: When the initial RFP<br>response (pain.014) is Presented (PRES), the Receiver FI should provide a status<br>update to the Sender FI when the Accepted (ACTC) or Rejected (RJCT) status is<br>determined.<br>If automatically accepted (ACTC): If automatic approval is enabled between the<br>Receiver FI and its customer, there is no need to include the interim received or<br>presented responses.|

177 Camt.056 messages used to report fraud or an RFP warranty breach are not subject to the 60-day guideline. Additional information on expectations for these use cases can be found in the Fraud Reporting and Request for Payment Warranties and Expectations sections, respectively. 178 See the FedNow Service ISO 20022 Implementation Guide for additional details.

© 2022-2025 Federal Reserve Banks. Materials are not to be used or shared without consent.

<!-- page 114 -->

|Receiver FI provides a final RFP<br>response to the Sender FI.|Final RFP<br>Response<br>(pain.014)|Accepted (ACTC)<br>Rejected (RJCT)|<br>Up to the RFP expiry date (pain.013), the Receiver FI must send the Customer Credit<br>Transfer (pacs.008) immediately or by the requested execution date.<br>• Immediately, if the Receiver FI is the rejecting party (include the reason code<sup>179</sup>).|
|---|---|---|---|
||||• As soon as possible, if the Receiver FI’s end customer is the rejecting party (include<br>reason code).|

||**RFP C**|**ancellation Request R**|**esponse (camt.055) Time Guidelines**|
|---|---|---|---|
|<br>**Participant Action**|**ISO 20022**<br>**Message**|**Response Code**|**Recommended Response Time**|
|<br>Sender FI asks Receiver FI to<br>cancel a previous RFP.|RFP cancellatio<br>request<br>(camt.055)|n<br>N/A|A Sender FI can request an RFP cancellation if the payment has not been made.|
|Receiver FI provides an initial<br>response to the Sender FI.<br>**_This optional step is a_**<br>**_recommended best practice._**|Initial RFP<br>cancellation<br>request<br>response<br>(camt.029)|Pending<br>(PDCR)|Immediately: Receiver FI should inform the Sender FI that the request is being<br>investigated.|
|Receiver FI provides a final<br>response to Sender FI that|FINAL RFP<br>cancellation|Cancelled<br>(CNCL)|Immediately or up to the requested execution date of the initial RFP (pain.013).|
|payment has been executed.|request<br>response<br>(camt.029)|Rejected<br>(RJCR)|•<br>Immediately on confirmation from the customer/Receiver FI.<br>•<br>Required if status is PDCR pending.|

||**Inform**<br>|**ation Request Res**<br>|**ponse (camt.029) Time Guidelines**<br>|
|---|---|---|---|
|<br>**Participant Action**|**ISO 20022**<br>**Message**|**Response Code**|**Response Guideline**|
|Sender FI provides initial<br>response to Receiver FI, if<br>needed.|Initial information<br>request<br>response<br>(camt.029)|Pending (PDNG)|As soon as possible, but no later than midnight (ET) of the next standard business day<br>(M-F, except holidays).<br>Update every five standard business days (M-F, except holidays) until final response<br>isprovided.|
|Sender FI provides a response to<br>the Receiver FI.|Initial or final<br>information<br>request|Additional<br>information sent<br>(INFO)|<br>As soon as possible, but no later than midnight (ET) of the next standard business day<br>(M-F, except holidays).|

179 See the FedNow Service ISO 20022 specifications for a list of reason codes.

<!-- page 115 -->

||response<br>(camt.029)|No further<br>information available<br>(NINF)||
|---|---|---|---|
|||Duplicate payment<br>(IDUP)||
|||<br>Payment initiated<br>(IPAY)|<br>As soon as possible, but no later than midnight (ET) of the next standard business day<br>(M-F, except holidays).<br>In case of IPAY, a payment must be initiated immediately.|
|Sender FI provides response to<br>the Receiver FI if camt.029 code<br>INFO was previously sent.|Additional<br>payment<br>information<br>(camt.028)|<br>Additional<br>information sent<br>(INFO)|Simultaneously with the information request response (camt.029).|

# **B. Support**

Participants that connect to the FedNow Service via a Service Provider should contact that provider for questions or issues related to the connection or other activities the provider performs or manages. Participants or Service Providers with issues or questions that cannot be answered by the provided documentation should contact the Support Center via.

- If a Participant wishes to offboard from the FedNow Service, the Participant must contact the Support Center.

FedNow Service support is available via the Support Center 24x7x365. However, the list below summarizes the FedNow Service-related activities not fully available during weekends, holidays or specific hours due to activities extending beyond the FedNow Service. For additional support contacts, navigate to the _<u>Find Your Contacts</u>_ page on FRBservices.org and search by RTN. These activities include, but are not limited to, the below.

- Account Balances via FedNow Service

   - There may be a short period where account balance reports are not available via either a FedNow Service ISO 20022 message (camt.060), FedNow interface or API. This typically occurs around 7:00 p.m. to 7:05 p.m. ET during the end-of-day rollover process on standard business days. If the balance is not available, the request is rejected. Participants either can resend the request after waiting a short time or request a FedNow Service account activity totals report via an ISO message (camt.060) or the FedNow interface.

   - The account balance report may have up to a one-minute delay in FedNow activity captured, even though FedNow Service transactions are final and settled in real time.

- Account Balances via Fedwire Funds

   - The Account Balance report is available via Fedwire Funds, but FedNow Service activity is displayed with the All Other Available category.

Account Balances via Account Management Information (AMI)

- The Account balance report and drill-down capabilities to view FedNow Service totals in AMI may not be available during the end-of-day rollover process.

- `o` AMI may not be available for short time periods on non-standard business days (weekends and holidays), but the account balance report is available via the FedNow interface.

- The account balance report in AMI may have up to a one-minute delay in FedNow activity captured, even though FedNow Service transactions are final and settled in real time.

- © 2022-2025 Federal Reserve Banks. Materials are not to be used or shared without consent. Page  115 |

<!-- page 116 -->

##### Correspondent-Respondent Relationship Changes

   - Support for activities related to Correspondent-respondent relationships is limited to standard business days and hours (Monday-Friday, except standard Federal Reserve Bank holidays).

   - `o` Updates or changes to Correspondent-respondent relationships can be made during standard business days and hours and scheduled to take effect outside standard business days and hours.

- Mergers `o` Support for activities related to mergers and acquisitions are limited to standard business days and hours (Monday-Friday, except standard Federal Reserve Bank holidays).

- `o` Updates or changes related to mergers and acquisitions can be made during standard business days and hours and can be scheduled to take effect outside standard business days and hours.

##### Account Open and Closing

- Support for activities related to account open and closing are limited to standard business days and hours (Monday-Friday, except standard Federal Reserve Bank holidays).

- Updates or changes related to account opening and closing can be made during standard business days and hours and scheduled to take effect outside standard business days and hours.

<!-- page 117 -->

# **C. Network Limits**

Network limits are set by the FedNow Service, are subject to change and apply to all Participants and Service Providers that have enabled the related services.

Participants may change some settings as long as they do not exceed the network limits.

|**Network Limits**<br>Customer Credit Transfer maximum<br>transaction value limit|<br>**Description**<br>The maximum transaction value limit<br>for Customer Credit Transfer and<br>payment return (pacs.008 and<br>pacs.004).<br>•<br>Pacs.008 and pacs.004<br>messages exceeding the limit are<br>rejected by the FedNow Service.<br>•<br>The limit for customer credit<br>transfer is defaulted to $100,000;<br>Participants can configure their<br>limit up to the customer credit<br>180<br>transfer maximum value limit.|**Value**<br>$1,000,000|<br>**Applicable to**<br>Participants that have any of the<br>following participation types<br>enabled in their Participant Profiles:<br>•<br>Customer Credit Transfer send<br>and receive<br>•<br>Customer Credit Transfer send,<br>receive and receive Request<br>for Payment (RFP)|
|---|---|---|---|
|Liquidity Management Transfer (LMT)<br>maximum transaction value limit|<br>The maximum transaction value limit<br>for LMT (pacs.009).<br>•<br>Pacs.009 messages exceeding<br>the limit are rejected by the<br>FedNow Service.<br>•<br>Participants can configure their<br>limit to be less than the limit set<br>by the FedNow Service.<sup>181</sup>|$2,500,000|<br>Participants that have any of the<br>following participation types<br>enabled in their Participant Profiles:<br>•<br>Liquidity Management Transfer<br>send and receive|
|Liquidity Management Transfer (LMT)<br>operating hours|<br> <br>The hours in which Participants<br>enrolled in LMT can send and/or<br>receive Financial Institution Transfers<br>(pacs.009).<br>•<br>Pacs.009 messages sent outside<br>these hours are rejected by the<br>FedNow Service.|See FedNow Service Operating<br>Hours on FRBservices.org|<br>  <br>Participants that have any of the<br>following participation types<br>enabled in their Participant Profiles:<br>•<br>Liquidity Management Transfer<br>send and receive<br>•<br>Liquidity Management Transfer<br>receive only|
|LMT daily limit|<br>A cumulative daily send value limit at<br>the FI level. The cumulative daily<br>value limit is based on the FedNow<br>Service cycle day, not LMT hours.|$10,000,000|<br>Participants that have any of the<br>following participation types<br>enabled in their Participant Profiles:<br>•<br>Liquidity Management Transfer<br>send and receive|

> 180 See FedNow Profile section for additional details regarding parameters for configuration.

> 181 See FedNow Profile section for additional details regarding parameters for configuration.

<!-- page 118 -->

|Timeout clock|<br>Maximum allowable time for a<br>transaction (pacs.008, pacs.004 or<br>pacs.009) to settle or be rejected.|20 seconds|<br> <br>Participants that have any of the<br>following participation types<br>enabled in their Participant Profiles:<br>•<br>Customer Credit Transfer send,<br>receive and receive Request<br>for Payment (RFP)<br>•<br>Customer Credit Transfer send<br>and receive<br>•<br>Customer Credit Transfer<br>receive only<br>•<br>Liquidity Management Transfer<br>send and receive|
|---|---|---|---|
|Account Activity Thresholds|<br>The maximum total value that can<br>pass through Account Activity<br>Thresholds in one hour.<br>•<br>Transactions exceeding the<br>hourly limit are not checked by<br>account activity thresholds and<br>continue processing.<br>•<br>The threshold for CONS<sup>182</sup>is<br>defaulted to $1,000,000 for any<br>24 hours<br>•<br>The threshold for BIZZ and GOVT<br>is defaulted to $10,000,000 for<br>any 24 hours<br>•<br>Participants can configure the<br>threshold, segment and/or time<br>frame|$2 billion|<br>Participants that have any of the<br>following participation types<br>enabled in their Participant Profiles:<br>•<br>Customer Credit Transfer send<br>and receive<br>•<br>Customer Credit Transfer send,<br>receive and receive Request<br>for Payment (RFP)|
||The maximum count of transactions<br>that can pass through Account<br>Activity Thresholds in one hour.<br>•<br>Transactions exceeding the<br>hourly limit are not checked by<br>account activity thresholds and<br>continue processing.<br>•<br>There are no default velocity<br>criteria|32,000 transactions|<br>Participants that have any of the<br>following participation types<br>enabled in their Participant Profiles:<br>•<br>Customer Credit Transfer send<br>and receive<br>•<br>Customer Credit Transfer send,<br>receive and receive Request<br>for Payment (RFP)|

> 182 See Fraud Mitigation Tools - Account Activity Thresholds, Segmentation section for additional information.

<!-- page 119 -->

# **D. Error and Warning Codes and Descriptions**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 120 -->

# **E. FedNow Service Required Test Cases for Certification**

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNow Participants will be provided access to this section during the FedNow Service onboarding process._**

<!-- page 121 -->

# **F.FedNow Service ISO Messaging Charts**<sup>**183**</sup>

**Table 1** – Customer Credit Transfers; table below outlines the requirements for coding based on participation type.

|**Customer Credit Transfer Messages**|**Credit Tra**<br>|**nsfer Receive**<br>**Only**|**Credit Transfe**|**r Send/Receive**|**Send/Receive w**|**ith Receive RFP**|
|---|---|---|---|---|---|---|
||**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|**pacs.008**– _Customer Credit Transfer_|Prohibited|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|
|**pacs.002**– _Payment Status Report_|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|
|<br>**pacs.002 ACTC**_– Accepted Technical_<br>_Validation_|Mandatory|N/A|Mandatory|N/A|Mandatory|N/A|
|<br>**pacs.002 ACSC**_– Accepted and Settled_|N/A|Mandatory|N/A|Mandatory|N/A|Mandatory|
|<br>**pacs.002 RJCT**–_Rejection_|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|
|**pacs.002 ACWP**_– Accept Without Posting_|Optional|Mandatory|Optional|Mandatory|Optional|Mandatory|
|**pacs.002 ACCC**_– Confirmation of posting_|Optional|Conditional|Optional|Mandatory|Optional|Mandatory|
|**pacs.002 PDNG**_– Pending following ACWP_|Optional|Conditional|Optional|Mandatory|Optional|Mandatory|
|<br>**pacs.002 BLCK** _– Blocked following ACWP_|Optional|Conditional|Optional|Mandatory|Optional|Mandatory|
|**pacs.028**– _Payment Status Request_|Optional|Mandatory|Optional|Mandatory|Optional|Mandatory|
|**Payment Returns**|**Credit Tra**<br>|**nsfer Receive**<br>**Only**|**Credit Transfe**|**r Send/Receive**|**Send/Receive w**|**ith Receive RFP**|
||**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|**camt.056**– _Return Request_|Optional|Mandatory|Optional|Mandatory|Mandatory|Mandatory|
|**camt.029**– _Return Request Response_|Mandatory|Conditional|Mandatory|Conditional|Mandatory|Mandatory|
|<br>**pacs.004**_– Payment Return_|Optional|Optional|Mandatory|Mandatory|Mandatory|Mandatory|

|**Reuests for Pament**|**Credit Transf**|**er Receive Only**|**Credit Transfe**|**r Send/Receive**|**Send/Receive**|**with Receive RFP**|
|---|---|---|---|---|---|---|
|**q  y**|**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|**pain.013**– _Request for Payment (RFP)_|Optional|Prohibited|Optional|Prohibited|Optional|Mandatory|
|**pain.014**– _Request for Payment Response_|N/A|Conditional|N/A|Conditional|Mandatory|Conditional|
|**camt.055**– _RFP Cancellation Request_|Optional|Prohibited|Optional|Prohibited|Optional|Mandatory|
|**camt.029**–_RFP Cancellation Request_<br>_Response_|N/A|Conditional|N/A|Conditional|Mandatory|Conditional|
|**Information Reuest Messaes**|**Credit Transf**|**er Receive Only**|**Credit Transfe**|**r Send/Receive**|**Send/Receive**|**with Receive RFP**|
|**q g**|**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|<br>**camt.026**–_Information Request_|Optional|Mandatory|Optional|Mandatory|Optional|Mandatory|
|<br>**camt.029**–_Information Request Response_|Mandatory|Conditional|Mandatory|Conditional|Mandatory|Conditional|
|<br>**camt.028**– _Additional Payment Information_|Optional*|Conditional|Optional|Conditional|Optional|Conditional|
|**Account Reporting Messages**|**Credit Transf**|**er Receive Only**|**Credit Transfe**|**r Send/Receive**|**Send/Receive**|**with Receive RFP**|

183 Does not include any requirements for non-ISO messaging (i.e. MQ Messages)

<!-- page 122 -->

||**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|---|---|---|---|---|---|---|
|**_camt.060– _**_Account Reporting Request_|Optional|N/A|Optional|N/A|Optional|N/A|
|**_camt.052–_**_Account Balance Report_|N/A|Optional|N/A|Optional|N/A|Optional|
|**_camt.052–_**_Account Activity Totals Report_|N/A|Optional|N/A|Optional|N/A|Optional|
|**_camt.052–_**_Account Activity Details Report_|N/A|Optional|N/A|Optional|N/A|Optional|
|**_camt.054–_**_Account Debit/Credit Notification_|N/A|Optional|N/A|Optional|N/A|Optional|
|**St M**|**Credit Transfe**|**r Receive Only**|**Credit Transfer**|**Send/Receive**|**Send/Receive**|**with Receive RFP**|
|**ysem essages**|**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|**_admi.002– _**_Message Reject_|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|
|**_admi.007–_**_Receipt Acknowledgement_|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|Mandatory|
|**_admi.004–_**_FedNow Broadcast_|N/A|Mandatory|N/A|Mandatory|N/A|Mandatory|
|**_admi.004–_**_Participant Broadcast_|Mandatory|N/A|Mandatory|N/A|Mandatory|N/A|
|**_admi.011–_**_FedNow System Response_|N/A|Mandatory|N/A|Mandatory|N/A|Mandatory|
|**_admi.998–_**_FedNow Participant File_|N/A|Mandatory|N/A|Mandatory|N/A|Mandatory|

_*FIs should use the camt.028 when providing additional information to another Participant._

**Table 2** – FI Credit Transfers – Liquidity Management Transfers; table below outlines the requirements for coding based on participation type.

|**Credit Transfer Messages**|**Settle**<br>**Onl**|<br>**ment**<br>**y**<sup>184</sup>|**Liquidity M**<br>**Transfers (LMT**|**anagement**<br>**) Receive Only**|**L**<br>**Send**|<br>**MT**<br>**/Receive**|
|---|---|---|---|---|---|---|
||**Send**|**Receive**|**Send**|**Receive**|**Send**|**Receive**|
|**_pacs.009–_**_FI Credit Transfer_|Prohibited|Prohibited|Prohibited|Mandatory|Mandatory|Mandatory|
|**_pacs.002–_**_Payment Status Report_|Prohibited|Prohibited|N/A|N/A|N/A|Mandatory|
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
|**_admi.998–_**_FedNow Participant File_|N/A|Mandatory|N/A|Mandatory|N/A|Mandatory|

184 Stand-alone participation type.

<!-- page 123 -->

# **G. Service Level Expectations**<sup>**185**</sup>

**_This section of the Operating Procedures contains confidential information and is not available on the public website. FedNowParticipants will be provided access to this section during the FedNow Service onboarding process._**

> 185 The service level expectations are subject to change over time, and additional expectations may be added that focus on different areas of the service.
