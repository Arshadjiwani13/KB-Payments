---
document_id: g02-007
title: EPC — Verification Of Payee (VOP) Scheme Rulebook v1.1 (EPC218-23, 2026)
group: G02
group_title: Faster & Real-Time Payments
also_in:
- G10
- G09
source: European Payments Council
regulator: EPC
jurisdiction: EU
doc_type: rulebook
tier: 1A
status: in-force
effective_date: '2026-09-20'
licence: public
source_url: https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-03/EPC218-23%20v1.1%202026%20Verification%20Of%20Payee%20Scheme%20Rulebook_0.pdf
format: pdf
page_count: 68
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 7f0894925bc363af05042032085c23bf1ff245f2e64a838d55925997ecc0fc0c
converter: pymupdf4llm/2.0
tags:
- epc
- eu
- g02
- rulebook
---

# EPC — Verification Of Payee (VOP) Scheme Rulebook v1.1 (EPC218-23, 2026)

> **Publisher:** European Payments Council · **Jurisdiction:** EU · **Type:** rulebook · **Tier:** 1A · **Status:** in-force · **Date:** 2026-09-20  
> **Source:** <https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-03/EPC218-23%20v1.1%202026%20Verification%20Of%20Payee%20Scheme%20Rulebook_0.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 68 · **Original:** [g02-007-epc-verification-of-payee-vop-scheme-rulebook-v11-epc218-23.pdf](../originals/g02-007-epc-verification-of-payee-vop-scheme-rulebook-v11-epc218-23.pdf)  
> EU payee-name check scheme implementing IPR Art. 5c (match/close match/no match); v1.2 (eff. 2027-05-16) and v2.0 (eff. 2027-11-28) already published by EPC

---

<!-- page 1 -->

F

# **Verification Of Payee Scheme Rulebook**

**EPC218-23/2026 Version 1.1/ Date issued: 16 March 2026 / Date effective: 20 September 2026 / Time effective 03:30:00.000 CET**

**© 2026 Copyright European Payments Council (EPC) AISBL: Reproduction for non-commercial purposes is authorised, with acknowledgement of the source** 1

<!-- page 2 -->

## **Verification Of Payee Scheme Rulebook**

**EPC218-23 2026 Version 1.1 Date issued: 16 March 2026 Date effective: 20 September 2026 Time effective: 03:30:00.000 CET**

**European Payments Council AISBL** Cours Saint-Michel, 30 - B - 1040 Brussels T +32 2 733 35 33 Entreprise N°0873.268.927 secretariat@epc-cep.eu

### **Table of Contents**

|**0**<br> <br>0.1|**DOCUMENT INFORMATION  … 6**<br>References … 6|
|---|---|
||0.1.1<br>Defined Terms  … 7|
|0.2|Change History  … 7|
|0.3|Purpose of Document  … 7|
|0.4|About the EPC  … 8|
|0.5|Other Related Documents  … 8|
|(|0.5.1<br>Verification Of Payee (VOP) Scheme Inter-PSP Application Programming Interface<br>API) Specifications and API Security Framework (ASF)  … 8|
||0.5.2<br>VOP Adherence Agreement  … 9|
|**1**<br>|**VISION, SCOPE AND OBJECTIVES  … 10**|
|1.1|Vision  … 10|
|1.2|Objectives  … 10|
|1.3|Conceptual workflow of a VOP Request and Related Response  … 10|
|1.4|Scope  … 12|
|1.5|Additional Optional Services  … 13|
|1.6|Reachability  … 14|
|1.7|Binding Nature of the Rulebook  … 14|
|1.8|Separation of the Scheme from Infrastructure  … 14|
|1.9|Other Features of the Scheme  … 15|
|1.10|The Business Benefits of the Scheme  … 15|
|1.11|Common Legal Framework  … 15|
|**2**<br>|**ROLES OF THE SCHEME ACTORS  … 16**|
|2.1|Actors  … 16|
|2.2|The Model  … 17|
|2.3|Routing and/or Verification Mechanisms (RVMs)  … 19|

<!-- page 3 -->

|2.4|EPC Directory Service (EDS)  … 19|
|---|---|
|2.5|Governing laws  … 19|
|2.6|Relationship with Payment Service Users (PSU)  … 19|
|**3**|**BUSINESS AND OPERATIONAL RULES … 20**|
|3.1|Naming Conventions  … 20|
|3.2|Supported VOP Request Types  … 20|
||3.2.1<br>Supported VOP Response Types  … 21|
|3.3|Overview of the VOP Process & Time Cycle  … 22|
||3.3.1<br>Start of the VOP Execution Time Cycle  … 22|
||3.3.2<br>Maximum Execution Time  … 22|
|3.4|VOP Processing Flow  … 23|
|3.5|Business Requirements for Datasets  … 27|
||3.5.1<br>DS-01 The PSU-to-PSP VOP Information Dataset  … 28|
||3.5.2<br>DS-02 The Inter-PSP VOP Request Dataset  … 28|
||3.5.3<br>DS-03 The Inter-PSP VOP Response Dataset  … 29|
||3.5.4<br>DS-04 PSP-to-PSU VOP Information Dataset  … 30|
|3.6|Business Requirements for Attributes  … 31|
||3.6.1<br>Attribute Details  … 32|
|**4**|**RIGHTS AND OBLIGATIONS OF PARTICIPANTS  … 36**|
|4.1|The Scheme  … 36|
|4.2|Compliance with the Rulebook  … 36|
|4.3|Reachability  … 36|
|4.4|Eligibility for participation  … 37|
|4.5|Becoming a Participant  … 38|
|4.6|List of VOP Participants  … 39|
|4.7|Obligations of a Requesting PSP  … 39|
|4.8|Obligations of a Responding PSP  … 41|
|4.9|Limitation of Liability … 43|
||4.9.1<br>Compensation for Breach of the Rulebook  … 43|
||4.9.2<br>Limits on Liability between Scheme Participants under the Rulebook  … 43|
|4.10|Liability of the EPC  … 43|
|4.11|Termination  … 43|
|4.12|Intellectual Property  … 44|

<!-- page 4 -->

|4.13 Cont|ractual provisions  … 44|
|---|---|
|4.14 Appl|ication of the EU legislation between Participants  … 45|
|**5**<br>**VERIFI**|**CATION OF PAYEE SCHEME MANAGEMENT  … 46**|
|5.1<br>Verif|ication Of Payee Working Group (VOP WG)  … 46|
|5.1.1|Composition of the VOP WG  … 46|
|5.1.2|Organisation  … 46|
|5.1.3|Mandate  … 47|
|5.1.4|Scope  … 47|
|5.2<br>Main|tenance and evolution (change management process)  … 47|
|5.2.1|Guiding principles  … 47|
|5.2.2|Role of the VOP WG  … 48|
|5.2.3|Submission of Change Requests to the EPC Secretariat  … 48|
|5.2.4|Acknowledgement of receipt of a Change Request  … 49|
|5.2.5|Process for Major Rulebook changes … 50|
|5.2.6|Process for Minor Rulebook changes  … 52|
|5.2.7|Frequency of the change management process  … 53|
|5.3<br>Com|pliance  … 53|
|5.4<br>Sche|me participation fees  … 54|
|**6**<br>**DEFIN**|**ED TERMS IN THE RULEBOOK  … 55**|
|**ANNEX I**|**VERIFICATION OF PAYEE SCHEME ADHERENCE DOCUMENTS  … 61**|
|**ANNEX II**|**RISK MANAGEMENT  … 62**|
|**ANNEX III**|**RULEBOOK AMENDMENTS AND CHANGES SINCE THE VOP RULEBOOK 2024**|
|**VERSION 0**|**.1 …………………………………………………………………………………………………………………………..65**|

<!-- page 5 -->

|**Table of Figures**|
|---|
|Figure 1: VOP Workflow  … 10|
|Figure 2:  Actors in VOP Model - Illustrative  … 18|
|Figure 3: VOP Process (PR-01)  … 24|

ANNEX I PAYMENT ACCOUNT VERIFICATION SCHEME ADHERENCE AGREEMENT ANNEX II RISK MANAGEMENT ANNEX III RULEBOOK AMENDMENTS AND CHANGES SINCE THE VOP RULEBOOK 2024 VERSION 0.1

<!-- page 6 -->

### **0 DOCUMENT INFORMATION**

#### **0.1 References**

This section lists documents referred to in the Rulebook. The convention used throughout is to provide the reference number only, in square brackets. Use of square brackets throughout is exclusively for this purpose.

||**Document**<br>**Number**|**Title**|**Issued by:**|
|---|---|---|---|
|[1]|EPC103-24<br>EPC267-24|VOP Scheme Inter-PSP API Specifications|EPC|
|[2]|ISO 13616|Financial services - International bank account number<br>(IBAN)-- Part 1: Structure of the IBAN|ISO|
|[3]|EPC0071-25|Guide to the VOP Scheme Adherence Process|EPC|
|[4]|EPC409-09|EPC list of countries and territories included in the SEPA<br>Schemes’geographical scope|EPC|
|[5]|SEPA<br>Regulation|Regulation (EU) 260/2012 establishing technical and<br>business requirements for credit transfers and direct<br>debits in euro, as amended by Regulation (EU) 2024/886<br>(Instant Payments Regulation (IPR))|EU|
|[6]|EPC288-23|EPC Recommendations for the Matching Processes under<br>the VOP Scheme Rulebook|EPC|
|[7]|Directive<br>(EU)<br>2015/2366|Payment Services Directive (PSD2)|EC|
|[8]|EPC164-22|API Security Framework|EPC|
|[9]|Funds<br>Transfer<br>Regulation|Regulation (EU) 2023/1113 of the European Parliament<br>and of the Council of 31 May 2023 on information<br>accompanying transfers of funds (FTR)|EU|

<!-- page 7 -->

|[10]|EPC057-25<br>EPC103-25<br>EPC126-25<br>EPC127-25<br>EPC257-25|References to EDS specifications or requirements|EPC|
|---|---|---|---|
|[11]||Guidance for VoP messages|ERPB|

#### _0.1.1_ _<u>Defined Terms</u>_

This Rulebook refers to various defined terms which have a specific meaning in the context of this Rulebook. In this Rulebook, a defined term is indicated with a capital letter. A full list of defined terms can be found in Chapter 6 of this Rulebook. The Rulebook may refer to terms that are also used in the Payment Services Directive (PSD) ([7]) and the SEPA Regulation as amended by the Instant Payments Regulation ([5]). The terms used in this Rulebook may not in all cases correspond in meaning to the same or similar terms used in [7] and/or in [5].

#### **0.2 Change History**

|**Issue number**|**Dated**|**Reason for revision**|
|---|---|---|
|V 0.1|20/02/2024|First proposed version submitted for 90 calendar days public<br>consultation.|
|V1.0|10/10/2024|First version based on the outcome of the public<br>consultation. Approved bythe PSMB.|
|V1.1|16/03/2026|Updated version including urgent updates identified during<br>the launch of the scheme. Approved bythe PSMB.|

#### **0.3 Purpose of Document**

The EPC Verification Of Payee (VOP) Scheme (“Scheme”) is a set of rules, practices and standards to achieve interoperability for the provision and operation of verifying Payment Account Numbers and Names of the Payment Counterparties, between Participants of the Scheme prior to initiating a Payment Account-based Payment within SEPA. A Participant is any Payment Service Provider (PSP) as defined in [7] and [5] that is eligible to participate in the Scheme in accordance with Rulebook section 4.4.

The objectives of the Rulebook are:

- To be the primary source for the definition of the rules and obligations of the Scheme;

- To provide authoritative information to Participants and other relevant parties as to how the Scheme functions;

<!-- page 8 -->

- To provide involved parties such as Participants, Routing and/or Verification Mechanisms ("RVMs"), and technology suppliers with relevant information to support development and operational activities.

#### **0.4 About the EPC**

The purpose of the EPC, as one representative of the European Payment Service Providers’ (PSP) sector, is to support and promote European payments integration and development, notably the Single Euro Payments Area (“SEPA”).

The mission of the EPC is to contribute to safe, reliable, efficient, economically balanced and sustainable, convenient payments supporting an integrated European economy, its end-users’ needs as well as its competitiveness and innovation goals:

- Through the development and management of pan-European payment and payment-related schemes and the formulation of positions and proposals on European payment issues;

- In constant dialogue with other stakeholders and regulators at European level; and

- Taking a strategic and holistic perspective.

The EPC offers one focal point and voice for the PSP sector on all European payment and paymentrelated issues, driven by a single vision.

The EPC shall, among other things, be responsible for the performance of functions relating to Scheme Management, as set out in the relevant governance documents, including amongst others the present Rulebook. The EPC is the owner and manager of various payment and paymentrelated Schemes.

#### **0.5 Other Related Documents**

The Rulebook is primarily focused on stating the business requirements and inter-PSP rules for the operation of the Scheme. In addition to the Rulebook there are a few key documents which support the Scheme operationally:

_0.5.1_ _<u>Verification Of Payee (VOP) Scheme Inter-PSP Application Programming Interface (API) Specifications and API Security Framework (ASF)</u>_

The complete data requirements for the operation of the Scheme are classifiable according to the following data model layers:

- The business process layer in which the business rules and requirements are defined, and the related data elements specified;

- The logical data layer which specifies the detailed datasets and attributes and their interrelationships;

- The physical data layer which specifies the representation of data in electronic document formats and messages.

This Rulebook focuses on the business process layer and appropriate elements of the logical data layer.

The VOP Scheme Inter-PSP API Specifications are available as one complementary document i.e. the guidelines regarding the Inter-PSP messages (VOP Scheme Inter-PSP API Specifications (reference [1])).

<!-- page 9 -->

The API Security Framework (ASF) which provides the minimum security-related requirements applicable to the Participants using APIs is available as one complementary document (reference [1]).

The VOP Scheme Inter-PSP API Specifications which set out the rules for implementing the Verification Of Payee Request and the Verification Of Payee Response, and the API Security Framework constitute **<u>binding</u>** supplements to the Rulebook.

#### _0.5.2_ _<u>VOP Adherence Agreement</u>_

The Adherence Agreement, to be signed by Participants, is the document which binds Participants to the terms of the Rulebook. The Rulebook and the Adherence Agreement entered by Participants together constitute a multilateral contract among Participants and the EPC. The rules and procedures for applying to join the Scheme are set out in the Verification Of Payee Scheme Management Rules (the " **Internal Rules** ") (see Chapter 5). In addition, an adherence guidance document ([3]) is available.

<!-- page 10 -->

### **1 VISION, SCOPE AND OBJECTIVES**

This chapter introduces the Scheme, setting out the background to the Scheme as well as its aims and objectives.

#### **1.1 Vision**

The Scheme provides a set of inter-PSP rules, practices and standards to be complied with by Participants who adhere to the Scheme with minimum conditions required in the Payment Service User (PSU)-to-PSP space.

The Scheme also provides a common basis on which Participants can offer new and innovative services.

The Scheme moves Participants and their PSUs towards open standards, which are expected to improve financial integration and act as a catalyst for a richer set of products and services.

- **1.2 Objectives**

- VOP Requests and related VOP Responses will be automated, based on the use of open standards and the best practices of straight through processing (“STP”) without manual intervention;

- To provide a framework for the removal of inhibitors and the harmonisation of standards and practices;

- To support the achievement of high standards of security, low risk and cost efficiency for all actors in the overall payments process;

- To allow the further development of a healthy and competitive market for payment services and to create conditions for the improvement of services provided to PSUs.

- **1.3 Conceptual workflow of a VOP Request and Related Response**

**Figure 1: VOP Conceptual Workflow**

A PSU (“Requester”, typically the “payer”) wishes to initiate a Payment Account-based Payment to another PSU (“Payment Counterparty”, typically “the payee”) holding a Payment Account at a PSP based in SEPA. The Requester and the Payment Counterparty may be one and the same person or

<!-- page 11 -->

entity. The intended Payment Account-based Payment of the Requester is a SEPA instant credit transfer or a SEPA credit transfer.

- **Step 1** : the PSP of the Requester (“Requesting PSP”) receives from its Requester<sup>1</sup> a set of Payment Account Number and Payment Counterparty Name details about the Payment Counterparty.

Where the Payment Account Number or the Payment Counterparty Name is provided by a payment initiation service provider (PISP), as defined under [7], rather than by the Requester, that PISP shall ensure that the information concerning the Payment Counterparty is correct.

When the Payment Counterparty is a legal person, and the Requesting PSP offers a channel allowing the Requester to initiate a Payment Account-based Payment by providing the Payment Account Number together with a data element (identification code) other than the Payment Counterparty Name that unambiguously identifies the Counterparty, and this data element is available in the internal system of the Responding PSP (to this end, the Requesting PSP could check in its local  current copy of the EDS whether the Responding PSP supports this data element in its system), the Requester and the Requesting PSP may agree that instead of the Payment Counterparty Name, the verification of the Payment Counterparty will be performed against the identification code as provided by the Requester, allowing the Payment Counterparty to be unambiguously identified.

Examples of such data elements (identification codes) are a fiscal number, a VAT number, a Legal Entity Identifier (LEI), etc.

The Requesting PSP is required to verify all provided details of that Payment Counterparty subject to any exemptions permitted under [5] and agreed upon between the Requester and the Requesting PSP concerned.

- **Step 2** : the Requesting PSP Instantly transmits a Verification Of Payee Request (VOP Request) containing the provided details, to the PSP holding the Payment Account of that Payment Counterparty (“Responding PSP”).

The Requesting PSP shall use the EPC Directory Service (EDS) to check the Responding PSP’s participation to the scheme and may use the EDS to find the routing data necessary to send the VOP Request to the Responding PSP.

The Requesting PSP uses the path and/or any possible supplier(s) of its choice to Instantly transmit its VOP Request to the Responding PSP.

In case the Requesting PSP itself holds the Payment Account of the Payment Counterparty concerned, it needs to execute the VOP Request itself as the Responding PSP.

- **Step 3** : the Responding PSP receives the VOP Request.

   - The Responding PSP shall use the EDS to check the Requesting’s PSP’s participation to the VOP scheme.

It then Instantly processes the VOP Request. The Responding PSP Instantly verifies whether the provided details of that Payment Counterparty, match with the corresponding data kept by the Responding PSP for that Payment Counterparty.

<!-- page 12 -->

In case of a ‘Close Match’ the Responding PSP shall provide the Requesting PSP with the name of the Payment Counterparty associated with the Payment Counterparty’s Payment Account.

- **Step 4** : the Responding PSP Instantly transmits the VOP Response to the Requesting PSP.

   - In case of a ‘Close Match’ the Responding PSP shall provide the Requesting PSP with the name of the Payment Counterparty associated with the Payment Counterparty’s Payment Account.

- **Step 5** : the Requesting PSP receives the VOP Response from the Responding PSP. When the VOP Response is other than a Match, the Requesting PSP must Instantly communicate the VOP Response to  the Requester as provided by the Responding PSP.

When the response is a Close Match the Requesting PSP also Instantly provides the Requester with the name of the Payment Counterparty associated with the Payment Counterparty’s Payment Account as provided by the Responding PSP, and informs the Requester accordingly.

When the Response received is a No Match or ‘Verification check not possible’ or no response at all is received, the Requesting PSP also Instantly informs the Requester that authorising the Payment Account-based Payment may lead to transferring Funds to a Payment Account not held by the Payment Counterparty as indicated by the Requester.

It should be noted that the way the Requester is informed and the content of the notification messages are left to the discretion of the Requesting PSP<sup>2</sup> .

The Requesting PSP is also free to inform the Requester in case of a ‘Match’ result.

Based on the VOP Response presented by the Requesting PSP, the Requester decides whether to pursue or not with its Payment Account-based Payment intention based on the initially provided details of its Payment Counterparty.

Any concrete initiation and further processing of such Payment Account-based Payment being an SEPA instant credit transfer or a SEPA credit transfer are outside the scope of the Scheme.

#### **1.4 Scope**

The Scheme is applicable in the countries listed in the EPC List of SEPA Scheme Countries<sup>3</sup> .

The Scheme allows PSPs in SEPA to offer a SEPA-wide Verification Of Payee service to PSUs who intend to initiate a Payment Account-based Payment to a Payment Account within SEPA. The Scheme can be used when:

- A PSU of a given PSP in SEPA intends to initiate a Payment Account-based Payment to a Payment Account held by another PSP in SEPA; and

- The PSU itself or any law applicable to the PSP of that PSU demands the PSP concerned to verify whether the Payment Account Number, the Name or potentially a data element, other than the IBAN, which unambiguously identifies the Payment Counterparty (identification code) specified by that PSU, match with the concerned data registered for that Payment Counterparty at the other PSP concerned.

The Participants’ services based on the Scheme must be available 24 hours a day and on all Calendar Days of the year.

> 2 For example, the Requesting PSP could use reference [11]

> 3 See reference [4].

<!-- page 13 -->

After the Requester has provided the Requesting PSP with the Payment Account Number of the Payment Counterparty and the Name of the Payment Counterparty or potentially, a data element, other than the IBAN, which unambiguously identifies the Payment Counterparty (identification code), the Requesting PSP Immediately checks the structure of the Payment Account Number and, if appropriate, checks that this data element is available in the internal system of the Responding PSP (to this end, the Requesting PSP could check in its local  current copy of the EDS whether the Responding PSP supports this data element in its system). It then Immediately addresses the VOP Request to the Responding PSP. The Scheme sets a maximum execution time of five seconds (preferably 1 second or less) to execute the VOP Request from the moment the Requesting PSP addresses its VOP Request to the Responding PSP, to the moment the Requesting PSP receives the VOP Response from the Responding PSP to its initial VOP Request. The Requesting PSP and the Responding PSP may be one and the same PSP.

The Responding PSP Immediately provides the Requesting PSP with the VOP Response as appropriate. The Requesting PSP Immediately passes on the VOP Response to the Requester.

In the Inter-PSP Space, a VOP Request from the Requesting PSP concerns a single Payment Account Number-Name of the Payment Counterparty Request only or potentially includes a data element, other than the IBAN, which unambiguously identifies the Payment Counterparty (identification code) as well. If the Requester submits several Payment Account Numbers to be verified, the Requesting PSP must then send several VOP Requests in the Inter-PSP Space for each Payment Account Number concerned. The same conditions apply for the related VOP Responses.

In case of several account holders, at least a combination of the first name and of the last name pertaining to one of the account holders should be provided by the Requester. The Responding PSP performs the verification of the Payment Counterparty against the information provided by the Requester. In case of a ‘Close Match’, when submitting a name in the VOP Response, the Responding PSP provides the Requesting PSP with only name information about the Payment Counterparty as mentioned in the VOP Request. The Responding PSP does not disclose the name of any other payment account holder(s) assigned to that Payment Account Number.

The Scheme provides a messaging functionality. It can only be used to verify whether the Account Number of the Payment Counterparty belongs to the intended Payment Counterparty. Its scope is neither a payment means nor a payment instrument.

The Scheme shall not be used as a form of identification of a private or a legal person for purposes other than in relation to a payment intended by the Requester.

#### **1.5 Additional Optional Services**

The Scheme recognises that individual Participants and communities of Participants can provide complementary services based on the Scheme to meet further specific PSU expectations. These are described as Additional Optional Services (“AOS”).

The following two types of AOS are identified:

1. Additional Optional Services provided by individual PSPs to their PSUs as value-added services which are nevertheless based on the Scheme. These AOS are purely a matter for PSPs and their PSUs in the competitive space;

2. Additional Optional Services provided by local, national and pan-European communities of PSPs.

Participants may only offer AOS in accordance with the following principles:

<!-- page 14 -->

1. All AOS must not compromise interoperability of the Scheme nor create barriers to competition. The Payment Scheme Management Board (“PSMB”) should deal with any complaints or issues concerning these requirements brought to its attention in relation to compliance with the Rulebook as part of its normal procedures, as set out in the Internal Rules covered in Chapter 5 of this Rulebook;

2. AOS are part of the market space and should be established and evolve based on market needs. Based on these market needs, the EPC may incorporate commonly used AOS features into the Scheme through the change management processes set out in the Internal Rules;

3. There should be transparency in relation to community AOS. Details of community AOS should be disclosed on a publicly available website (in both local language(s) and English). These AOS are not further described in the Rulebook as they are to be generally considered as competitive offerings provided by both individual Participants and communities of Participants and are therefore out of scope.

#### **1.6 Reachability**

Section 4.4 of the Rulebook determines that only PSPs can become Participants to the Scheme.

Participants being Account-Servicing PSPs as defined under [7], commit to participate in the Scheme in the role of Requesting PSP and of Responding PSP. In the role of Responding PSP, they commit to process the VOP Requests and send VOP Responses according to the rules of the Scheme.

PSPs other than Account-Servicing PSPs as defined under [7] commit to participate in the Scheme in the role of at least Requesting PSP.

Reachability is a major assumption on which the Scheme is based and is therefore a key success factor for the Scheme.

#### **1.7 Binding Nature of the Rulebook**

Becoming a Participant in the Scheme involves signing the Adherence Agreement. By signing the Adherence Agreement, Participants agree to respect the rules described in the Rulebook. The Rulebook describes the liabilities and responsibilities of each Participant in the Scheme.

Participants are free to choose between operating processes themselves or using intermediaries or outsourcing to third parties. However, outsourcing or the use of intermediaries does not relieve Participants of their liabilities and responsibilities defined in the Rulebook.

The Rulebook covers in depth the main aspects of the inter-PSP relationships linked to the Scheme. For the relationships between a Participant and its PSU, the Rulebook specifies the minimum requirements imposed by the Scheme.

#### **1.8 Separation of the Scheme from Infrastructure**

It is a key feature of the Scheme that it provides a single set of rules, practices and standards which are then operated by individual Participants and potentially multiple infrastructure providers. Infrastructure providers include Routing and/or Verification Mechanisms (RVMs), technology platforms and networks that support them. Infrastructure is an area where market forces operate based on the decisions of Participants.

<!-- page 15 -->

The result is that the Scheme based on a single set of rules, practices and standards is operated on a fully consistent basis by multiple infrastructure providers chosen by individual Participants as the most appropriate for their needs.

#### **1.9 Other Features of the Scheme**

- The rights and obligations of Participants, and as appropriate their PSUs, are clear and unambiguous;

- VOP Request and VOP Response messages use open, industry recognised standards;

- Compliance with the Scheme ensures interoperability between Participants;

- Individual Participants are free to innovate and satisfy needs of PSUs in a competitive market place, as long as these innovations do not conflict with the Rulebook.

#### **1.10 The Business Benefits of the Scheme**

The Scheme provides potential benefits in terms of verifying the Payment Account Number, the Name of the Payment Counterparty or potentially, a data element, other than the IBAN, which unambiguously identifies the Payment Counterparty (identification code) prior to initiating a Payment Account-based Payment.

The key expected benefits are summarised as follows:

- Lays a minimum VOP service level to ensure a pan-European acceptance and reach;

- Ensures as much as possible interoperability “by design” with any existing VOP solutions or schemes;

- Supports the implementation by PSPs of an EU legislative obligation to offer VOP services to their customers;

- Helps to prevent misdirected payments from happening;

- Contributes to fight against fraud;

- Further enhances end-user experience and trust in SEPA (instant) credit transfers.

- **1.11 Common Legal Framework**

It is a prerequisite for the use of the Scheme that [7] (or provisions or binding practice substantially equivalent to those set out in Titles III and IV of [7]) and [5] are implemented or otherwise in force in the national law of SEPA countries, in accordance with the Criteria to expand the SEPA Geographical Scope, as published on the EPC’s website.

The further details as to the requirements for a common legal framework for this Scheme are spelled out in Chapter 4 of this Rulebook.

<!-- page 16 -->

### **2 ROLES OF THE SCHEME ACTORS**

This chapter describes the roles of the actors in the Scheme.

#### **2.1 Actors**

The Scheme involves three main actors:

- **The Requester:** is the natural or legal person who has the intention to initiate directly or indirectly<sup>4</sup> a Payment Account-based Payment to another natural or legal person holding a Payment Account (i.e. Payment Counterparty) at a PSP based in SEPA.

The Requester and the Payment Counterparty may be one and the same natural or legal person.

- **The Requesting PSP:** is the Participant with whom or through whom the Requester intends to make its Payment Account-based Payment. The Requesting PSP receives a Payment Account Number, a Name of the Payment Counterparty or potentially a data element, other than the IBAN, which unambiguously identifies the Payment Counterparty from the Requester (i.e., the identification code).

The Requesting PSP may also be the Requester.

The Requesting PSP must initiate the request to verify these details about the Payment Counterparty as provided by the Requester.

The Requesting PSP Instantly sends a VOP Request to the PSP holding the Payment Account of the indicated Payment Counterparty.

Upon receipt of the VOP Response, the Requesting PSP Instantly informs the Requester about the VOP Response sent by the Responding PSP as appropriate.

- **The Responding PSP:** is the Participant that receives the VOP Request from the Requesting PSP and Instantly processes that VOP Request. The Responding PSP is also obliged to Instantly send a VOP Response containing a matching result about the received details of the Payment Counterparty or the code Verification check not possible, back to the Requesting PSP.

The Responding PSP may also be the Payment Counterparty.

- The Requesting PSP and Responding PSP may be one and the same Participant.

Requesting PSPs and Responding PSPs are responsible for meeting their obligations under the Rulebook. This responsibility is irrespective of either the means or the parties by which Requesting PSPs or Responding PSPs choose to discharge those obligations and for which they remain responsible under the Scheme.

The operation of the Scheme also involves other parties indirectly:

- **Routing and/or Verification Mechanisms (RVMs)** : Requesting PSPs and/or Responding PSPs may use such mechanism to route VOP Requests and related VOP Responses, to Responding PSPs and Requesting PSPs respectively.

<!-- page 17 -->

Such RVM may even do VOPs on behalf of the Responding PSP. An RVM provides Participants with a point of entry to be connected, directly or indirectly (via another RVM), with other Participants. However, such specific approach does not relieve the Responding PSP from its obligations stipulated under the Scheme.

Entities offering such RVM services to Participants can be among others on-purpose established companies providing VOP services to Participants and/or other legal persons, payment clearing and settlement providers such as an automated clearing house, or intra-PSP and intra-group arrangements. An RVM service can result from a bilateral or multilateral agreement between Participants.

The term RVM does not necessarily connote one entity. It is possible that the Routing function and the Verification function are conducted by separate actors.

- **Payment Counterparty** : holds a Payment Account at the Responding PSP whereby this Payment Account will be the subject of the Verification Of Payee (VOP) process under the Scheme.

**EPC Directory Service (EDS):** stores and maintains all required operational data about Participants to facilitate the reachability of the  Scheme-based services offered by Participants. The managed data concern among others Scheme adherence, identification, URLs and endpoints about Participants.

Participants shall ensure that their reachability path(s) and relevant data are included in the EDS. Participants shall at least be reachable on the reachability path(s) stored in the EDS. The Requesting PSP shall use the EDS to check the Responding PSP’s participation to the scheme and may use the EDS to find the routing data necessary to send the VOP Request to the Responding PSP.

The Responding PSP shall use the EDS to check the Requesting’s PSP’s participation to the VOP scheme.

#### **2.2 The Model**

The following diagram gives an overview of the contractual relationships and interactions between the main actors.

<!-- page 18 -->

<!-- Start of picture text -->
2 Payment<br>Requester<br>Intention to initiate a payment Counterparty<br>3 4<br>Provision of payment services  Provision of Payment Account<br>under terms and conditions  under terms and conditions<br>agreed with  agreed with<br>Requesting PSP Responding PSP<br>Requesting 5 5 Responding<br>RVMs<br>PSP Using Using PSP<br>7<br>Using<br>6 6<br>EDS<br>Registered in Registered in<br>1 Scheme  1<br>Adhere to<br>Adhere to Rules<br><!-- End of picture text -->

**Figure 2:  Actors in VOP Model** - **_Illustrative_**

The actors are bound together by a number of relationships, identified on the diagram by numbers:

1. The contractual relationships underlying the Scheme to which all Participants are bound;

2. Between the Requester and the Payment Counterparty regarding the intention to initiate a payment. This may or may not be reflected in a formal legal contract. This relationship does not form part of the operation of the Scheme;

3. Between the Requester and the Requesting PSP concerning the products and services to be provided by the Requesting PSP to the Requester and their related Terms and Conditions. These products and services should at least include the initiation of SEPA (Instant) credit transfers.

Provisions for this relationship are not governed by the Scheme, but will, as a minimum, cover elements relevant to the initiation and execution of a VOP action as required by the Scheme;

4. Between the Payment Counterparty and the Responding PSP concerning the provision of a Payment Account and the related Terms and Conditions. Provisions for this relationship are not governed by the Scheme;

<!-- page 19 -->

5. As applicable, between the Requesting PSP or the Responding PSP and the selected RVM(s) concerning the Terms and Conditions of the services delivered. Provisions for these relationships are not governed by the Scheme;

6. Between the Requesting PSP or the Responding PSP and the EDS regarding the provision of a directory service;

7. As applicable, between the selected RVM(s) and the EDS regarding the provision of a directory service.

Provisions for these relationships and their functioning are not governed by the Scheme.

#### **2.3 Routing and/or Verification Mechanisms (RVMs)**

This description about the role and responsibilities of RVMs is only for information purposes.

RVMs are responsible to the Requesting PSPs and Responding PSPs that use their services. As a matter of normal practice, these mechanisms:

- Receive VOP Requests from the Requesting PSP who participates in the relevant RVM;

- Forward the VOP Requests in full and without alteration to the Responding PSP who participates in the relevant RVM if appropriate, ensuring that all data submitted by the Requester and the Requesting PSP reaches the Responding PSP;

- Forward a VOP Response from the Responding PSP in full and without alteration to the Requesting PSP;

- Provide any required risk management procedures and other related services.

The RVMs may also conduct the VOP actions on behalf of the Responding PSP and subject to an agreement between the RVM and the Responding PSP concerned. However, such approach does not relieve the Responding PSP from its obligations stipulated under the Scheme.

#### **2.4 EPC Directory Service (EDS)**

The EDS  stores and maintains all required operational data about Participants to facilitate the interoperability between the Requesting PSPs and the Responding PSPs.

The data in the EDS include among others: adherence data (identification, adherence date, supported options, etc), and API endpoints.

The registration into the EDS is mandatory for the Participants and will be subject to an adherence agreement.

Participants shall ensure that all relevant data are transmitted and included in the EDS and maintained up to date. Participants shall at least be reachable on the reachability path(s) stored in the EDS. Participants shall download the current copy of the EDS.

#### **2.5 Governing laws**

The governing laws of the agreements are as follows:

- The Rulebook is governed by Belgian law;

- The Adherence Agreement is governed by Belgian law.

#### **2.6 Relationship with Payment Service Users (PSU)**

In accordance with Chapter 4, Participants must ensure that the Terms and Conditions are effective so as to enable Participants to comply with their obligations under the Scheme.

<!-- page 20 -->

### **3 BUSINESS AND OPERATIONAL RULES**

This chapter describes the business and operational rules of the Scheme, which must be observed by Participants and by other actors as necessary such that the Scheme can function properly. It also describes the datasets used in the Scheme, and the specific data attributes within these datasets.

Datasets and attributes will be represented and transmitted using generally accepted, open, interoperable standards wherever accepted by the EPC (see Section 0.5).

#### **3.1 Naming Conventions**

This section describes the naming conventions used in this chapter.

The descriptions are based on the concepts of Process, Process-step, Attribute and Dataset.

For facilitating the reading and the use of this Rulebook, structured identification numbers are used as follows:

**Processes:** PR-xx, where xx represents the unique sequence number.

**Process-steps** : PT-xx-yy, where xx-yy is the unique sequence number in this Rulebook. **Datasets** : DS-xx, where xx represents the unique sequence number in this Rulebook. **Attributes** : AT-xx, where xx represents the unique sequence number in this Rulebook.

#### **3.2 Supported VOP Request Types**

The Scheme supports the VOP Request Types to verify the following combination of information attributes provided by or on behalf of the Requester:

#### Combination A

- Name of the Payment Counterparty

- The Payment Account Number of the Payment Counterparty

#### or

#### Combination B

- The Payment Account Number of the Payment Counterparty

- The Identifier code of the Payment Counterparty

The Payment Account Number to be verified is held by a PSP that meets the eligibility criteria set out in section 4.4. On top of this, additional information about the Payment Account Number of the Payment Counterparty can be provided (see AT-C007 in DS-01 and DS-02 (sections 3.5.1 and 3.5.2)).

In case the Payment Counterparty is a legal person, the Requester and the Requesting PSP can also agree that the Requester may submit, instead of the Name of the Payment Counterparty, a data element, other than the IBAN, which unambiguously identifies the Payment Counterparty (the identification code - see AT-E005  and AT-E013 in DS-01 and DS-02 (sections 3.5.1 and 3.5.2)). In this case, before sending the VOP Request to the Responding PSP, the Requesting PSP must verify that this data element is available in the internal system of the Responding PSP (to this end,

<!-- page 21 -->

the Requesting PSP could check in its local  current copy of the EDS whether the Responding PSP supports this data element  in its system).

In the PSU-to-PSP Space, the Requester and the Requesting PSP may agree to exchange several Requests as single items or as a bulk VOP Request.

In the Inter-PSP Space, a VOP Request from the Requesting PSP concerns a single Payment Account Number-Name of the Payment Counterparty combination or potentially Account Number- data element, other than the IBAN, which unambiguously identifies the Payment Counterparty (identification code). If the Requester requests several Payment Account Numbers to be verified, the Requesting PSP must then send a VOP Request in the Inter-PSP Space for each Payment Account Number concerned.

#### _3.2.1_ _<u>Supported VOP Response Types</u>_

The Responding PSP must provide the Requesting PSP with the Instant matching result (i.e. Match, No Match, Close Match with the Name of the Payment Counterparty, Identification code not supported/known by the Responding PSP or Verification check not possible) on the combination requested in the VOP Request, within the Maximum Execution Time defined in section 3.3.2. The dataset DS-03 (section 3.5.3) determines the content of a Response message to a VOP Request message.

Guidance for defining Match, No Match and Close Match with the Name of the Payment Counterparty is outlined in [6]. These three terms are also shortly described in Chapter 6.

Depending on the combination sent in the VOP Request, the Responding PSP should report with the appropriate type of response (AT-R001 or AT-R011) one of the following matching result:

|**Combination Payment Account Number-**<br>**Name of the Payment Counterparty**|**Combination Payment Account Number-**<br>**identification code**|
|---|---|
|• Match|• Match|
|• No Match|• No Match|
|• Close Match with the Name of the<br>Payment Counterparty|• Verification check not possible|
|• Verification check not possible||

**Table 1: Matching result scenarios**

In case the Responding PSP is not in the position to produce a matching result due to reasons other than those linked to a verification of the combination of the information attributes requested (e.g., incorrect or incomplete Payment Account Number, Payment Account Number not maintained by the Responding PSP, VOP service not available, etc), the Responding PSP provides the Requesting PSP with an accurate reason code (refer to the VOP Scheme Inter-PSP API Specifications [1]).

In case additional information is required to identify the Payment Counterparty, the attribute ATC007 ('Possible additional information about AT-C001 sent by the Requester') should be used in the VOP Request.

The Requesting PSP reports the received VOP Response unaltered to the Requester as appropriate.

<!-- page 22 -->

#### **3.3 Overview of the VOP Process & Time Cycle**

This section describes the terms used to define the Execution Time Cycle.

Section 3.4 below provides a more detailed explanation of the process.

#### _3.3.1_ _<u>Start of the VOP Execution Time Cycle</u>_

The execution time for a VOP Request shall commence when the Requesting PSP

- i) is sure that the VOP Request is related to the Requester’s intention to initiate a Payment Account-based Payment to the Payment Counterparty;

- ii) has Instantly determined that the Requester has provided the Requesting PSP with all mandatory attributes for an inter-PSP VOP processing as specified under section 3.2 and in accordance with the VOP processing conditions of the Requesting PSP; and

- iii) has applied Instantly all necessary checks on the provided attributes (e.g., correct and complete structure of the Payment Account Number).

When all necessary checks on the provided attributes have been applied with success, and, if applicable, the Requesting PSP has checked that the data element, other than the IBAN, which unambiguously identifies the Payment Counterparty (the identification code) is available in the internal system of the Responding PSP (to this end, the Requesting PSP could check in its local current copy of the EDS whether the Responding PSP supports this data element in its system), the Requesting PSP Instantly prepares a VOP Request message based on the provided attributes. The Requesting PSP completes this process by putting a Time Stamp when sending the VOP Request message (refer to attribute AT-T056). The Time Stamp (see section 3.3.2 A) marks the starting point in time of the Execution Time Cycle of the VOP Request.

#### _3.3.2_ _<u>Maximum Execution Time</u>_

#### **A. Time Stamp**

The Requesting PSP must add a Time Stamp in the VOP Request message (refer to attribute ATT056) marking the start of the Execution Time Cycle (see section 3.3.1) and the Responding PSP must add a Time Stamp in the VOP Response message (refer to attribute AT-T061). However, it is up to the Requesting PSP to decide how to calculate the execution time and therefore the time-out. It can be measured by the Requesting PSP by simply looking in its own system at the time when the VOP Request message was sent and at the time when the VOP Response message was received (i.e., without using the Timestamp attribute in the VOP messages).

#### **B. Maximum execution time**

The maximum execution time for the Requesting PSP to get the VOP Response is 5 seconds (preferably 1 second or less).

Participants are free to agree on a bilateral or multilateral basis with other Participants on a shorter maximum execution time. This lower maximum execution time only applies to those Participants that have concluded such agreement.

Once the Requesting PSP receives the VOP Response message, it must Instantly inform the Requester about the matching result (i.e. Match, No Match, Close Match with the Name of the Payment Counterparty, identification code not supported/known by the Responding PSP) or Verification check not possible.

<!-- page 23 -->

In case the Requesting PSP is not provided with a matching result in the VOP Response but with a VOP failure reason other than those linked to a verification of the combination of the information attributes requested, the Requesting PSP Instantly provides the Requester with an accurate reason for the VOP failure (refer to the VOP Scheme Inter-PSP API Specifications [1]).

In case the Requesting PSP was not provided with any VOP Response at all within the maximum execution time of 5 seconds, the Requesting PSP Instantly provides the Requester with the explanation that a VOP action could not be performed for a reason unknown to the Requesting PSP (i.e. Verification check not possible). In this case, the Requesting PSP is free to propose a way for the Requester to initiate a retry of the VOP check on the same a Payment Account-based Payment.

**In case of a Close Match the Responding PSP shall provide the Requesting PSP with the Name of the Payment Counterparty associated with the Payment Counterparty Account Number and inform the Requester accordingly.**

**When the Response received is ‘No Match’, or ‘Verification check not possible’ or no response at all has been received , the Requesting PSP also Instantly informs the Requester that authorising the Payment Account-based Payment may lead to transferring Funds to a Payment Account not held by the Payment Counterparty as indicated by the Requester.**

It should be noted that the way the Requester is informed and the content of the notification messages are left to the discretion of the Requesting PSP<sup>5</sup> .

The Requesting PSP is also free to inform the Requester in case of a ‘Match’ result.

If the Response is received after the reply to the Requester has been provided, the Requesting PSP must discard that Response.

#### **3.4 VOP Processing Flow**

The following diagram of the VOP processing flow (PR-01) identifies a number of process steps, which are described below.

> 5 For example, the Requesting PSP could use reference [11]

<!-- page 24 -->

<!-- Start of picture text -->
VOP Process (PR-01)<br>Requester Requesting PSP Inter-PSP space Responding PSP<br>PT-01.01<br>Provide Payment Account<br>Number & Name (or<br>possible other<br>identification code) about<br>Payment Counterparty PT-01.02<br>PT-01.02R Checks provided<br>Reports  data against<br>missing/ execution<br>Incorrect  conditions<br>data<br>PT-01.03<br>PT-01.04  PT-01.05<br>Formal VOP<br>Transmission of  Verifies provided<br>Request with<br>VOP Request data<br>Time Stamp<br>Receives  PT-01.06<br>P-01.07<br>matching result  PT-01.06 VOP Response<br>Receipt of VOP<br>or  Verification  PT-01.07 Transmission of  including<br>Response within<br>check is not  VOP Response matching result(s)<br>execution time<br>possible  or another reason<br> Inform about the  Close Match<br>matching result & inform<br> When Response is<br>Name of the Payment   Close Match<br>Counterparty associated with the  & provide<br>Payment Counterparty Account<br>Number as reported by the<br>Responding PSP  PT-01.07<br>   Authorising the payment   When Response is<br>may be to a Payment Account   No Match  or<br>& inform<br>not held by the intended   Verification check<br>Payment Counterparty  not possible<br>& inform<br>PT-01.07R<br> Verification<br>No VOP Response<br>check not  PT-01.07R<br>received within<br>possible<br>execution time<br><!-- End of picture text -->

**_Figure 3: VOP_ Process** **_(PR-01)_**

Note: The Requesting PSP may use an RVM to transmit the VOP Request and receive the VOP Response. The RVM then fulfils the role of Requesting PSP in the process steps PT-01.03 and PT01.07. The Responding PSP may use an RVM which may initiate VOP Responses on behalf of the Responding PSP. The RVM then fulfils the role of the Responding PSP in the process steps PT-01.05

<!-- page 25 -->

and PT-01.06. The RVMs do this from a strict processing point of view. In such specific processing approach the responsibilities and liabilities stipulated under the Scheme remain with the respective PSPs.

|**PT-01.01**|The Requester intends to initiate a Payment Account-based Payment to another<br>PSU being the Payment Counterparty holding a Payment Account at a PSP based in<br>SEPA.<br>The Requester or a party on behalf of the Requester provides the Requesting PSP<br>with the combination of information attributes as specified under section 3.2. The<br>information attributes will be submitted by any means agreed between the<br>Requester and the Requesting PSP. The data elements to be provided are defined<br>in dataset DS-01 in section 3.5.1.|
|---|---|
|**PT-01.02**|The Requesting PSP receives the information attributes.<br>It Instantly checks whether the provided information attributes fulfil the execution<br>conditions required by the procedures for an inter-PSP VOP processing under the<br>Scheme and in accordance with the VOP processing conditions of the Requesting<br>PSP. This includes all necessary checks of the structure of the Payment Account<br>Number.|
|**PT-01.02R**|In case one or more information attributes provided by the Requester are<br>incomplete or incorrect, the Requesting PSP Instantly informs the Requester about<br>the incomplete or incorrect information attributes, or as soon as practicable but<br>only in case the Requester and the Requesting PSP have agreed upfront on another<br>notification timeline.|
|**PT-01.03**|When all necessary checks on the provided attributes have been applied with<br>success, the Requesting PSP Instantly prepares a VOP Request message based on<br>the provided attributes.<br>The Requesting PSP completes this process by putting a Time Stamp in the created<br>VOP Request message. The Time Stamp (refer to attribute AT-T056), see section<br>3.3.2 A) marks the starting point in time of the Execution Time Cycle of the VOP<br>Request.|
|**PT-01.04**|The Requesting PSP Instantly sends the VOP Request message in the Inter-PSP<br>Space to ensure the Responding PSP receives the VOP Request in accordance with<br>the rules of the Scheme.<br>The data elements to be provided are defined in dataset DS-02 in section 3.5.2.<br>The Requesting PSP uses the path and any possible supplier(s) of its choice to<br>Instantly transmit its VOP Request to the Responding PSP.|
|**PT-01.05**|The Responding PSP receives the VOP Request. It Instantly verifies whether the<br>provided attributes about the Payment Counterparty, match with the<br>corresponding data kept by the Responding PSP for that Payment Counterparty.|
|**PT-01.06**|The Responding PSP Instantly sends its VOP Response message with the Instant<br>matching result to the Requesting PSP (i.e. Match, No Match, Close Match with the<br>Name of the Payment Counterparty, Identification code not supported/known by<br>the Responding PSP or Verification check not possible) within the maximum|

<!-- page 26 -->

execution time defined in section 3.3.2 into the Inter-PSP Space. The Responding PSP completes this process by putting a Time Stamp (AT-T061) in the created VOP Response message.

The Responding PSP uses any possible supplier(s) of its choice to receive and Instantly transmit its VOP Response to the Requesting PSP.

The data elements to be provided are defined in the dataset DS-03 (section 3.5.3).

**PT-01.07** The Requesting PSP receives the VOP Response from the Responding PSP.

When the VOP Response is other than a Match, the Requesting PSP Instantly informs the Requester about the Instant matching result as provided by the Responding PSP (i.e. No Match, Close Match with the Name of the Payment Counterparty, Identification code not supported/known by the Responding PSP or Verification check not possible), or as soon as practicable but only in case the Requester and the Requesting PSP have agreed upfront on another notification timeline.

In case of a Close Match the Responding PSP shall also provide the Requesting PSP with the Name of the Payment Counterparty associated with the Payment Counterparty Account Number as provided by the Responding PSP and inform the Requester accordingly.

In case the Response is No Match, or Verification check not possible or no response at all has been received, the Requesting PSP also Instantly informs the Requester that authorising the Payment Account-based Payment may lead to transferring Funds to a Payment Account not held by the Payment Counterparty as indicated by the Requester.

It should be noted that the way the Requester is informed and the content of the notification messages are left to the discretion of each Requesting PSP<sup>6</sup> . The Requesting PSP is also free to inform the Requester in case of a ‘Match’ result. The data elements to be provided are defined in the dataset DS-04 in the section 3.5.4.

**PT-01.07R** The Requesting PSP has not received any VOP Response from the Responding PSP within the maximum execution time defined in section 3.3.2.

The Requesting PSP must Instantly inform the Requester that the provided information attributes could not be verified, or as soon as practicable but only in case the Requester and the Requesting PSP have agreed upfront on another notification timeline.

The Requesting PSP also Instantly informs the Requester that authorising the Payment Account-based Payment may lead to transferring Funds to a Payment Account not held by the Payment Counterparty as indicated by the Requester. The data elements to be provided are defined in the dataset DS-04 in the section 3.5.4.

> 6 For example, the Requesting PSP could use reference [11]

<!-- page 27 -->

#### **3.5 Business Requirements for Datasets**

The datasets are the following:

**DS-01** PSU-to-PSP VOP Information Dataset **DS-02** Inter-PSP VOP Request Dataset **DS-03** Inter-PSP VOP Response Dataset

**DS-04** PSP-to-PSU VOP Information Dataset

<!-- page 28 -->

#### _3.5.1_ _<u>DS-01 The PSU-to-PSP VOP Information Dataset</u>_

|**Identification**<br>**Name**|**DS-01**<br>**The PSU-to-PSP VOP Information dataset**|
|---|---|
|**Description**|The following list of attributes represents the full range of data which may be<br>provided by the Requester or on its behalf to the Requesting PSP and<br>transported under the Scheme rules via Dataset DS-02.|
|**Attributes**<br>**contained**|• E001 The name of the Payment Counterparty (mandatory for natural persons<br>and optional for legal persons, but if not provided, then E005 must be<br>provided)<br>• E005 The identification code of the Payment Counterparty (optional, but if<br>not provided, then E001 must be provided)<br>• E013 The type of the identification code of the Payment Counterparty (E005)<br>(conditional, must be provided if E005 is provided)<br>• C001 The Payment Account Number of the Payment Counterparty<br>(mandatory)<br>• C007 Possible additional information about AT-C001 sent by the Requester<br>(optional)<br>• T014 The Requester’s reference of the VOP Request (optional)|
|**Rules applied**|In the PSU-to-PSP Space, the Requester and the Requesting PSP can agree to<br>exchange several VOP Requests as single items or as a bulk VOP Request.<br>A single Request relates to one Requester who wishes to verify a specific<br>Payment Account Number in combination with the name or potentially the<br>identification code about one specific Payment Counterparty. A bulk Request<br>relates to one Requester who wishes to verify more than one Payment Account<br>Number in combination with the name or potentially the identification code<br>about one or several Payment Counterparties.<br>When appropriate, the attributes provided by the Requester, must be sent by<br>the Requesting PSP to the Responding PSP in accordance with DS-02 (section<br>3.5.2).|

#### _3.5.2_ _<u>DS-02 The Inter-PSP VOP Request Dataset</u>_

|**Identification**|**DS-02**|
|---|---|
|**Name**|**The Inter-PSP VOP Request dataset**|
|**Description**|This dataset describes the content of the inter-PSP VOP Request message<br>(mandatory unless otherwise indicated).|
|**Attributes**<br>**contained**|• D002 The BIC of the Requesting PSP<br>• E001 The name of the Payment Counterparty (mandatory for natural<br>persons and optional for legal persons, but if not provided, then E005 must<br>be provided)|

<!-- page 29 -->

|**Identification**|**DS-02**|
|---|---|
|**Name**|**The Inter-PSP VOP Request dataset**|
||• E005 The identification code of the Payment Counterparty (optional, but if<br>not provided, then E001 must be provided)<br>• E013 The type of the identification code of the Payment Counterparty<br>(E005) (conditional, must be provided if E005 is provided)<br>• C001 The Payment Account Number of the Payment Counterparty<br>• C002 The BIC of the Responding PSP<br>• C007 Possible additional information about AT-C001 sent by the Requester<br>(optional)<br>• T054 The Requesting PSP’s reference number of the VOP Request<br>• T056 Time Stamp of the VOP Request|
|**Technical**<br>**characteristics**|From a business perspective, inter-PSP VOP Requests are always considered to<br>be single requests, containing just one Payment Account Number of the<br>Payment Counterparty (C001) and the name of just one Payment Counterparty<br>(E001) or the identification code of just one Payment Counterparty (E005).|
|**Rules applied**|The attributes that are provided in DS-01 must be forwarded via DS-02 to the<br>Responding PSP.<br>The attributes E001 The name of the Payment Counterparty and E005 The<br>identification code of the Payment Counterparty are mutually exclusive.|
|**Remarks**|These attributes reflect business requirements and do not prescribe fields in<br>the VOP Scheme Inter-PSP API specifications as defined in section 0.5.|

#### _3.5.3_ _<u>DS-03 The Inter-PSP VOP Response Dataset</u>_

|**Identification**|**DS-03**|
|---|---|
|**Name**|**The Inter-PSP VOP Response Dataset**|
|**Description**|This dataset describes the content of a response message to a VOP Request<br>message (mandatory unless otherwise indicated). It is sent Instantly by the<br>Responding PSP up to the Requesting PSP within the maximum execution<br>timeline defined in section 3.3.2.|
||The Responding PSP Instantly provides the Requesting PSP with the Instant<br>matching result (i.e. Match, No Match, Close Match with the Name of the<br>Payment Counterparty, Identification code not supported/known by the<br>Responding PSP or Verification check not possible).|
|**Attributes**|• D002 The BIC of the Requesting PSP (optional)|
|**contained**|• T054 The Requesting PSP’s reference number of the VOP Request|
||• T061 Time Stamp of the VOP Response|

<!-- page 30 -->

|**Identification**|**DS-03**|
|---|---|
|**Name**|**The Inter-PSP VOP Response Dataset**|
||• R001 The type of response to the Inter-PSP VOP Request message on the<br>combination Payment Account Number-Name of the Payment Counterparty<br>(conditional, if E001 was provided in DS-02)|
||• R010 The name of the Payment Counterparty as reported by Responding<br>PSP (conditional, limited to Close Match only)|
||• R011 The type of response to the Inter-PSP VOP Request message on the<br>combination Payment Account Number-other identification code of the<br>Payment Counterparty (conditional, if E005 was provided in DS-02)|

#### _3.5.4_ _<u>DS-04 PSP-to-PSU VOP Information Dataset</u>_

|**Identification**|**DS-04**|
|---|---|
|**Name**|**The PSP-to-PSU VOP information dataset**|
|**Description**|Description of the full range of data that a Requesting PSP can make available to<br>the Requester.<br>The Requesting PSP Instantly provides the Requester with the data, or as soon as<br>practicable but only in case the Requester and the Requesting PSP have agreed<br>upfront on another notification timeline.|
|**Attributes**<br>**contained**|• T014 The Requester’s reference of the VOP Request (conditional, if it was<br>provided in DS-01 ))<br>• R001 The type of response to the Inter-PSP VOP Request message on the<br>combination Payment Account Number-Name of the Payment Counterparty<br>(conditional, if AT-E001 was provided in DS-01)<br>• R010 The name of the Payment Counterparty as reported by Responding PSP<br>(conditional, limited to Close Match only)<br>• R011 The type of response to the Inter-PSP VOP Request message on the<br>combination Payment Account Number-other identification code of the<br>Payment Counterparty (conditional, if AT-E005 was provided in DS-01)|
|**Rules applied**|The data to be shared with the Requester will be submitted by any means agreed<br>between the Requester and the Requesting PSP.|

<!-- page 31 -->

#### **3.6 Business Requirements for Attributes**

This section defines the business requirements for the attributes used by the Scheme. The attributes used in the VOP datasets are described below. Attribute numbering is as follows:

- AT- **P** xxx for attributes related to the **P** ayer (i.e. Requester);

- AT- **E** xxx for attributes related to the Paye **e** (i.e. Payment Counterparty);

- AT- **D** xxx for attributes related to the Payer’s PSP (‘ **D** ebtor agent’);

- AT- **C** xxx for attributes related to the Payee’s PSP (‘ **C** reditor agent’);

- AT-Txxx for attributes related to the VOP ‘ **T** ransaction’ (i.e. the VOP Request) and which may be provided as well in VOP Responses;

- AT- **R** xxx for attributes only related to VOP **R** esponses.

This numbering is only for cross referencing purposes within the Rulebook.

|AT-E001|The name of the Payment Counterparty|
|---|---|
|AT-E005|The identification code of the Payment Counterparty|
|AT-E013|The type of the identification code of the Payment Counterparty (E005)|
|AT-C001|The Payment Account Number of the Payment Counterparty|
|AT-C002|The BIC of the Responding PSP|
|AT-C007|Possible additional information about AT-C001 sent by the Requester|
|AT-D002|The BIC of the Requesting PSP|
|AT-T014|The Requester’s reference of the VOP Request|
|AT-T054|The Requesting PSP’s reference number of the VOP Request|
|AT-T056|Time Stamp of the VOP Request|
|AT-T061|Time Stamp of the VOP Response|
|AT-R001|The type of response to the Inter-PSP VOP Request message on the combination<br>Payment Account Number-Name of the Payment Counterparty|
|AT-R010|The name of the Payment Counterparty as reported by Responding PSP|
|AT-R011|The type of response to the Inter-PSP VOP Request message on the combination<br>Payment Account Number-other identification code of the Payment Counterparty|

<!-- page 32 -->

#### _3.6.1_ _<u>Attribute Details</u>_

|**Identification:**|**AT-E001**|
|---|---|
|**Name:**|**The name of the Payment Counterparty**|
|**Description:**|The name of the Payment Counterparty (i.e. Payee) as supplied by the Requester<br>whom the Requester intends to initiate a Payment Account-based Payment to.|
||The name of the payee means, in respect of a natural person, the name and<br>surname and, in respect of a legal person, the legal or commercial name.|

|**Identification:**|**AT-E005**|
|---|---|
|**Name:**|**The identification code of the Payment Counterparty**|
|**Description:**|A code potentially supplied by the Requester  instead of AT-E001 and to be<br>delivered unaltered to the Responding PSP. Such code, other than the IBAN, must<br>unambiguously identify the Payment Counterparty.|
||Examples of AT-E005 are a VAT number, a LEI, a company registration code, a<br>social security code, an electronic ID.|

|**Identification:**|**AT-E013**|
|---|---|
|**Name:**|**The type of the identification code of the Payment Counterparty (E005)**|
|**Description:**|The type of the identification code of the Payment Counterparty (E005) is<br>information on the high-level nature of E005. It can have different goals: allow the<br>Requesting PSP to offer a specific processing agreed with the Requester, or allow<br>the Responding PSP to apply a specific processing.<br>The type of identification code used needs to be listed as a supported type of<br>code in the EDS.|
|**Value range:**|Any standardised code types (preferably ISO) are accepted.|

|**Identification:**|**AT-C001**|
|---|---|
|**Name:**|**The Payment Account Number of the Payment Counterparty**|
|**Description:**|The International Bank Account Number (IBAN) used to uniquely identify the<br>Payment Account of a Payment Service User at a PSP.<br>The ISO standard 13616 applies.|
|**Identification:**|**AT-C002**|
|**Name:**|**The BIC of the Responding PSP**|
|**Description:**|Only an 11 character ISO code assigned by SWIFT and used to identify a financial<br>institution in financial transactions is allowed (see also Chapter 6).|

<!-- page 33 -->

|**Identification:**<br>**Name:**|**AT-C007**<br>**Possible additional information about AT-C001 sent by the Requester**|
|---|---|
|**Description:**|Additional information about AT-C001, required to identify the Payment<br>Counterparty and being meaningful to the Requester, to the intended Payment<br>Counterparty and possibly to the Responding PSP.<br>This additional information represents or relates to a sub-account held by the<br>intended Payment Counterparty itself. Funds eventually credited on this sub-<br>account are firstly booked on AT-C001 ‘The Payment Account Number of the<br>Payment Counterparty’ held by the Responding PSP.<br>The information is provided by the Requester or on its behalf to the Requesting<br>PSP in DS-01 (section 3.5.1). This attribute must be passed on in DS-02 (section<br>3.5.2).  The Requesting PSPs should populate the information related to sub-<br>accounts in the attribute AT-C007 (“Possible additional information about AT-<br>C001 sent by the Requester”). It is up to the Requesting PSPs and/or the Payment<br>Counterparty to instruct/agree with the Requester how to receive this<br>information.<br>This additional information can be of added value for the Responding PSP in<br>formulating its Response to the VOP Request message. It is up to Responding PSP<br>to define how the handle the matching process and how to determine its results<br>(refer to [6]).<br>This attribute shall not be used as an alternative to the attribute AT-E005 ‘The<br>identification code of the Payment Counterparty’.|
|**Identification:**|**AT-D002**|
|**Name:**|**The BIC of the Requesting PSP**|
|**Description:**|Only an 11 character ISO code assigned by SWIFT and used to identify a financial<br>institution in financial transactions is allowed (see also Chapter 6).|
|**Identification:**|**AT-T014**|
|**Name:**|**The Requester’s reference of the VOP Request**|
|**Description:**|This reference identifies for a given Requester each VOP Request presented to the<br>Requesting PSP, in a unique way. The Requester shall not request for any other<br>referencing information to be returned to him in order to identify a VOP Request.<br>The Requester must define the internal structure of this reference; it can only be<br>expected to be meaningful to the Requester.|
|**Value range:**|If no reference is provided by the Requester, this attribute has default value “Not<br>provided”.|
|**Identification:**|**AT-T054**|
|**Name:**|**The Requesting PSP’s reference of the VOP Request message**|

<!-- page 34 -->

|**Description:**|The unique reference of the VOP Request given by the Requesting PSP, which is to|
|---|---|
||be delivered unaltered to the Responding PSP.|

|**Identification:**|**AT-T056**|
|---|---|
|**Name:**|**Time Stamp of the VOP Request**|
|**Description:**|This Time Stamp defines the start of maximum execution time defined in section|
||3.3.2 and is inserted by the Requesting PSP. The Time Stamp must be|
||unambiguous and at least include milliseconds.|

|**Identification:**|**AT-T061**|
|---|---|
|**Name:**|**Time Stamp of the VOP Response**|
|**Description:**|This Time Stamp is inserted by the Responding PSP. It defines the moment when<br>the Responding PSP has sent its VOP Response to the Requesting PSP. The Time<br>Stamp must be unambiguous and at least include milliseconds.<br>This attribute can be used to monitor the response time.|

|**Identification:**|**AT-R001**|
|---|---|
|**Name:**|**The type of response to the Inter-PSP VOP Request message on the combination**<br>**Payment Account Number-Name of the Payment Counterparty**|
|**Description:**|This code allows to identify the type of response to the Inter-PSP VOP Request<br>message for the combination of the Name of the Payment Counterparty and the<br>Payment Account Number of the Payment Counterparty.|
|**Value range:**|• Match|
||• No Match|
||• Close Match with the Name of the Payment Counterparty|
||• Verification check not possible|

|**Identification:**|**AT-R010**|
|---|---|
|**Name:**|**The name of the Payment Counterparty as reported by Responding PSP**|
|**Description:**|The name of the Payment Counterparty as supplied by the Responding PSP back<br>to the Requesting PSP and the Requester in case AT-R001 indicates Close Match.|
||**The use of this attribute is limited to Close Match only.**|

<!-- page 35 -->

|**Identification:**|**AT-R011**|
|---|---|
|**Name:**|**The type of response to the Inter-PSP VOP Request message on the combination**<br>**Payment Account Number-other identification code of the Payment**<br>**Counterparty**|
|**Description:**|This code allows to identify the type of response to the Inter-PSP VOP Request<br>message for the combination of the Payment Account Number of the Payment<br>Counterparty and a code that unambiguously identifies the Payment Counterparty<br>(i.e. attribute AT-E005).|
|**Value range:**|• Match|
||• No Match|
||• Verification check not possible|

<!-- page 36 -->

### **4 RIGHTS AND OBLIGATIONS OF PARTICIPANTS**

#### **4.1 The Scheme**

Participation in the VOP Scheme is optional and based on compliance with the following guiding principles:

- Participants from all countries in SEPA participate on the basis that the level playing field principle is respected;

- All adhering Participants shall comply with the VOP Scheme Rulebook on the same basis as all other Participants;

- All adhering participants shall register into the EPC Directory Service (EDS) as ‘default’ directory to ensure a minimum reachability and interoperability;

- Participants need to comply with provisions of the SEPA Regulation as amended by the Instant Payments Regulation ([5]), the Regulation on Information  accompanying Transfers of Funds ([5]) and the provisions of Title III and Title IV of [7] affecting credit transfers enabled by the VOP Scheme, as applicable or extended to them in accordance with the Criteria to expand the SEPA Geographical Scope, as published on the EPC’s website.

#### **4.2 Compliance with the Rulebook**

A Participant shall comply with:

- The Rulebook, including amendments as and when they are made and properly communicated to Participants;

- The VOP Scheme Inter-PSP API specifications;

- The API Security Framework;

- The EDS requirements;

- The Internal Rules, as set out in Chapter 5 to this Rulebook;

- Any validly made order or notice issued as part of the VOP processes under the Rulebook and the Internal Rules.

The parties to the Rulebook are the EPC and each Participant.

The Rulebook is a multilateral agreement comprising contracts between:

- The EPC and each Participant; and

- Each Participant and every other Participant.

A person who is not a party to the Rulebook shall have no rights or obligations under the Rulebook.

A Participant shall procure that its employees, its agents and the employees of its agents comply with all applicable obligations under the Rulebook.

#### **4.3 Reachability**

Participants being Account-Servicing PSPs as defined under [7], shall participate in the Scheme in the role of Requesting PSP and of Responding PSP. In the role of Requesting PSP and Responding

<!-- page 37 -->

PSP, they shall process the VOP Requests and send VOP Responses according to the rules of the Scheme.

Participants being PSPs other than Account-Servicing PSPs as defined under [7] shall participate in the Scheme in the role of at least Requesting PSP. In the role of Requesting PSP, they shall initiate VOP Requests according to the rules of the Scheme.

There are several ways for Participants to send and receive VOP Requests and VOP Responses to and from other Participants across SEPA.

A Participant can use the operational services of an RVM to assist in the provision of its services to Requesters and Requesting PSPs.

Participants can choose any solution or a combination of solutions, as long as Reachability and compliance with the Scheme are effectively ensured. A Participant uses the services of an RVM at its own risk under its sole responsibility.

It is recognized that a Participant may temporarily not be reachable in exceptional circumstances.

#### **4.4 Eligibility for participation**

In order to be eligible as a Participant, a Participant must at all times:

1. Be licensed as a PSP as defined under [7] and [5].

2. Be either incorporated and licensed in a SEPA country or territory, or licensed by an appropriate EEA regulatory body;

3. Be able to pay its debts as they fall due, and not be insolvent as defined in accordance with any insolvency law applicable to the Participant;

4. Maintain a sufficient level of liquidity and capital in accordance with regulatory requirements to which it is subject;

5. Comply fully with applicable regulations in respect of money laundering, sanctions restrictions and terrorist financing;

6. Develop and effect operational and risk control measures appropriate to the business undertaken by the Participant.

Applicants which fall within one of the following categories shall be deemed automatically to be eligible under this section:

1. A credit institution which is authorised in accordance with Article 8 (1) of Directive 2013/36/EU by a state which is a member of the European Economic Area;

2. The institutions referred to in points (2) to (23) of Article 2 (5) of Directive (EU) 2013/36/EU;

3. Institutions/entities/undertakings, incorporated in a non-EEA country to which the geographical scope of the SEPA payment schemes has been extended, that have been licensed by the relevant National Competent Authority in accordance with the applicable requirements, and are listed under the document [4].

An applicant which has been authorised as a payment institution under Article 11 of [7], or any other payment service provider listed in Article 1, (1) of [7], shall be deemed automatically to have met the following eligibility criteria:

1. Be active in the business of providing banking and/or payment services to Payment Service Users;

<!-- page 38 -->

2. Be either incorporated and licensed in a SEPA country or territory or licensed by an appropriate EEA regulatory body;

3. Comply fully with applicable regulations in respect of money laundering, sanctions restrictions and terrorist financing;

4. Develop and effect operational and risk control measures appropriate to the business undertaken by the Participant.

Furthermore, an applicant which is the treasury of a sovereign state shall not be required to establish:

1. That it is able to pay its debts as they fall due or that it is not insolvent; or

2. That it meets rating or other criteria set under the terms of the Scheme for the purpose of establishing its ability to meet its financial obligations;

3. Unless there are exceptional circumstances or the applicant is not the treasury of an EEA member state or Switzerland.

However, the Secretariat may request such an applicant to demonstrate (in its legal opinion or otherwise) that it is the treasury of the state itself, and not the treasury of an organ or entity under the control of the state.

A Participant shall notify the Secretariat Immediately of any matter that is material to the Participant's eligibility as a Participant under this section 4.4. The Secretariat shall take reasonable steps to bring such notifications to the attention of all other Participants and the PSMB.

#### **4.5 Becoming a Participant**

Any undertaking which is eligible under section 4.4 above may apply to become a Participant.

Applications shall be submitted to the EPC in accordance with its application procedures as set out in the Internal Rules.

To apply to become a Participant, an undertaking shall submit to the EPC an executed and original Adherence Agreement and submit Supporting Documentation to the EPC. A Participant may appoint an agent to complete an Adherence Agreement on its behalf.  If the latter procedure is adopted, the Participant undertakes all rights and obligations under the Rulebook and the documents specified in section 4.2 above as if it had completed the Adherence Agreement itself.

The EPC may require additional information from the applicant in support of its application.

An applicant becomes a Participant on an admission date specified by the EPC in accordance with the Internal Rules. Names of applicants which will become Participants at a future date may be pre-published, and a date designated and published when they will become Participants.

In consideration of the mutual obligations constituted by the Rulebook, an applicant agrees to be bound by, becomes subject to and shall enjoy the benefits of, the Rulebook upon becoming a Participant.

If the application to become a Participant is rejected, the applicant shall receive notice of such in writing and be provided with a statement of the reasons for such rejection.

Upon receipt of such a written rejection, the applicant may appeal against the decision in accordance with the Internal Rules.

<!-- page 39 -->

#### **4.6 List of VOP Participants**

The List of VOP Participants is maintained in good and up-to-date order and is available to Participants when issued or updated.

Such list contains:

- Current contact details for each Participant for the purpose of enabling notices to be served on Participants in accordance with the Rulebook;

- The date on which each Participant attained Participant status;

- Details of undertakings which have been removed from the list, including the date of their removal; and

- Such other information as is considered appropriate in the interests of the effective management of the Scheme.

Any changes to operational, contacting or invoicing details will be provided by Participants in accordance with the Scheme management process as stipulated in the Internal Rules.

By submitting an application to become a Participant, an undertaking consents to publication of the details referred to in this section 4.6.

Each Participant will also be requested to provide certain information (operational data needed to ensure a proper routing of the VOP Requests and Responses) to the EDS. The EDS will make these information available to the other Participants. This will be further described in the EDS requirements [10] and in the ASF document [8].

#### **4.7 Obligations of a Requesting PSP**

In respect of each of its Requesters, a Requesting PSP shall:

1. Ensure that Terms and Conditions exist governing the provision and use of services relating to the Scheme, in accordance with applicable law;

2. Ensure that such Terms and Conditions make adequate provision for the Requesting PSP's succession (e.g. through merger or acquisition);

3. Ensure that such Terms and Conditions are consistent with the Rulebook and that such Terms and Conditions include relevant obligations or restrictions, that services based on the Scheme may not be used for any other purposes than confirming information in relation to actual payment transactions (including the Requesting PSP’s need to screen information);

4. Ensure that such Terms and Conditions contains a requirement that the Requester has the legitimate right to collect the Payment Counterparty information and furthermore initiate the Request with the collected information about the Payment Counterparty;

5. Provide the Requester with adequate information  on Match/Close Match/No Match scenarios and the implications pertaining to the authorisation and execution of a payment transaction on the grounds of a Close Match/No Match, Verification check not possible,  Identification code not supported/known by the Responding PSP, or no response at all, as defined under [6];

6. Be able to process VOP Requests and the related VOP Responses as defined in the Rulebook, 24 hours a day on all Calendar Days of the year. This includes all business continuity arrangements set up by the Requesting PSP itself or on behalf of the Requesting PSP to

<!-- page 40 -->

guarantee the processing of VOP Requests and the related VOP Responses. However, planned maintenance windows can be defined;

7. Apply the standards set out in the VOP Scheme Inter-PSP API specifications to the sending of its VOP Requests;

8. Provide the Responding PSP with the required information attributes (as described in DS-02, in Chapter 3) in sufficient time and manner to allow the Responding PSP to comply with its obligations under the Rulebook;

9. Identify the VOP Request to the Responding PSP as a VOP Request made under the terms of the Scheme;

10. Treat any VOP Request not fulfilling the requirements of the Rulebook outside the Scheme or decline to process such instruction;

11. Provide the Requesters with the means of initiating VOP Requests and accepting the applicable data and format requirements;

12. Ensure the authenticity and validity of the Requester’s instructions;

13. Validate each VOP Request, accept (subject to account status and the terms of its agreement with the Requester) each valid VOP Request, and reject each invalid VOP Request. For these purposes, validation includes checking the plausibility of the Payment Account Number of the Payment Counterparty and when requested by the Requester, the validity of other data elements of the Responding PSP;

14. Provide an explanation to the Requester of the reason for rejecting any VOP Request in a manner and within a timeframe as may be agreed with the Requester;

15. Following acceptance of a VOP Request, route Immediately the VOP Request to the specified Responding PSP;

16. Provide an explanation to the Requester and/or the Responding PSP as to how a VOP Request and/or VOP Response has been processed and provide the Requester with all reasonably requested information in the event of a dispute;

17. Make reasonable efforts to ensure that i) the Requester is not misusing services based on the Scheme; ii) it will take appropriate actions towards any Requester who is misusing the services based on the Scheme, or is not acting in accordance with relevant applicable law;

18. In case a Response other than a Match is received or no Response at all has been received from the Responding PSP within the time defined in section 3.3.2, Instantly inform the Requester that authorising the Payment Account-based Payment may lead to transferring Funds to a Payment Account not held by the Payment Counterparty as indicated by the Requester;

19. Only process and store the information received from the Responding PSP on the VOP Response for the purpose of providing a Response about such information to the Requester and/or dispute resolution;

20. Comply with applicable provisions issued from time to time in relation to risk management as set out in the Rulebook and ANNEX II;

21. Ensure the ongoing compliance of its own rules, procedures and agreements with the laws, regulations and generic supervisory requirements applicable to them;

<!-- page 41 -->

22. Enter into an agreement with Requesters governing the provision and use of services relating to the Scheme only after applying the principles of Know Your Customer;

23. Ensure that such agreement is consistent with the Rulebook and that such agreement is complete, unambiguous and enforceable;

24. Enter into legally binding agreements with their RVM(s) covering all functions performed by those providers in direct connection with the Scheme, ensure that such agreements are complete, unambiguous and enforceable on each contractual party and safeguard the ongoing compliance of such agreements with the laws applicable to them;

25. Require the RVM(s) to which it may be connected to act in compliance with the Scheme rules;

26. Provide Requesters with adequate information on their risks as well as the respective rights and obligations of the Requester, Requesting PSP and the Responding PSP, where relevant, including those specified in the applicable legislation, in relation to the VOP as well as to the Scheme in question, and information about the service level offered and any charges that apply to the service being performed;

27. Immediately (without undue delay) report to the EPC about unmitigated Risks of scheme-wide Importance and about Major Incidents that affect the smooth functioning of the Scheme;

28. Without delay report to the EPC about issues or complaints related to VOP Requests and VOP Responses that were raised by Requesters and about internal or external audit findings, where such issues, complaints or findings may reasonably be of scheme-wide importance;

29. In case a Requesting PSP is also the Requester of the VOP Request, the provisions of the present section apply subject to applicable law.

It is a precondition to the Requesting PSP's obligations in respect of a VOP Request, that the Payment Counterparty has provided to the Requester the Payment Account Number of the Payment Counterparty.

A Requesting PSP shall oblige each of its Requesters, in relation to any VOP Request which the Requesting PSP accepts, in accordance with the relevant requirements set out in the Rulebook, to:

30. Provide sufficient information for the Responding PSP to make the VOP in compliance with the Rulebook;

31. Supply the required data to perform the VOP accurately, consistently, and completely, as appropriate and in accordance with applicable law.

#### **4.8 Obligations of a Responding PSP**

In respect of each Requesting PSP, a Responding PSP shall:

1. Ensure that Terms and Conditions exist governing the provision and use of services relating to the Scheme, in accordance with applicable law;

2. Ensure that such Terms and Conditions make adequate provision for the Responding PSP's succession (e.g. through merger or acquisition);

3. Be able to Instantly process VOP Requests and Instantly initiate VOP Responses as defined in the Rulebook, 24 hours a day on all Calendar Days of the year. This includes all business continuity arrangements set up by the Responding PSP itself or on behalf of the Responding

<!-- page 42 -->

PSP to guarantee the processing of VOP Requests and the initiation of VOP Responses. However, planned maintenance windows can be defined;

4. Provide the Requesting PSP with a VOP Response message containing the Instant matching result, and where applicable, the Name of the Payment Counterparty,  in accordance with the laws applicable to the Responding PSP, or any another data elements, other than the IBAN, which unambiguously identify the Payment Counterparty (the identification code),  in accordance with the laws applicable to the Responding PSP, or with another reason, within the time defined in section 3.3.2;

5. Enter into a contract directly or indirectly with a possible RVM on the basis of terms that would enable it to deliver on its VOP Response obligations as defined in the Rulebook towards the Requesting PSP and other processing obligations described in the Rulebook;

6. Apply the standards set out in the VOP Scheme Inter-PSP API specifications to the provision of VOP Responses to the Requesting PSPs;

7. Validate the syntax of the VOP Request, accept it if it is in accordance with the requirements of the Rulebook, and provide the Requesting PSP with an appropriate reason code if the VOP Request is invalid or incomplete;

8. In the event of a dispute, provide the Requesting PSP with an explanation as to how a VOP Request has been processed and any further information reasonably requested;

9. Comply with applicable provisions issued from time to time in relation to risk management as set out in the Rulebook and ANNEX II;

10. Ensure the ongoing compliance of its own rules, procedures and agreements with the laws, regulations and generic supervisory requirements applicable to them;

11. Ensure that any relevant agreement is consistent with the Rulebook and that such agreement is complete, unambiguous and enforceable;

12. Enter into legally binding agreements with their RVM(s) covering all functions performed by those providers in direct connection with the Scheme, ensure that such agreements are complete, unambiguous and enforceable on each contractual party and safeguard the ongoing compliance of such agreements with the laws applicable to them;

13. Require the RVM(s) to which it may be connected to act in compliance with the Scheme rules;

14. Immediately (without undue delay) report to the EPC about unmitigated Risks of scheme-wide Importance and about Major Incidents that affect the smooth functioning of the Scheme;

15. Without delay report to the EPC about issues or complaints related to VOP Requests and VOP Responses that were raised by Requesting PSPs or Requesters and about internal or external audit findings, where such issues, complaints or findings may reasonably be of scheme-wide importance;

16. In case a Responding PSP is also the Payment Counterparty of the VOP Request, the provisions of the present section apply subject to applicable law.

17. Only process and store the information received from the Requesting PSP on the VOP Request for the purpose of providing a Response about such information to the Requester and/or dispute resolution;

<!-- page 43 -->

18. Enter into an agreement with Payment Counterparties governing the provision and use of services relating to the Scheme only after applying the principles of Know Your Customer.

#### **4.9 Limitation of Liability**

#### _4.9.1_ _<u>Compensation for Breach of the Rulebook</u>_

A Participant who is party to a VOP Request shall be liable to the other Participant who is also party to that VOP Request for the financial damage (referred to as a "Loss"), arising out of or in connection with:

1. Any breach of the Rulebook relating to the VOP Request or the related VOP Response by the relevant Participant, its employees or agents;

2. Any negligent act or omission of the relevant Participant, its employees or agents relating to the VOP Request or the related VOP Response insofar as relevant to the operation of the Scheme;

3. Any operational failure of the relevant Participant, its employees or agents relating to the VOP Request or the related VOP Response insofar as relevant to the operation of the Scheme.

A Party suffering Loss shall take all reasonable measures to mitigate the Loss occurred.

#### _4.9.2_ _<u>Limits on Liability between Scheme Participants under the Rulebook</u>_

A Participant's liability under the Rulebook is limited as follows:

1. The maximum amount which may be claimed in respect of a Loss is the amount of the Payment Account-based Payment related to the specific VOP Request and the related VOP Response;

2. The cap on liability applies even if there has been gross negligence by the liable Participant, its employees or agents;

3. The cap on liability does not apply in the event of wilful intent by the liable Participant, or by the Participant's employees or agents;

4. A Loss which results from action taken to limit or manage risk shall not be claimed;

Limits on liability under the Rulebook are between Participants only, and are without prejudice to any claim or right of action available under applicable law or other contractual arrangements.

For a Loss arising out of circumstances beyond a Participant control, such as force majeure/acts of God, the related provisions on liability are to be addressed within the contractual arrangements that the Participant has in place with its agents (including RVMs) and their PSUs.

#### **4.10 Liability of the EPC**

The EPC, its agents, employees or the employees of its agents shall not be liable for anything done or omitted in the exercise of any discretion under the Rulebook unless it is shown that the act or omission was effected in bad faith.

The EPC, its agents, its employees and the employees of its agents shall not be liable for any losses which are not foreseeable.

#### **4.11 Termination**

A Participant may terminate its status as a Participant by giving no less than six months' prior written notice to the EPC, such notice to take effect on a designated day (for which purpose such a

<!-- page 44 -->

day will be designated at least one day for each month).  As soon as reasonably practicable after receipt of such notice, it or a summary of it shall be published to all other Participants in an appropriate manner.

Notwithstanding the previous paragraph, upon receipt of the Participant’s notice of termination by the EPC, the Participant and the EPC may mutually agree for the termination to take effect on any day prior to the relevant designated day.

A former Participant shall continue to be subject to the Rulebook in respect of all activities which were conducted prior to termination of its status as a Participant and which were subject to the Rulebook, until the date on which all obligations to which it was subject under the Rulebook prior to termination have been satisfied.

Upon termination of its status as a Participant, an undertaking shall not incur any new obligations under the Rulebook. Furthermore, upon such termination, the remaining Participants shall not incur any new obligations under the Rulebook in respect of such undertaking's prior status as a Participant. In particular, no new VOP obligations may be incurred by the former Participant or in favour of the former Participant.

The effective date of termination of a Participant's status as a Participant is (where the Participant has given notice in accordance with the first paragraph of section 4.11) the effective date of such notice, or (in any other case) the date on which the Participant's name is deleted from the List of VOP Participants, and as of that date the Participant's rights and obligations under the Rulebook shall cease to have effect except as stated in this section 4.11.

The sections 4.9, 4.10, 4.12 and the Internal Rules of the Rulebook shall continue to be enforceable against a Participant, notwithstanding termination of such Participant’s status as a Participant.

#### **4.12 Intellectual Property**

The Participants acknowledge that any copyright in the Rulebook belongs to the EPC. The Participants shall not assert contrary claims, or deal with the Rulebook in a manner that infringes or is likely to infringe the copyright held by the EPC in the Rulebook.

#### **4.13 Contractual provisions**

The Rulebook contains legal obligations which are binding on the Participants and which are enforceable against a Participant by the EPC or another Participant.  The whole Rulebook is intended to have legal effect.  In the event of any inconsistency between the provisions of the Rulebook, the provisions of this Chapter 4 shall prevail. Subject to the prevalence of provisions in this Chapter 4, the provisions of Chapter 3 shall prevail over any other provision in the Rulebook.

In the event of an inconsistency between the provisions of the Rulebook and any other agreement or convention between the Participants and the EPC in relation to the subject matter of this Rulebook, the provisions of this Rulebook shall prevail.

The terms of each agreement governing the provision and use of services relating to the Scheme between the Requester and the Requesting PSP shall continue for the benefit of the successors and permitted assignees of any relevant party.

Any reference in the Rulebook to statutes or statutory instruments shall be to such statutes or statutory instruments as amended or replaced from time to time.

<!-- page 45 -->

Every document that is required to be provided under the Rulebook shall be provided in the English language.

Any reference in the Rulebook to a person or an undertaking (howsoever described) shall include its successors.

Headings in the Rulebook are used for ease of reference only.

The Rulebook is governed by, and shall be construed in accordance with, Belgian law.

The Rulebook is drawn up in the English language. If the Rulebook is translated into any other language, the English language text prevails.

#### **4.14 Application of the EU legislation between Participants**

Each Participant that is not subject to [7][5] under its national law shall vis-à-vis other Participants and vis-à-vis its PSUs and to the extent permitted by the national law applicable to such Participant, comply with and perform obligations that are substantially equivalent to those provisions of [7] which are relevant for VOP.

Further, each Participant (whether or not subject to [7]) shall refrain, to the extent reasonably possible, from exercising any rights accorded to it under its national law vis-à-vis other Participants and vis-à-vis its PSUs that either conflict or that could potentially conflict with the provisions of [7].

The obligations of each Participant (whether or not subject to [7]) under the Rulebook shall apply notwithstanding that [7] is limited in its geographical scope.

The above principles apply mutatis mutandis to each Participant with respect to the provisions of Article 5 and the Annex of the SEPA Regulation [5] and PSD2 [7] in accordance with the Criteria to expand the SEPA Geographical Scope, as published on the EPC’s website.

<!-- page 46 -->

### **5 VERIFICATION OF PAYEE SCHEME MANAGEMENT**

The Verification Of Payee (VOP) Scheme Management Entity is EPC AISBL acting in accordance with the EPC By-Laws.

The VOP Scheme Management (‘Scheme Management’) comprises two functions. The first function involves the administration of the Scheme and the process of maintaining and managing the evolution of the Scheme, and the second function involves ensuring compliance with their rules.

The detailed rules that describe the operation of these functions are set out in the Internal Rules of the VOP Scheme Management under this Chapter of the Rulebook and in the Dispute Resolution Committee (DRC) Mandate.

#### **5.1 Verification Of Payee Working Group (VOP WG)**

#### _5.1.1_ _<u>Composition of the VOP WG</u>_

The VOP WG will consist of a maximum of 35 members drawn from representatives of EPC Members and Associate Members, and other qualified nominees.

The composition of the VOP WG will be initiated by the Nominating and Governance Committee (NGC), with a call for candidates published through the EPC Secretariat. The PSMB will approve the final composition. The same procedure will apply to subsequent vacancies and additions.

Replacements of VOP WG members during a mandate term are subject to NGC approval only. This rule does not apply to the role of Chair, the appointment of which as well as any subsequent changes during the mandate term require the endorsement of the PSMB. A limited number of observers may be appointed according to the procedure defined in the Internal Rules of the EPC (EPC149-19).

One alternate may be appointed to each VOP WG member, subject to NGC approval. An alternate shall be appointed for the duration of the mandate of the relevant VOP WG member and may only attend a VOP WG meeting when the relevant VOP WG member is unable to attend such meeting.

The Chair will be elected by the PSMB following a recommendation by the NGC that the candidate(s) meet(s) the profile for the role. In particular the Chair will be a senior PSP representative or a senior PSP association representative with wide strategic and practical experience of the payments market and with the available time and commitment. The Chair will be responsible for proactively guiding the VOP WG in meeting its deliverables and ensuring coherence with EPC objectives.

The Secretary of the VOP WG will be provided by the EPC Secretariat. The Secretary supports the Chair and is accountable for ensuring compliance with EPC processes.

#### _5.1.2_ _<u>Organisation</u>_

The VOP WG will meet physically or by telephone conference, according to the demands of its approved work programme.

Calls for meetings and agendas will be issued at least two weeks in advance and meeting papers will be provided at least one week in advance. Minutes will be made available by the EPC Secretariat to all VOP WG members and when applicable and as appropriate to observers.

<!-- page 47 -->

The VOP WG will develop its conclusions and recommendations on the basis of broad consensus. In circumstances where such consensus is not achievable, and the matter is appropriate for the conduct of a vote, a vote may be taken and, for this to be binding on the VOP WG, a 2/3 majority on the basis of a quorum of 2/3 of the VOP WG membership must be obtained. In the event of a serious divergence of views, reference will be made to the PSMB for advice and guidance. Alternatively, the matter could be directly passed on to the PSMB for decision with the indication of the various opinions.

When reporting the outcome of VOP WG deliberations to the PSMB and recording them in minutes, reference will be made to both majority and minority positions.

#### _5.1.3_ _<u>Mandate</u>_

The VOP WG holds its mandate from and is accountable to the PSMB. It will hold its mandate until otherwise directed by the PSMB and the EPC Board.

The members of the VOP WG will at all times execute their mandate in accordance with the stipulations of the EPC Code of Conduct on competition law (EPC212-14), as amended from time to time.

#### _5.1.4_ _<u>Scope</u>_

The VOP WG is responsible for the maintenance and further evolution of the Scheme, in particular for its core documentation, consisting of the Rulebook, the Inter-PSP API specifications, the API Security Framework (ASF) and other related documents.

The VOP WG will apply the same Change Management Process as defined for the EPC Payment Scheme Management within the EPC. In particular, it will analyse all proposed change requests raised for the Scheme, and as appropriate will be responsible for developing proposals for submission to the PSMB, based on the evaluation criteria set out in the Change Management Process described in the EPC Payment Scheme Management Rules (EPC207-14).

Close cooperation will be maintained with the Dispute Resolution Committee (DRC). The DRC is fully accountable for all issues concerning compliance with the Scheme. When requested, the VOP WG will assist the DRC in clarifying issues of interpretation and technical content of the Scheme.

#### **5.2 Maintenance and evolution (change management process)**

#### _5.2.1_ _<u>Guiding principles</u>_

It is a key objective of the EPC that the Scheme is able to evolve with a developing payments market. To meet the demands of the Participants and Stakeholders including end-users, PSP and non-PSP communities, the Scheme shall be subject to a change management process that is structured, transparent and open, governed by the rules of the management and evolution function of the Scheme Management.

The key principles underpinning change management are the following:

- Innovation - the Scheme shall be open to innovative proposals to improve delivery of the Scheme in order that the Scheme is competitive, efficient and able to benefit from the latest developments in payments technology.

- Compliance with applicable legislation and regulation - the Scheme shall be and remain at all times in compliance with the relevant Belgian and EU legislation and with any relevant regulatory requirements.

<!-- page 48 -->

- Transparency - the change management process shall be transparent and open so that changes implemented into the Scheme are carefully considered and scrutinised. Establishing open channels for Participants, end-users and suppliers to propose changes is a key aim of change management.

- Impact analysis - proposals for change are supported, where appropriate, by a careful analysis evaluating its impact on the Scheme to ensure that implemented changes are viable.

- Development of an integrated international payment landscape – the Scheme is an important platform for Participants to develop international payment products and services to the benefit of both end-users and Participants.

The administration, maintenance and evolution function of Scheme Management establishes rules and procedures for administering the adherence process for the Scheme, as well as formal change management procedures for the Scheme. The change management procedures aim to ensure that the Scheme is kept relevant for its users and up to date, with structured processes for initiating and implementing changes to the Scheme, the Rulebook and related documentation. An important component of change management is the innovation of ideas for enhancing the quality of the Scheme, based always on sound business cases.

The development of change proposals is to be carried out through clear, transparent and structured channels, which take into account the views of Participants, service suppliers, PSUs as well as other concerned groups.

The administration function of the Scheme shall be carried out by the Secretariat, under the authority of the PSMB.

The development and evolution function shall be performed by the PSMB, supported by the VOP WG or by such other working and support group as the PSMB may designate. The PSMB and the VOP WG shall perform the development and evolution function in accordance with the procedures set out in the Internal Rules

#### _5.2.2_ _<u>Role of the VOP WG</u>_

The change management process of the Scheme shall be performed by the VOP WG who will formulate recommendations on the Change Requests received and interact with Stakeholders and end-users on the evolution of the Scheme and implement changes, taking into account the overall strategy and policy goals of the EPC, identifying key needs and finding appropriate solutions.

#### _5.2.3_ _<u>Submission of Change Requests to the EPC Secretariat</u>_

A Change Request denotes any concrete and comprehensible proposal for making a change to the Scheme which is to be presented along with a substantiated reasoning on why and how it concerns the Initiator (or the Stakeholders it is representing). A Change Request may be devised by any individual or organisation that is able to claim a legitimate interest in this change management process and is submitted to the EPC Secretariat.

A Change Request shall be submitted to the EPC Secretariat in accordance with the rules set out in this section. Change Requests shall be submitted in all cases in accordance with a format which will be published for this purpose on the EPC website.

The Initiator needs to substantiate the interests it represents (e.g., a specific institution, an association of institutions at national or at SEPA-level) in order that the VOP WG and any

<!-- page 49 -->

contributor during the public consultation can understand the potential impact of the Change Request on the concerned Participant or Stakeholder.

It is recommended that different individuals or organisations representing as a whole a specific Stakeholder community at national and/or at SEPA level through e.g., an association or a representative body, agree first on a joint Change Request on that Stakeholder community level and then submit it to the EPC Secretariat. Such a joint Change Request will ease the Change Request review process for the VOP WG prior to the public consultation and for the contributors when analysing the Change Requests during the public consultation.

It is recommended that the Initiator supports the Change Request, where appropriate, with an impact analysis. Such an impact analysis emphasises the merits of the Change Request and can influence the formulation of the VOP WG recommendation on the Change Request prior to the start of the public consultation and the opinion of the contributors when analysing the Change Requests during the public consultation.

#### _5.2.4_ _<u>Acknowledgement of receipt of a Change Request</u>_

The EPC Secretariat shall acknowledge receipt of the Change Request to the Initiator within 5 Business Days of receiving the Change Request. An acknowledgement of receipt does not imply that a Change Request has been accepted but only that the Change Request has been received.

#### _5.2.4.1 Consideration of a Change Request_

The VOP WG shall analyse (a) whether the change as suggested in a Change Request falls within the scope of the Scheme and (b) whether the change proposed by the Change Request is a Minor Change or a Major Change.

In respect of (a), as part of this analysis, the VOP WG shall consider the change proposed by a Change Request in accordance with the following broad criteria:

- the change presents a case for wide SEPA market-acceptance;

- the change is sufficiently concrete;

- the change is feasible to implement; and

- the change must not compromise SEPA-wide interoperability of the Scheme or the integrity of the Scheme.

In respect of (b), the VOP WG shall assess whether a Change Request proposing a change can be defined as a Minor Change or a Major Change.

A Minor Change is a change of an uncontroversial and usually technical nature that facilitates the comprehension and use of the Rulebook. Clarifications of existing rules shall not be deemed to affect the substance of the Rulebook or the Scheme and will therefore be a Minor Change. More information about the process for Minor Changes is set out in section 5.2.6 of this Rulebook.

A Major Change by contrast is a change that affects or proposes to alter the substance of the Rulebook and the Scheme. Examples of such changes include the proposals for new services to be offered in the Scheme, or changes affecting policy. Changes that are classified as Major Changes are approved through detailed consultation.

<!-- page 50 -->

#### _5.2.4.2 Publication of Change Requests_

All Change Requests that comply with the published EPC template for Change Requests and with the section 5.2.4.1 of this Rulebook shall be submitted for public consultation. The VOP WG shall provide the Initiator with a written response before the start of the public consultation indicating the reasons in the event that a Change Request shall not be considered for the public consultation.

#### _5.2.5_ _<u>Process for Major Rulebook changes</u>_

#### _5.2.5.1 Preparation of VOP WG recommendation_

Once a Change Request from the Initiator has been classified as a Major Change by the VOP WG, the VOP WG is responsible for analysing in detail the submitted Change Request (and if provided the related impact analysis) and for preparing its recommendation for the public consultation.

The analysis of the VOP WG will also indicate if the Change Request meets the criteria set out in section 5.2.4 of this Rulebook. The VOP WG may ask the Initiator to provide an impact analysis to demonstrate the potential of the Change Request.

The VOP WG will determine whether any Change Request which includes a request for expedited implementation on grounds that the proposed change constitutes a non-operational change, does indeed qualify as such. If the VOP WG is satisfied that a Change Request would have no operational impact on Participants and that it is suitable for an expedited implementation, the VOP WG will make a recommendation to the PSMB that the Change Request is implemented as a non-operational change.

Where the change as presented in the Change Request proposes to modify the Rulebook, the VOP WG recommendation on the basis of the Change Request shall also show the likely amendments to be made to the Rulebook in case of implementing the proposed change.

The VOP WG shall make all reasonable efforts to complete the analysis and its recommendation for each Change Request in a timely manner. Each Change Request will be given one of the VOP WG Recommendation options below:

a. The change is already provided for in the Scheme: No action is necessary for the EPC.

b. The change should be incorporated into the Scheme: The Change Request becomes part of the Scheme and the Rulebook is amended accordingly.

c. The change should be included in the Scheme as an optional feature:

- The new feature is optional, and the Rulebook will be amended accordingly.

- Each Participant may decide to offer the feature to its Requesters, or not.

d. The change is not considered fit for the SEPA Geographic Area.

e. The change cannot be part of the Scheme:

- It is technically impossible or otherwise not feasible (to be explained on a case by case basis).

- It is out of scope of the Scheme.

The VOP WG will share the public consultation document containing the Change Requests and the related VOP WG recommendations with the PSMB prior to the start of the public consultation on the Change Requests.

<!-- page 51 -->

#### _5.2.5.2 Dialogue with the Initiator_

In the course of developing its recommendation on the Change Request, the VOP WG may consult with the Initiator for clarification purposes. To that end the VOP WG can invite the Initiator to present its Change Request(s).

The Initiator can also ask the EPC Secretariat to present its Change Request in further detail to the VOP WG.

#### _5.2.5.3 Public consultation on Change Request_

Once the VOP WG has concluded on its recommendations related to each Change Request, the VOP WG shall begin the process of consulting Participants and Stakeholders on the submitted Change Requests, via a public consultation. The public consultation shall start with the publication of the public consultation document on the EPC website.

The VOP WG shall aim to conclude the public consultation after 90 Calendar Days of publication of the public consultation document on the EPC website.

Participants are requested to inform whether they support or not the Change Request or the related VOP WG Recommendation. Participants may provide comments on the Change Requests to the VOP WG.

#### _5.2.5.4 Process following public consultation_

The VOP WG shall collect and analyse the support for each Change Request and the comments received from all Participants and Stakeholders and shall develop its Change Proposals based on the comments received from the public consultation.

A Change Proposal as developed by the VOP WG may bring together more than one change, developed from one or more Change Requests.

The VOP WG will consolidate the Change Proposals, along with each Change Request and the related non-confidential comments received from the contributors during the public consultation, in the Change Proposal Submission Document.

The Change Proposal Submission Document shall indicate that each stage of the change management process, from initiation to consultation, has been properly completed in respect of the Change Request submitted.

The Change Proposal Submission Document is then submitted to the PSMB for decision-making purposes in accordance with section 5.2.5.5 of this Rulebook.

#### _5.2.5.5 PSMB deliberations on the VOP WG Change Proposal Submission Document_

The PSMB deliberates on the Change Proposal Submission Document from the VOP WG.

#### _5.2.5.6 Publication_

The Change Proposal Submission Document submitted to the PSMB shall be published on the EPC website along with the decision of the PSMB on each Change Proposal. The VOP WG shall publish all Change Requests and Change Proposals, irrespective of whether the change has been accepted or rejected by the PSMB.

<!-- page 52 -->

#### _5.2.5.7 Exceptional change_

In exceptional circumstances, the PSMB can approve the urgent implementation of a Change Proposal only in cases whereby the failure to implement a change may result in a disruption to the Scheme or to users of the Scheme (e.g., material mistakes or significant flaws in the Scheme are reported).

The VOP WG shall prepare an exceptional change proposal submission document for submission to the PSMB alongside the exceptional Change Proposal.

The PSMB shall determine whether or not to accept the exceptional Change Proposal.

An exceptional Change Proposal that has been considered by the PSMB shall be published on the EPC website together with the exceptional change proposal submission document and the decision of the PSMB.

The EPC may implement an exceptional Change Proposal, as approved by the PSMB, at the earliest from the Business Day following the date on which the exceptional Change Proposal is published on the EPC website. Such date will be determined by the PSMB on a case-by-case basis.

#### _5.2.5.8 Change for regulatory reasons_

The creation of or amendments to relevant rules and regulations might necessitate the urgent alignment of the Scheme with such rules and regulations.

In such case the VOP WG will prepare, in close cooperation with the EPC Legal Support Group (LSG), a regulatory Change Proposal. This will be done as soon as reasonably possible, in light of the date on which the new or amended rules and regulations will enter into force.

The VOP WG shall complete a regulatory change proposal submission document for submission to the PSMB. The regulatory change proposal submission document shall specify that the change proposed relates to a mandatory rule of law, and the reasons why the regular change management process could not be followed.

The PSMB shall determine whether or not to accept the regulatory Change Proposal.

A regulatory Change Proposal that has been considered by the PSMB shall be published on the EPC website together with the regulatory change proposal submission document and the decision of the PSMB.

The EPC may implement a regulatory Change Proposal, as approved by the PSMB, at the earliest from the Business Day following the date on which the regulatory Change Proposal is published on the EPC website. Such date will be determined by the PSMB on a case-by-case basis following consideration of a recommendation from the VOP WG and the LSG.

#### _5.2.6_ _<u>Process for Minor Rulebook changes</u>_

The VOP WG shall notify the list of Minor Changes within the public consultation document used for Major Rulebook Changes (see section 5.2.5.3 of this Rulebook).

As Minor Changes do not affect the substance of the Rulebook or the Scheme, the contributors taking part in the public consultation are not requested to provide comments to these Minor Changes. These Changes will also be included in the VOP WG change proposal submission document (see section 5.2.5.4 and 5.2.5.5 of this Rulebook).

<!-- page 53 -->

In the event that the VOP WG receives extensive comments on the list of Minor Changes, where some items on the list are identified by contributors as potentially Major Changes, the VOP WG may remove the item from the list and consider re-classifying this item.

The VOP WG may consult with the relevant Initiator(s) on the status of the item with a view to determining whether a change is a Minor or a Major Change. Following such a consideration, the change may be re-classified and approved as a Major Change.

#### _5.2.7_ _<u>Frequency of the change management process</u>_

The frequency of the change management process will be assessed and based on market needs and communicated well in advance.

#### **5.3 Compliance**

The compliance function of Scheme Management establishes rules and procedures for addressing complaints related to the admission process of applicant Participants, cases of claimed noncompliance by Participants with the rules of the Scheme and for addressing situations where Participants are unable to resolve their grievances through local or national dispute resolution methods, always in a fair and transparent manner, in accordance with the Rulebooks and general principles of applicable law.

Pursuant to the EPC By-Laws, the compliance function of the Scheme is the responsibility of the Dispute Resolution Committee (“DRC”), under the delegated authority granted by the Board.

The role of the DRC is limited to the following:

- Scheme administration related complaints – the DRC shall be responsible for investigating complaints from applicant Scheme Participants whose application for participation in the Scheme has been rejected; and

- Scheme compliance related complaints – the DRC shall be responsible for investigating alleged breaches of the Rulebook of its own accord or following a complaint made by one or more Scheme Participants, evaluating such complaints and determining appropriate sanctions against Scheme Participants who are found to be in breach.

- Appeals – the DRC shall be responsible for hearing appeals brought in respect of decisions taken under the DRC’s scheme administration (adherence) and compliance functions in accordance with a fair process that is separate from the process of decision-making at first instance.

The DRC Mandate sets out the detailed mandate of the DRC, including the dispute resolution and appeals processes in the context of Scheme Management by the EPC.

The roles, rights and powers of the PSMB and the DRC are set out in detail in the Internal Rules, in the DRC Mandate and in the EPC by-Laws.

The PSMB and the DRC are supported by a common EPC Secretariat in the exercise of their Scheme Management functions.

The parties to this Rulebook are the EPC and each Participant. The PSMB and the DRC are established by the EPC in accordance with the EPC By-Laws, the Internal Rules and the DRC Mandate as organs of the EPC. In this Rulebook, references to the rights, obligations and entitlements of the PSMB and the DRC may be read as references to the rights, obligations and entitlements of the EPC.

<!-- page 54 -->

The Internal Rules form part of this Rulebook and may only be amended in accordance with the procedures set out in sections 5.2.3 to 5.2.7 included of the Internal Rules.

The Internal Rules shall be binding on Participants in accordance with section 1.7 and 4.2 of the Rulebook.

#### **5.4 Scheme participation fees**

The EPC reserves the right to recover costs to manage the Scheme from the Participants. The policy of the EPC regarding the fees related to the management of the Scheme will be decided from time to time by the EPC Board, upon recommendation of the PSMB.

The applicable fees will be fixed in a fair, reasonable and non-discriminatory way by the EPC Board upon a proposal submitted by the PSMB based on the fee setting mechanism approved by the EPC Board upon recommendation by the PSMB. These fees will be published in a timely manner on the EPC website.

<!-- page 55 -->

### **6 DEFINED TERMS IN THE RULEBOOK**

|**Term**|**Definition**|
|---|---|
|**Additional Optional**<br>**Services (AOS)**|Complementary features and services based on the Scheme, as<br>described in Chapter 1.5 of the Rulebook.|
|**Adherence**<br>**Agreement**|The agreement to be completed as part of the process by which an<br>entity applies to become a Participant.  The agreement is found as<br>ANNEX I of the Rulebook.|
|**AOS**|_See Additional Optional Services._|
|**BIC**|See_Business Identifier Code._|
|**Business Identifier**<br>**Code (BIC)**|An11 character ISO code assigned by SWIFT and used to identify a<br>financial institution in financial transactions.|
|**Close Match with the**<br>**Name of the Payment**<br>**Counterparty**|The Responding PSP reports to the Requesting PSP that the<br>combination of the Name of the Payment Counterparty and the<br>Payment Account Number of the Payment Counterparty as provided<br>by the Requesting PSP in the latter’s VOP Request, is almost a match<br>with the payment account holder data as registered by the<br>Responding PSP.<br>The reference [6] provides recommendations as of when such<br>combination can be considered as a Close Match.|
|**Dispute Resolution**<br>**Committee or “DRC”**|EPC body that performs the compliance function of the Scheme<br>Management as described in Chapter 5.|
|**EPC**|European Payments Council.|
|**EPC By-Laws**|The By-Laws of the European Payments Council as amended from<br>time to time.|
|**EPC Directory Service**<br>**(EDS)**|See section 2.1.|
|**EU**|European Union.|
|**Execution Time Cycle**|This describes the time constraints of a process.|
|**GLEIF**|Global Legal Entity Foundation|
|**IBAN**|International Bank Account Number (IBAN): uniquely identifies an<br>individual account at a specific financial institution in a particular<br>country (ISO 13616) ([2]).|
|**Immediate(ly)**|Synonym for Instant(ly).|
|**Instant(ly)**|At once, without delay.|
|**Internal Rules**|The Verification Of Payee Scheme Management Rules, as set out in<br>Chapter 5 of the Rulebook, and as amended from time to time.|

<!-- page 56 -->

|**Term**<br>**Inter-PSP Space**|**Definition**<br>Covers the space in which Verification Of Payee service providers<br>operate offering routing, verification or other technical services to the<br>Requesting PSP and/or the Responding PSP.|
|---|---|
|**Issue or Complaint of**<br>**scheme-wide**<br>**Importance**|An issue or complaint of scheme-wide importance shall be<br>understood to be a matter that could be seen as creating reputational<br>damage to the Scheme or that could negatively affect the integrity or<br>the proper functioning of the Scheme.|
|**LEI**|Legal Entity Identifier, means a global unique alphanumeric reference<br>code based on the ISO 17442 standard assigned to a legal entity and<br>maintained by GLEIF. The LEI and its reference data shall be updated<br>regularly to conform with Regulatory Oversight Committee (ROC)<br>Policies.<br>More information is available on the webpage<br>https://www.gleif.org/en/about-lei/introducing-the-legal-entity-<br>identifier-lei|
|**List of VOP**<br>**Participants**|The list of Participants published by the EPC as specified under 4.6 of<br>the Rulebook.|
|**Loss**|Shall have the meaning given in section 4.9 of the Rulebook.|
|**Major Incidents**|According to the ECB / Eurosystem’s “Revised major incident<br>reporting framework for payment schemes, payment arrangements<br>and RPSs” an incident should be understood as an “operational or<br>security incident” in the case of “a singular event or a series of linked<br>events unplanned by the RPS operator/ the payment<br>scheme/arrangement Governance Body (GB), which has or will likely<br>have an adverse impact on the integrity, availability, confidentiality<br>and/or authenticity of payment-related services including networks.<br>Cybersecurity incidents and data leakages are also included”.<br>Participants should classify as major the incidents that fulfil either (i)<br>one or more criteria at the ‘Higher impact level’ or (ii) three or more<br>criteria at the ‘Lower impact’ level. In case of doubt, the reporting<br>entity should classify incidents based on the preliminary information<br>or estimations available and opt for the higher classification.<br>Only incidents that are significantly impacting other Participants and<br>that are of “scheme-wide importance” should be considered for<br>reporting. A “scheme-wide importance” applies where an incident<br>could be seen as creating reputational damage to the Scheme or<br>where it could negatively affect the integrity or the proper functioning<br>of the Scheme.<br>The assessment of materiality of an operational or security incident<br>shall be carried out by the Participant based on the detailed criteria<br>which are made available to Participants and kept updated by the EPC<br>in document EPC059-26.|

<!-- page 57 -->

|**Term**<br>**Match**|**Definition**<br>The Responding PSP reports to the Requesting PSP that one of the<br>combinations below as provided by the Requesting PSP in the latter’s<br>VOP Request, is an exact match with the Payment Counterparty data<br>as registered by the Responding PSP:<br>Combination of the Name of the Payment Counterparty and the<br>Payment Account Number of the Payment Counterparty;<br>Or<br>Combination of the Payment Account Number of the Payment<br>Counterparty and a data element, other than the IBAN, that<br>unambiguously identifies the Payment Counterparty (see attribute<br>AT-E005).<br>The reference [6] provides recommendations as of when such<br>combinations can be considered as a Match.|
|---|---|
|**Name of the Payment**<br>**Counterparty**|The name of the Payment Counterparty as provided by the Requester<br>or on its behalf to the Requesting PSP.<br>This information together with the Payment Account Number or<br>potentially a data element, other than the IBAN, which<br>unambiguously identifies the Payment Counterparty (identification<br>code) are to be checked on their correctness by the Responding PSP.|
|**No Match**|The Responding PSP reports to the Requesting PSP that one of the<br>combinations below as provided by the Requesting PSP in the latter’s<br>VOP Request, does not match with the Payment Counterparty data as<br>registered by the Responding PSP:<br>Combination of the Name of the Payment Counterparty and the<br>Payment Account Number of the Payment Counterparty;<br>Or<br>Combination of the Payment Account Number of the Payment<br>Counterparty and a data element, other than the IBAN, that<br>unambiguously identifies the Payment Counterparty (see attribute<br>AT-E005);<br>The reference [6] provides recommendations as of when such<br>combinations can be considered as a No Match.|
|**Participant**|An entity accepted to be a part of the Scheme in accordance with<br>section 4.4 of the Rulebook.|
|**Payment Account**|An account held in the name of one or more Payment Service Users or by<br>a PSP which is used for the execution ofPayment Account-based<br>Payments and having an IBAN as Payment Account Number.|

<!-- page 58 -->

|**Term**|**Definition**|
|---|---|
|**Payment Account**<br>**Number of the**<br>**Payment**<br>**Counterparty**|A payment account number being an IBAN of the Payment<br>Counterparty as provided by the Requester or on its behalf to the<br>Requesting PSP.<br>This information together with the Name of the Payment<br>Counterparty or potentially a data element, other than the IBAN,<br>which unambiguously identifies the Payment Counterparty (the<br>identification code) are to be checked on their correctness by the<br>Responding PSP.|
|**Payment Account-**<br>**based Payment**|A SEPA instant credit transfer or a SEPA credit transfer.|
|**Payment**<br>**Counterparty**|A natural or legal person whom the VOP Request relates to. Under a<br>Payment Account-based Payment, this counterparty will be the<br>intended payee.<br>A PSP can take up the role of Payment Counterparty in accordance<br>with applicable law and without detriment to the rules of the Scheme.<br>See section 2.1 for its role in the Scheme.|
|**Payment Scheme**<br>**Management Board,**<br>**or “PSMB”**|The EPC body that is responsible for performing the EPC Payment<br>Scheme Management Functions as defined in the Internal Rules.|
|**Payment Service User**|A natural or legal person making use of a payment service in the<br>capacity of payer, payee, or both. Such person can take up the role of<br>Requester under the Scheme.|
|**Payment Services**<br>**Directive**|Directive (EU) 2015/2366 of the European Parliament and of the<br>Council of 25 November 2015 on payment services in the internal<br>market, amending Directives 2002/65/EC, 2009/110/EC and<br>2013/36/EU and Regulation (EU) No 1093/2010, and repealing<br>Directive 2007/64/EC (PSD).|
|**PSD**|Payment Services Directive.|
|**PSP**|Any ‘Payment Service Provider’ as defined in the PSD that is eligible to<br>participate in the Scheme in accordance with Rulebook section 4.4.|
|**PSU**|Payment Service User.|
|**Reachability**|Reachability is the concept that all account-servicing PSPs offering<br>SEPA credit transfer or SEPA instant credit transfers in SEPA are<br>accessible for receiving Verification Of Payee Requests and to respond<br>to such Requests under the Scheme.|
|**Requester**|A natural or legal person having the intention to initiate a Payment<br>Account-based Payment and for whom a Verification Of Payee must<br>be done for that specific payment. A PSP can take up the role of<br>Requester in accordance with applicable law and without detriment<br>to the rules of the Scheme. See section 2.1.|

<!-- page 59 -->

|**Term**|**Definition**|
|---|---|
|**Requesting PSP**|Is the payment services provider (PSP) whom a Verification Of Payee<br>Request is addressed to by the Requester itself or on behalf of the<br>Requester. This PSP can also take up the role of Requester. See<br>section 2.1 for its role in the Scheme.|
|**Responding PSP**|Is the account servicing payment service provider (PSP) of the<br>Payment Counterparty. This PSP can also take up the role of Payment<br>Counterparty. See section 2.1 for its role in the Scheme.|
|**Risk of scheme-wide**<br>**Importance**|Risks of scheme-wide Importance shall be understood to be those<br>risks for the Scheme that could be seen as creating reputational<br>damage to the Scheme or that could negatively affect the integrity or<br>the proper functioning of the Scheme.|
|**Routing and/or**<br>**Verification**<br>**Mechanism**|See section 2.1 for its role in the Scheme.|
|**Rulebook**|The Verification Of Payee Scheme Rulebook, as amended from time to<br>time.|
|**RVM**|Routing and/or Verification Mechanism. See section 2.1 for its role in<br>the Scheme.|
|**Scheme**|The VOP Scheme, as described in the Rulebook.|
|**Scheme Management**|The Verification Of Payee Scheme Management as set out in Chapter<br>5 of the Rulebook.|
|**SEPA**|The Single Euro Payments Area (SEPA) is the area where citizens,<br>companies and other economic actors can make and receive<br>payments in euro, within Europe, whether within or across national<br>boundaries under the same basic conditions, rights and obligations,<br>regardless of their location. SEPA is driven by the European<br>Commission and the European Central Bank, amongst others, as a key<br>component of the EU Internal Market.<br>SEPA shall be deemed to encompass the countries and territories<br>which are part of the geographical scope of the SEPA Schemes, as<br>listed in the EPC List of SEPA Scheme Countries (see Reference [4]), as<br>amended from time to time.|
|**SEPA Regulation**|Regulation (EU) 260/2012 establishing technical and business<br>requirements for credit transfers and direct debits in euro and<br>amending Regulation (EC) No 924/2009 (the ‘SEPA Regulation’).|
|**SEPA Scheme**|Is a common set of business rules, practices and standards for the<br>provision and operation of a SEPA payment or SEPA payment-related<br>instrument agreed at inter-PSP level in a competitive environment.|
|**STP**|Straight-through Processing which is a prerequisite for cost efficient<br>handling of credit transfers.|

<!-- page 60 -->

|**Term**|**Definition**|
|---|---|
|**Supporting**<br>**Documentation**|A legal opinion in the form set out on the website of the EPC, duly<br>executed by the undertaking's internal or external counsel in<br>accordance with the Internal Rules.|
|**Terms and Conditions**|The general Terms and Conditions that a PSP has with its Payment<br>Service Users and which may contain dispositions about their rights<br>and obligations related to VOP. These dispositions may also be<br>included in a specific agreement, at the Participant’s choice.|
|**Time Stamp**|Data in electronic form which binds other data in electronic form to a<br>particular time establishing evidence that the latter data existed at<br>that time.|
|**VAT number**|Value Added Tax number.|
|**Verification Of Payee**<br>**Request**|Request from the Requesting PSP to the Responding PSP to verify the<br>combination of the information attributes as defined in section 3.2 of<br>the Rulebook.|
|**Verification Of Payee**<br>**Response**|Response from the Responding PSP to the Requesting PSP to the<br>latter’s Verification Of Payee Request.|
|**Verification Of Payee**<br>**Scheme Management**<br>**Rules**|The Scheme Management Rules as set out in Chapter 5 of the<br>Rulebook, and as amended from time to time.|
|**VOP**|Verification Of Payee.|
|**VOP Scheme Inter-**<br>**PSP API specifications**|Set out the rules for implementing the VOP Requests and related<br>Response messages in the Inter-PSP Space.<br>These VOP scheme inter-PSP API specifications constitute a binding<br>supplement to the Rulebook, described with reference [1] in the<br>Rulebook.|

<!-- page 61 -->

### **ANNEX I VERIFICATION OF PAYEE SCHEME ADHERENCE DOCUMENTS**

The definitive version is to be found on the EPC Website.

<!-- page 62 -->

### **ANNEX II RISK MANAGEMENT**

The document (EPC305-24) has a restricted distribution and is therefore not included here.

Should Participants wish to provide suppliers with a copy of this Risk Management Annex, they must do this under a non-disclosure agreement. A suggested text is included here, but Participants may use their own document if they prefer.

<!-- page 63 -->

### **Example non-disclosure agreement**

[To be typed on headed notepaper of the PSP disclosing information]

[ _Insert name and address of person receiving information_ ]

[ _insert date_ ]

#### Dear Sirs,

#### **VERIFICATION OF PAYEE SCHEME - RISK MANAGEMENT ANNEX**

This letter, which is to be understood as a legally binding agreement (hereinafter referred to as "Agreement") is to agree the basis upon which we will supply and/or have supplied to you Confidential Information in relation to the Verification Of Payee Scheme. In consideration of us supplying you with certain Confidential Information necessary for you to perform your functions under the commercial arrangements between us, you agree as follows:

#### **1. KEEPING CONFIDENTIAL INFORMATION CONFIDENTIAL**

You shall keep the Confidential Information confidential and, in particular, you shall:

- a. keep all documents and other material containing, reflecting, or which are generated from the Confidential Information separate from all other documents and materials and at your usual place of business in [insert name of country];

- b. exercise in relation to the Confidential Information no lesser security measures and degree of care than those which you apply to your own confidential information (and which you warrant as providing adequate protection against any unauthorised disclosure, copying or use).

#### **2. DEFINITIONS**

In this Agreement:

2.1 "Confidential Information" means any information contained within the Risk Management Annex to the Verification Of Payee Scheme Rulebook disclosed (whether before or after the date of this Agreement and whether in writing, orally or by any other means and whether directly or indirectly) by us or by another person on our behalf to you or to another person on your behalf.

2.2 Shall not be considered as “Confidential Information” information which:

2.2.1 is already known to you, unless this information too was provided subject to a nondisclosure undertaking; and/or

2.2.2 has been gathered by you independently of us; and/or

2.2.3 has lawfully been obtained by you from a third party, without any duty of secrecy; and/or

2.2.4 has already been released into the public domain by the person lawfully entitled.

#### **3. DISCLOSURE OF CONFIDENTIAL INFORMATION**

3.1 You shall not disclose the Confidential Information to another person except that you may disclose the Confidential Information:

to your employees [professional advisors, authorised representatives or sub-contractors] to the extent that it is essential to enable you to perform your functions (need to know basis).

if disclosure is required by law, by a court of competent jurisdiction or by another appropriate regulatory body provided that you shall use all reasonable efforts to give us not less than [two business days'] notice in writing of that disclosure.

<!-- page 64 -->

3.2 You shall use all reasonable efforts to prevent the disclosure of the Confidential Information except as mentioned in paragraph 3.1.

3.3 You shall ensure that each person to whom Confidential Information is disclosed pursuant to paragraph 3.1(a) complies with the terms of this Agreement as if that person was a party to this Agreement.

#### **4. ENTRY INTO FORCE AND DURATION**

4.1 This Agreement shall enter into force upon signature by both parties to this Agreement.

4.2 All the undertakings fixed in this Agreement shall be of indefinite duration.

4.3 The provisions of this Agreement shall remain in force even after the termination of the commercial arrangements/agreements between the parties to this Agreement.

4.4 You shall, within [7 (seven) business days] of a written request from us, and in any event upon termination of our commercial arrangements/agreement, return to us all documents and other material in the possession, custody or control of you or any of the persons falling within the exception mentioned in paragraph 3.1 (a) that contain any part of the Confidential Information and shall ensure that both you and such persons erase all Confidential Information held in electronic form on any computer, electronic file storage system or other electronic device (other than copies of computer records and/or files containing any Confidential Information which have been created pursuant to automatic archiving or back-up procedures).

#### **5. FURTHER AGREEMENTS**

5.1 We accept no responsibility for and make no representation or warranty, express or implied with respect to the truth, accuracy, completeness or reasonableness of the Confidential Information.  We are not liable to you or another person in respect of the Confidential Information or its use.

5.2 The failure to exercise or delay in exercising a right or remedy provided by this Agreement or by law does not constitute a waiver of the right or remedy or a waiver of other rights or remedies.

#### **6. GOVERNING LAW**

6.1 This Agreement is governed by [insert choice of law].

6.2 Disputes resulting from or in connection with the Agreement shall be referred to the competent court in [insert competent court].

6.3 Please indicate your full acceptance of this Agreement by signing and returning the enclosed copy of this Agreement to us.

Yours faithfully

_______________________________________

for and on behalf of

- [ ]

Agreed and accepted by

_______________________________________

for and on behalf of

[ ]

Dated [ ]

<!-- page 65 -->

### **ANNEX III RULEBOOK AMENDMENTS AND CHANGES SINCE THE VOP RULEBOOK 2024 VERSION 0.1**

THIS ANNEX IS NOT A PART OF THE RULEBOOK AND IS INCLUDED IN THE RULEBOOK FOR INFORMATION PURPOSES ONLY

<!-- page 66 -->

### **List of Changes in VOP Rulebook 2024 version 1.0 compared to 2024 versions 0.1 Key:**

Column one contains the rulebook reference.

Column two contains a description of the amendment.

Column three contains the type of amendment, as classified below:

1. TYPO: typing and layout errors

2. CLAR: clarification of the text

3. CHAN: change of the Rulebook content

|**Section**|**Description**|**Type**|
|---|---|---|
|**General**|Change of the CoP TF into VOP TF|CHAN|
|**General**|Change of the VOP Implementation Guidelines into the VOP Inter-PSP<br>API specifications|CHAN|
|**0.1**|Update of the references table|CHAN|
|**0.5**|Addition of the VOP API specifications and API Security Framework<br>documents as binding supplements to the VOP scheme rulebook|CHAN|
|**1.3**|- Update of the conceptual workflow<br>- Addition of clarifications about PISPs<br>- Change to stick more to the IPR wording<br>- Addition of clarifications about the EDS<br>- Addition of clarifications about multiple account holders|CHAN|
|**1.10**|Inclusion of additional benefits of the scheme|CHAN|
|**1.11**|Clarifications about the SEPA countries|CLAR|
|**2.1**|- Change to stick more to the IPR wording<br>- Removal of the Intermediary PSPs as actors of the scheme<br>- Addition of clarifications about the EDS|CHAN|
|**2.2**|- Addition of the EDS in the actors diagram<br>- Addition of clarifications about the EDS|CHAN|
|**2.4**|Removal of the section about Intermediary PSPs and addition of a<br>section about the EDS|CHAN|
|**3.2**|- Addition of the possible supported combinations<br>- Change to stick more to the IPR wording|CHAN|
|**3.2.1**|- Update of the possible matching results table<br>- Addition of clarifications about the use of attribute AT-C007|CHAN|
|**3.3.1**|Change to stick more to the IPR wording|CHAN|

<!-- page 67 -->

|**Section**|**Description**|**Type**|
|---|---|---|
|**3.3.2A**|Addition of clarifications about the time stamps|CHAN|
|**3.3.2B**|- Change of the maximum execution time<br>- Addition of the retry possibility<br>- Clarifications about the Close Match|CHAN|
|**3.4**|- Removal of the section about charging principles<br>- Update of the VOP process flow<br>- Clarifications about the Close Match<br>- Addition of clarifications about the EDS|CHAN|
|**3.5.1**|Addition of an indication about the mandatory or optional or<br>conditional status of the attributes|CHAN|
|**3.5.2**|Addition of an indication about the mandatory or optional or<br>conditional status of the attributes|CHAN|
|**3.5.3**|Addition of an indication about the mandatory or optional or<br>conditional status of the attributes|CHAN|
|**3.5.4**|Addition of an indication about the mandatory or optional or<br>conditional status of the attributes|CHAN|
|**3.6.1**|Update of the attributes’ definitions to provide more explanations<br>when appropriate|CHAN|
|**4.1**|Addition of compliance principles|CHAN|
|**4.2**|Addition of the API specifications and of the EDS|CHAN|
|**4.3**|Removal of the Intermediary PSPs|CHAN|
|**4.4**|Removal of one eligibility criteria (“sufficient level of liquidity and<br>capital”)|CHAN|
|**4.6**|Addition of clarifications about the EDS|CHAN|
|**4.7**|Update of the obligations|CHAN|
|**4.8**|Update of the obligations|CHAN|
|**4.9**|Update of the liability section|CHAN|
|**4.14**|Update of the geographical scope section|CHAN|
|**5.2.1**|A paragraph of section 5.2.7 was moved to section 5.2.1 for<br>consistency purposes|CHAN|
|**6**|Update of the definitions for clarity and consistency purposes|CHAN|

<!-- page 68 -->

### **List of Changes in VOP Rulebook version 1.1 compared to versions 1.0**

#### **Key:**

Column one contains the rulebook reference.

Column two contains a description of the amendment.

Column three contains the type of amendment, as classified below:

1. TYPO: typing and layout errors

2. CLAR: clarification of the text

3. CHAN: change of the Rulebook content

|**Section**|**Description**|**Type**|
|---|---|---|
|**0.1**|Update of the references table|CHAN|
|**1.3 step 5**|Addition of clarifications on the wording of the communication<br>messages between PSPs and PSUs are left to the discretion of the PSPs|<sup>CLAR</sup>|
|**3.2.1**|Removal of one matching result in the combination Payment Account<br>Number- identification code|TYPO|
|**3.3.2**|Clarifications of the use of the Timestamp|CLAR|
|**3.3.2 B**|Addition of clarifications on the wording of the communication<br>messages between PSPs and PSUs are left to the discretion of the PSPs|<sup>CLAR</sup>|
|**3.4 - PT-**<br>**01.07**|Addition of clarifications on the wording of the communication<br>messages between PSPs and PSUs are left to the discretion of the PSPs|<sup>CLAR</sup>|
|**3.6.1**|Specify that only a BIC 11 format is allowed in attributes AT-C002 and<br>AT-D002|CHAN|
|**3.6.1**|Removal of one matching result in attribute AT-R011|TYPO|
|**3.8 - point**<br>**18**|Correction of the sentence|TYPO|
|**5**|Replacement of VOP TF into VOP WG|TYPO|
|**6**|Update of some definitions|CHAN|
