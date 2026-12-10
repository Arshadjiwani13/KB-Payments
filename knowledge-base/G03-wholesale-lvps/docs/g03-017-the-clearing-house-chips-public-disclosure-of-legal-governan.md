---
document_id: g03-017
title: The Clearing House — CHIPS Public Disclosure of Legal, Governance, Risk Management and Operating Framework (Oct 2026)
group: G03
group_title: Wholesale & Large-Value Payment Systems (LVPS)
source: The Clearing House Payments Company
regulator: TCH
jurisdiction: US
doc_type: report
tier: 1B
status: in-force
effective_date: 2026-10
licence: public
source_url: https://www.theclearinghouse.org/-/media/New/TCH/Documents/Payment-Systems/CHIPS/CHIPS-Public-Disclosure-Oct-2026.pdf
format: pdf
page_count: 130
retrieved: '2026-12-10'
retrieval_status: OK
sha256: dce34c764f624e510f5eaf24f75cc9a19ac458b9e486bf584addd10ab4971b69
converter: pymupdf4llm/2.0
tags:
- clearing
- g03
- pfmi
- report
- settlement
- tch
- us
---

# The Clearing House — CHIPS Public Disclosure of Legal, Governance, Risk Management and Operating Framework (Oct 2026)

> **Publisher:** The Clearing House Payments Company · **Jurisdiction:** US · **Type:** report · **Tier:** 1B · **Status:** in-force · **Date:** 2026-10  
> **Source:** <https://www.theclearinghouse.org/-/media/New/TCH/Documents/Payment-Systems/CHIPS/CHIPS-Public-Disclosure-Oct-2026.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 130 · **Original:** [g03-017-the-clearing-house-chips-public-disclosure-of-legal-governan.pdf](../originals/g03-017-the-clearing-house-chips-public-disclosure-of-legal-governan.pdf)  
> CHIPS PFMI disclosure: hybrid net settlement with LSM, risk management, operations

---

<!-- page 1 -->

**CHIPS Public Disclosure of Legal, Governance, Risk Management, and Operating Framework**

**October 2026**

TCH Public

<!-- page 2 -->

# **I. EXECUTIVE SUMMARY**

The Committee on Payments and Market Infrastructures (“CPMI”) and the Technical Committee of the International Organization of Securities Commissions (“IOSCO”) recognize the critical role that financial market infrastructures (“FMIs”) serve in fostering financial stability. In April 2012, CPMI<sup>1</sup> and IOSCO published the Principles for Financial Market Infrastructures (“PFMI”)<sup>2</sup> noting that since FMIs facilitate the clearing, settlement, and recording of monetary and other financial transactions, they can pose significant risks to the financial system if not properly managed. The PFMI serves as an international standard aimed at managing risks and promoting transparency and financial stability for FMIs.

Title VIII of the Dodd-Frank Wall Street Reform and Consumer Protection Act (the “DoddFrank Act”) requires the Board of Governors of the Federal Reserve System (“Federal Reserve Board”) to prescribe rules that include risk-management standards governing the operations related to the payment, clearing, and settlement activities of certain designated financial market utilities (“FMUs”). In prescribing these standards, the Federal Reserve Board must consider relevant international standards. Consequently, the Federal Reserve Board incorporated the principles from the PFMI into its implementing regulation, Regulation HH, and requires each designated FMU to provide a comprehensive public disclosure of its legal, governance, risk management, and operating framework clearly outlining its adherence to these risk-management standards.<sup>3</sup>

On July 18, 2012, the Financial Stability Oversight Council (“FSOC”) designated The Clearing House Payments Company L.L.C. (“PayCo”), which owns and operates the Clearing House Interbank Payment System (“CHIPS®”) service, as a systemically important financial market utility (“SIFMU”)<sup>4</sup> under Title VIII of the Dodd-Frank Act on the basis of its role as the operator of the CHIPS service.<sup>5</sup> This designation by FSOC subjects PayCo to the supervisory framework established under Title VIII of the Dodd-Frank Act. As the Federal Reserve Board is the supervisory agency for PayCo under Title VIII, PayCo is subject to Regulation HH, which sets forth requirements and standards for SIFMUs.

This document is intended to provide relevant disclosure to key stakeholders, including CHIPS participants and other relevant entities, on PayCo’s approach to observing the standards set forth in Regulation HH in its operation of the CHIPS service. As explained in

> 1 At the time of publication, CPMI was known as the Committee on Payments and Settlement Systems (“CPSS”).

> 2 Committee on Payment and Settlement Systems, Bank for International Settlements, Principles for Financial Market Infrastructures (Apr. 2012), _available at_ <u>http://www.bis.org/cpmi/publ/d101a.pdf.</u>

> 3 12 C.F.R. § 234.3(a)(23)(iv).

> 4 SIFMU and designated FMU are used interchangeably throughout this disclosure.

> 5  Financial Stability Oversight Council, 2012 Annual Report at 145.

<!-- page 3 -->

more detail herein, PayCo’s framework for the CHIPS service addresses Regulation HH’s standards for designated FMUs through:

- a well-founded legal basis,

- a clear, transparent, and documented governance structure,

- a sound risk management framework,

- effective management of indirect<sup>6</sup> liquidity risks,

- settlement finality, and

- effective management of operational risk.

> 6  There is no liquidity risk with respect to CHIPS payments. However, as explained in the discussion of Standard VII, PayCo has a robust program to manage indirect liquidity risk to its participants that may arise due to the absence or diminishing effectiveness of CHIPS liquidity efficiency.

<!-- page 4 -->

# **II. SUMMARY OF MAJOR CHANGES**

Consistent with Regulation HH, PayCo updates this disclosure at least every two years or to reflect changes to the CHIPS service or the environment in which it operates that would significantly change the accuracy of the statements provided.<sup>7</sup> PayCo last published a version of this disclosure in October 2024. Since that time, there have been three major changes<sup>8</sup> to the CHIPS service with respect to its design and operations: the first annual ISO 20022 Message Usage Guide (MUG) release, implementation of the Ledger Validation and Restauration (LVAR) tool, and implementation of endpoint security requirements attestation. In addition, the CHIPS systems and its participant took part in the first “Flip to CHIPS” test to simulate a protracted Fedwire outage..

## **Implementation of the 2025 Message Usage Guidelines (MUG)**

The project implemented the 2025 version of the ISO 20022 Message Usage Guidelines (MUGs) for CHIPS, aligning CHIPS with SWIFT and the broader HVPS+ harmonization roadmap. PayCo anticipates annual MUG updates through 2027, with this assessment focused specifically on the 2025 changes.

The most significant 2025 enhancement is the introduction of the Hybrid Postal Address, representing approximately 55% of the individual changes. For financial institutions, debtors, and creditors, CHIPS will support structured, unstructured, and the new hybrid postal address formats. The hybrid format combines mandatory structured fields, including Town Name and Country, with up to two 70-character address lines. Certain non-financial party components, such as Ultimate Debtor, Ultimate Creditor, Initiating Party, and Remittance Parties, will support structured and hybrid formats. Overall, the 2025 changes were incremental and considerably smaller in scope and complexity than the original CHIPS ISO 20022 implementation.

The Ledger Validation and Restoration (LVAR) tool automates the process PayCo uses to determine final CHIPS ledger positions for payout in the event of an irrecoverable loss of ledger data across all three data centers. LVAR replaces the current ledger restoration procedures, which are largely manual. LVAR is a contingency capability intended for use only in the extreme event that CHIPS ledger data cannot be recovered through TCH’s primary, secondary, or tertiary recovery mechanisms.

LVAR is an AWS-based application hosted in an environment that is separate from other PayCo systems and applications. This separation is designed to ensure that LVAR remains

> 7 12 C.F.R. § 234.3(a)(23)(v).

> 8 PayCo uses a different standard to identify changes that are major for purposes of this disclosure and changes that are material for purposes of 12 C.F.R. § 234.4(a).

<!-- page 5 -->

available during a catastrophic event in which other PayCo applications or infrastructure are unavailable. Throughout the day, selected CHIPS payment and funding data will be transmitted to LVAR at periodic intervals. The data will include key information about CHIPS payments and Fedwire funding transactions that can be used to calculate participants’ final ledger positions. The information transmitted to LVAR will not include personally identifiable information (PII).

If PayCo invokes its emergency ledger restoration procedures, LVAR will reduce the scope of potential data loss to payments released since the most recent data feed. Because LVAR is an externally accessible application, CHIPS participants will be able to access the tool and submit information regarding released payments that may have been lost following the last data feed. LVAR will use the data provided by PayCo and CHIPS participants to identify and restore lost payments and calculate participants’ final ledger positions.

## **Endpoint Security  Attestation**

Effective March 1, 2024, PayCo formalized endpoint security requirements for the CHIPS service through the establishment of new legal terms governing electronic access to the CHIPS service and new standalone technical requirements for endpoint security that CHIPS participants must comply with under the legal terms. This change is discussed in more detail under Standard XVII (Operational Risk). As part of its endpoint security program, PayCo subsequently established an annual attestation process under which CHIPS Participants attest to their compliance with applicable PayCo technical specifications and endpoint security requirements. In connection with the attestation, each Participant must conduct a risk-based self-assessment of its compliance and maintain remediation plans to promptly address identified areas of noncompliance. The attestation process also reinforces Participants’ obligations to promptly notify PayCo of security events and cooperate in investigating and correcting related issues.

### **Flip to CHIPS Resiliency Exercise**

Beginning in 2025, PayCo established an annual “Flip to CHIPS” resiliency exercise to test the ability of CHIPS and its Participants to support payment activity in the event of a prolonged disruption to Fedwire Funds Service. The exercise is designed to simulate a scenario in which Fedwire is unavailable for an entire business day and CHIPS Participants must convert CHIPS-eligible Fedwire Funds payments to CHIPS and process those payments through the CHIPS production environment. The first Flip to CHIPS exercise was conducted on September 20, 2025.

The exercise is intended to validate the operational readiness of both PayCo and CHIPS Participants to use CHIPS as an alternative payment channel during a significant Fedwire disruption. It tests Participants’ ability to convert, send, receive, and process in-scope

<!-- page 6 -->

payments through CHIPS and tests PayCo’s contingency funding arrangements for supporting CHIPS funding during the simulated disruption'.

<!-- page 7 -->

# **III. GENERAL BACKGROUND ON THE CLEARING HOUSE PAYMENTS COMPANY AND THE CHIPS SERVICE**

# **PayCo**

The New York Clearing House Association was established in 1853 to affect the daily exchanges between its members and the settlement of balances resulting from such exchanges and to promote the maintenance of conservative banking through wise and intelligent cooperation. The New York Clearing House Association converted into a Delaware limited liability company in 1998 and assigned its payments businesses to affiliated companies that were also established at that time.<sup>10</sup> As part of a corporate reorganization in 2004, The Clearing House Association L.L.C. (the “Association”)<sup>11</sup> formed PayCo as a Delaware limited liability company and merged the Association’s various affiliates into PayCo. The purpose of the reorganization was to provide more unified governance and efficient operation and delivery of payment services.

Under Delaware law, ownership of an LLC is vested in one or more “members.”<sup>12</sup> An LLC may establish different classes of members,<sup>13</sup> and PayCo has established three classes of members: Class A, Class AA, and the organizing member. The Association is the sole organizing member and holds a 1% common membership interest and a preferred membership interest in PayCo. Each Class A member has a common membership interest in PayCo equal to each other Class A member’s common membership interest, and each Class AA member has a common membership interest in PayCo that is equal to each other Class AA member’s common membership interest and to one-fourth of the common membership interest of a Class A member.<sup>14</sup> As of August 2024, there are 22 Class A members and four Class AA members.<sup>15</sup>

In addition, PayCo has a wholly owned subsidiary, .  Askeladden L.L.C., a Delaware LLC, that houses the Patent Quality Initiative (“PQI”). PQI is an education, information, and advocacy effort to improve the understanding, use, and reliability of patents in financial services and elsewhere.

> 10 The name was changed to The Clearing House Association L.L.C. on June 28, 2004.

> 11 The Association continues its operations as the country’s oldest banking trade association. This nonpartisan organization provides informed advocacy and thought leadership on critical paymentsrelated issues. The Association advocates on payments-related regulatory, legislative, and public policy issues on behalf of the financial industry before policymakers, courts of law, and standardsetting bodies.

12 Del. Code Ann. tit. 6 §§ 18-101(8), 18-301.

> 13 Del. Code Ann. tit. 6 § 18-302.

> 14A membership interest (also known as a limited liability company interest) is a member’s share of the company’s profits and losses of an LLC and its right to receive distributions of the LLC’s assets. _See_ Del. Code Ann. tit. 6 § 18-101(10).

15 Appendix B contains a list of members.

<!-- page 8 -->

_<u>Figure 1</u>_ <u>. PayCo’s Legal Ownership Structure</u>

As discussed further in Standard II (Governance), PayCo is under the direction of two boards of directors: the Supervisory Board and the Managing Board of Directors (“Managing Board”). The Supervisory Board is responsible for managing the business and affairs of PayCo and has ultimate authority and responsibility for overseeing PayCo. The Managing Board reports to the Supervisory Board and has responsibility for the oversight of PayCo’s business and financial performance and for the establishment of PayCo’s strategic agenda.  As permitted by PayCo’s bylaws, the Managing Board has several committees to assist in its responsibilities. These committees can be divided into two categories, business committees and other committees. There are five business committees, one for each of its five main business lines. Among other things, these committees provide PayCo with strategic advice and, under authority delegated by the Managing Board, may establish, amend, repeal, or restate rules relating to their business lines. The other committees generally have specific topical areas of responsibility including finance, enterprise risk, investment, audit, and compensation.

<!-- page 9 -->

PayCo is the operator of the CHIPS service, the RTP® network, the EPN® network, and SVPCO (Image Exchange Network). As discussed in more detail below, the CHIPS service facilitates large-dollar electronic funds transfers between participants. The RTP network, launched in 2017, operates 24 hours a day, seven days a week, as an instant payment system. The EPN network is the private-sector ACH network operated by PayCo; as such, it is predominantly a retail payment service that handles electronic funds transfers. SVPCO provides electronic check clearing (image exchange) and related services. In addition, each operating day, PayCo clears and settles nearly half of all wire, commercial automated clearinghouse (“ACH”), and check image transactions, as well as nearly all instant payments in the United States, representing a value of approximately $2 trillion.

PayCo also operates services ancillary to its core payment infrastructures. These ancillary services are the Electronic Check Clearing House Organization (“ECCHO®”) business line, which maintains check-image exchange rules for the private sector and provides education and other resources related to check image exchange to ECCHO members; The Clearing House Payments Authority, which offers mainly ACH-focused payments education, training, and compliance services; and a Token Service, a service that issues and manages tokens that can be used in lieu of account numbers in RTP payments and EPN payments.

The different areas of PayCo and their roles are described below.

### <u>Product</u>

Product is responsible for the management and growth of the CHIPS service, as well as the EPN, RTP, and SVPCO networks, and for ideation and development of product enhancements that respond to the needs of customers.

The current management for the CHIPS service consists of a Chief Product Officer, who is a member of the Executive Management team, reporting directly to PayCo’s CEO. The Chief Product Officer is supported by a senior vice president of Product who is responsible for leading core and strategic growth initiatives for the CHIPS service, as well as the EPN and SVPCO networks, and a vice president and senior product manager for the CHIPS service who reports directly to the senior vice president. The senior vice president and senior product manager work closely with the CHIPS Business Committee and are responsible for organizing committee meetings and keeping the committee informed regarding the performance, operations, and commercial initiatives of the CHIPS service.

### <u>Strategy</u>

Strategy is responsible for enhancing and executing PayCo’s strategic vision to shape the payments landscape. Strategy is responsible for market strategy and growth plans, strategic partnerships, and exploration, incubation, and innovation.

<!-- page 10 -->

### <u>Risk Office</u>

The Risk Office’s purpose is to deliver effective, sustainable, and compliant risk management practices that support the achievement of PayCo’s strategic objectives and ongoing management of the enterprise, while at the same time staying within PayCo’s risk appetite, in a manner consistent with PayCo’s responsibilities as a designated FMU. The Risk Office also assists with interacting with supervisors.

Enterprise Risk Management (“ERM”) is responsible for ensuring PayCo manages its risks across the enterprise in a consistent and appropriate manner by (i) defining and driving adoption of enterprise-wide risk management practices and standards, (ii) providing transparency of risks across the enterprise, and (iii) driving appropriate action for the governance, identification, and resolution of risks across the enterprise.

Information Security (“IS”) is responsible for ensuring PayCo appropriately manages the security of its information and technology assets to help ensure that critical systems or data are available as needed, the integrity of critical data is maintained, and no undesired or unpermitted usage or disclosure of sensitive information occurs.

Systemic and Liquidity Risk Management (“SLRM”) is responsible for ensuring PayCo appropriately manages the risks of (i) individual participants being unable, through usage of PayCo products and services, to effectively move or access funds in a timely manner or otherwise adequately manage their liquidity and (ii) PayCo products or services disrupting the payments sector within the broader financial markets such that the collective ability of participants in that sector to move or access funds effectively is impeded.

At the end of 2025 the SLRM function has been moved into the product management organization.

Vendor Risk Management (“VRM”) is responsible for ensuring that the risks associated with PayCo’s use of vendor-provided products and services are effectively identified, assessed, managed, and monitored. The VRM team establishes procedures and executes processes that are designed to help manage vendor-related risk on behalf of PayCo and in accordance with PayCo’s risk framework.

Model Risk Management (“MRM”) is responsible for ensuring PayCo effectively identifies, measures, and manages model risk for all models used by PayCo. The MRM team establishes procedures and executes processes that are designed to manage model risk and ensure the reliability of the models used at PayCo.

<u>Operations & Technology</u>

<!-- page 11 -->

Operations & Technology has overall responsibility for supporting PayCo’s core business lines, shared services, and support functions. This group covers multiple areas as described below:

The Client Service and Success team ensures customer success and enables PayCo to respond quickly and effectively to client needs.

The Product Engineering group encompasses multiple teams. The Strategic Product Engineering team is responsible for development, testing, and overall delivery of the RTP system. The Core Product Engineering team is responsible for PayCo’s core payment products, including the CHIPS service, as well as the EPN and SVPCO networks.

The Agile Governance and Administration team manages the Agile Service Management framework, system development life cycle, and project management governance, as well as O&T financials, contract administration, and O&T training and communications.

The Platform Engineering and Architecture encompasses multiple teams. The Strategic Platforms and Engineering team focuses on creating tooling and reusable components across products on PayCo’s journey to a common framework and vision for the future of payments. This team is also responsible for O&T innovation and corporate systems. The Enterprise Platforms team manages PayCo’s infrastructure technology, including IT services management, end-user services, and identity and access management security operations. The Enterprise Architecture team manages the key components of PayCo technology strategy, including the Architecture Review Board, reference architectures, and guiding principles for technology frameworks.

### <u>Client Relationship</u>

The Client Relationship team is responsible for all PayCo customer relationship functions, which include (i) interactions with customers on a periodic basis, holding account review meetings, and maintaining an ongoing level of engagement with key customers for all PayCo products; (ii) development of business cases for existing customers for new products, as well as driving additional volume on existing products; and (iii) selling to new customers, as well as facilitating business development and supporting third-party service providers in offering PayCo services.

<!-- page 12 -->

### <u>Legal</u>

Legal is responsible for providing legal support to PayCo business lines, reviewing contracts and leases, managing litigation involving PayCo, advising on employment and benefits matters, and interacting with supervisors. With respect to its business line support, Legal advises PayCo regarding compliance with applicable statutes and regulations, maintains and interprets payment system rules and administrative procedures, and provides legal advice to senior management on all aspects of PayCo operations.

### <u>Internal Audit</u>

Internal Audit provides independent, objective, and timely assurance to the Managing Board on the design and operating effectiveness of controls that mitigate current and emerging risks. Internal Audit develops an annual audit plan using a risk-based methodology that is approved by the Managing Board’s Audit Committee and provides periodic reports to the Managing Board summarizing the status of Internal Audit’s audit plan, results of audit activities, and details of any significant issues identified. The department monitors and reports on management's corrective actions to remediate issues and ensure that the actions taken sufficiently mitigate risk.

The audit entity universe is developed by the Internal Audit department and consists of the aggregation of several unique auditable entities. The universe that has been established is based primarily on the organizational structure of PayCo. Auditable entities are subject to risk assessments that involve an assessment of the inherent risks, control environment, and emerging risks to derive a composite risk rating, which governs frequency of Internal Audit review of that entity. In addition, Internal Audit may also complete targeted and project reviews during the fiscal year. These may be horizontal or thematic reviews, reviews of specific subjects, or reviews of key PayCo project initiatives.

### <u>Chief Operating Office</u>

The Chief Operating Officer is responsible for human resources, marketing and communications, corporate real estate and facilities, and finance. The office also includes PayCo’s Chief of Staff. The human resources team helps establish PayCo’s people strategy and guide the direction of the firm with respect to personnel matters. The marketing team helps ensure greater consistency and strategy of PayCo’s messaging and branding. The corporate real estate management team focuses on corporate footprint and sustainability efforts. The finance team handles core finance and procurement for PayCo. The Chief of Staff supports the CEO and Supervisory and Managing Board matters.

# **The CHIPS Service**

The CHIPS service is a funds-transfer system that transmits and settles payment orders in U.S. dollars. The CHIPS service is one of the two major U.S. funds transfer systems that are

<!-- page 13 -->

considered high-value payment systems (“HVPS”) and the only one that is privately owned. FRFS operates the other major HVPS, Fedwire Funds Service.<sup>16</sup>

Most HPVS are real-time gross settlement (“RTGS”) systems that settle each payment individually as it is released to the receiving participant. The benefit of this type of settlement is that it is immediate and eliminates credit risk between the sending participant and receiving participant. The detriment of this type of settlement is that it requires a significant amount of liquidity since each payment settles separately.

The CHIPS service is a hybrid settlement system. It continuously settles payment obligations between participants (rather than netting once or periodically during the operating day) and immediately settles payments upon their release (settling net amounts rather than gross amounts). To accomplish this hybrid settlement, the CHIPS service stores inbound payments in a queue and uses a liquidity-saving algorithm to select payments from the queue for release and settlement in a liquidity efficient manner. Payments may be released instantly against available balances or may be off set (bilaterally or multilaterally) and released.

The CHIPS service is primarily used to clear and settle the U.S. dollar leg of cross-border funds transfers. Based on data derived from the fourth quarter of 2025, approximately 88% of payments that clear and settle through the CHIPS service begin or end outside the U.S.<sup>17</sup> On an average business day, the CHIPS service transmits and settles over 666,077 payment messages<sup>18</sup> worth an aggregate of $2.24 trillion.<sup>19</sup>

> 16 The Fedwire Funds Service is a real-time, gross settlement system. Each transaction is processed individually and settled upon receipt via a highly secure electronic network. Settlement of funds is immediate, final, and irrevocable. The Federal Reserve, Fedwire Funds Service, _available at_ <u>https://www.frbservices.org/financial-services/wires.</u> Over 4,700 participants can send or receive funds transfers over the Fedwire Funds Service. Fedwire Funds Service Product Sheet, _available at_ <u>https://www.frbservices.org/binaries/content/assets/crsocms/financial-services/wires/funds.pdf.</u> 17 This statistic is based on data derived from transactions during the specified period.

18 A “payment message” in this context is an electronic message that, when released by the CHIPS service, instructs a receiving participant to pay, or cause another bank to pay, a fixed amount of money to a beneficiary. CHIPS Rules and Administrative Procedures, Rule 1(a)(11) (effective March 11, 2024), _available at_ <u>https://media.theclearinghouse.org/-/media/New/TCH/Documents/PaymentSystems/CHIPS_Rules_and_Administrative_Procedures_03_01_2024.pdf?rev=2192b9738b3a4775b 2f7f13a32bcc321.</u>

19 Based on 2023 CHIPS activity. A summary of annual activity from 1970 to the last calendar year may be found PayCo’s website. _See_ CHIPS, Annual Statistics From 1970 to 2024, _available at_ <u>https://media.theclearinghouse.org/-/media/New/TCH/Documents/PaymentSystems/CHIPS_volume_value_YTD_March_2024_v3.pdf?rev=d2dc9ab0676a452cbdc6aa2dd027e9 f0.</u>

<!-- page 14 -->

|**CHIPS System Key Statistics(based**|**on 2025 annual data)**<sup>**20**</sup>|
|---|---|
|Total Annual Dollar Amount|$559,157,076,930,000|
|Average DailyDollar Amount|$2,236,628,307,000|
|Total Annual Transactions|166,519,140.00|
|Average DailyTransactions|666,077|
|Average Dollar Amount Per Payment|$3,357,915|

Through the year 2025, the CHIPS service has achieved its application availability target of greater than 99.97%.<sup>21</sup> The year-to-date average of application availability for the CHIPS service is 100%.<sup>22</sup>

PayCo began operating the CHIPS service in 1970 with the aim of simplifying and expediting interbank payments in New York City.<sup>23</sup> Over the years, the CHIPS service has undergone several significant changes to its payments processing structure to better serve the financial services industry. Originally, the CHIPS service was established as a next-day settlement system among participants.<sup>24</sup> However, on October 1, 1981, it transitioned to a same-day settlement system, significantly improving the speed and efficiency of transactions.<sup>25</sup> In 2000, PayCo implemented another significant change to the CHIPS settlement process by moving from an end-of-day deferred net settlement to the current system of intraday settlement.<sup>26</sup> Under the former deferred net settlement procedure, payments were

> 20 _Id_ .

> 21 Based on data from January through  December of 2025.

> 22 _Id_ .

23 The Clearing House Interbank Payments System (CHIPS), A Recognition of its Twentieth Anniversary, 1970 – 1990, The New York Clearing House Association (1990).

24 Thus, the CHIPS service was originally designed as a deferred, net settlement system. Payment systems that use this kind of settlement net payment obligations between participants and require participants to settle for their net amounts at the end of the day or at certain points during the operating day. The benefit of this type of settlement is that it takes less liquidity to settle payments since participants settle for net, rather than gross amounts. The detriment of this type of settlement is that it involves liquidity and credit risk. Receiving participants receive payments before the payments are settled. There is the possibility that participants will be unable to meet their settlement obligation at the future point in time when settlement is due (liquidity risk) or be unable to settle their obligation at all (credit risk).

25 Id.

26 In 2025 PayCo estimates that the algorithm generated an economic value for CHIPS participants and the financial system of $5.5 billion, or $22 million per day  The liquidity efficiency of CHIPS averaged 26:1 in 2023, meaning that $1 contributed to the network in funding supported $26 in settled value, with most payments settling in mere seconds. This contrasts with the average of 6.6:1 liquidity efficiency in other major large-value payment systems around the world. _<u>See</u>_ <u>James</u> McAndrews & Dean Vartin, _The Use of Liquidity in CHIPS_ , at 2 (Apr. 2022), _available at_ <u>https://media.theclearinghouse.org/-/media/New/TCH/Documents/PaymentSystems/CHIPS_Liquidity_Algorithm_April_2022.pdf?rev=4b5d1cc768ac4de38fcca14de63263d1&h ash=5F76D821581C74E0F95FB76D5B0E845D; FNA,</u> _Assessing the Efficiency of CHIPS: FNA_

<!-- page 15 -->

processed throughout the day, and, upon passing various bilateral and multilateral risk controls, were released with the resulting multilateral net positions finally settled at the end of the day. The new settlement process introduced in 2000 features a continuous netting design, which enables the CHIPS service to finally settle payments throughout the day. This intraday settlement process has enhanced liquidity management and reduced settlement risk and distinguishes the CHIPS service from most other HPVS that are RTGS systems that settle each payment individually as it is released to the receiving participant.

CHIPS hybrid settlement reduces the liquidity needed to settle payments relative to a realtime gross settlement system such as Fedwire Funds Service. CHIPS settlement model also enables final settlement of net positions to occur immediately upon the release of payments to the CHIPS receiving participant. It is designed to provide the efficiency of a netting system with the finality of a real-time gross settlement system. Hence, the CHIPS service is unique among HVPS as it provides its participants with both liquidity efficiency and immediate, final settlement.

The CHIPS service has operated in a reliable manner, settling payments and distributing endof-day positions, even during financial crises, the terrorist attacks of September 11, 2001, the COVID-19 pandemic, and natural disasters.  As of May 13, 2026, there were 43 CHIPS participants.<sup>27</sup> CHIPS participants are U.S. commercial banks or foreign banks with a U.S. branch or agency.

# **Legal and Supervisory Frameworks**

As more fully discussed in Standard I (Legal Basis), there is a comprehensive and clear legal framework that applies to the CHIPS service and CHIPS payments that consists of both federal and state statutes and contractual terms. More specifically, Article 4-A of the New York Uniform Commercial Code (“U.C.C.”) and the CHIPS Rules and Administrative Procedures (“CHIPS Rules”) serve as the legal foundation of the CHIPS service with federal bank resolution laws providing important additional protections. Other U.S. laws and regulations may affect the CHIPS payments, such as the Electronic Fund Transfer Act relating to consumer remittance transfers or the CHIPS service, such as the netting provisions of the Federal Deposit Insurance Corporation Improvement Act of 1991 (“FDICIA”).

As noted above, FSOC designated PayCo as a SIFMU based on its operation of the CHIPS service. This subjects PayCo to the supervisory framework established under Title VIII of the

_Simulation prepared for The Clearing House_ (January 2023), _available at_ https://media.theclearinghouse.org/-/media/New/TCH/Documents/PaymentSystems/FNA_CHIPS_Review_Public_Distribution_January_2023.pdf?rev=def326787ed942b8b4da5 ae6be7db3bd&hash=397A2559090DA4265C61899DA2000B83. 27 Appendix A contains a list of CHIPS participants.

<!-- page 16 -->

Dodd-Frank Act and means PayCo is subject to continuous supervision by the Federal Reserve Board for its operation of the CHIPS service. The Federal Reserve Board’s role includes setting and enforcing risk management standards, conducting regular examinations, and requiring SIFMUs to take corrective action, if necessary. PayCo is also supervised under the Federal Financial Institutions Examination Council’s (“FFIEC”) significant service provider program in connection with the provision of services, including services related to the CHIPS service, to financial institutions.

# **System Design and Operation**

_<u>Figure 2</u>_ <u>. How CHIPS Works</u>

## **Prefunding and Prefunded Positions**

Each CHIPS operating day, each CHIPS participant must arrange to have a predetermined amount deposited into the CHIPS Prefunded Balance Account maintained by the Federal Reserve Bank of New York (“FRBNY”).<sup>28</sup> The amount required at the opening of the CHIPS

> 28 For more information about the CHIPS Prefunded Balance Account, see Standard IX (Money Settlements).

<!-- page 17 -->

service is referred to as a participant’s “opening position requirement”.<sup>29</sup> A participant cannot send a CHIPS payment until it has satisfied its opening position requirement. A participant cannot receive a CHIPS payment until it sends at least one CHIPS payment.<sup>30</sup>

Once a participant has provided its opening position requirement, it is permitted to transfer additional funds (its “initial supplemental position”) to the CHIPS Prefunded Balance Account.<sup>31</sup> There is no limit on the amount that a participant may add as supplemental funding, and participants may continue to add supplemental funding throughout the day until the end-of-day closing procedure begins.

The amounts deposited in the CHIPS Prefunded Balance Account are recorded as the participant’s positions on the CHIPS ledger. Specifically, the CHIPS service maintains separate records of each participant’s (i) opening primary position<sup>32</sup> and any increases or decreases to the opening primary position resulting from sending or receiving payment messages (its “current primary position”<sup>33</sup> ); (ii) initial supplemental position,<sup>34</sup> including any increases or decreases to the initial supplemental position resulting from sending or receiving payment messages and any additions to or withdrawals from the supplemental position (the initial supplemental position, including these increases and decreases, is called the “current supplemental position”<sup>35</sup> ); and (iii) a “combined position,”<sup>36</sup> which is the sum of the current primary position and the current supplemental position.

For simplicity, this disclosure will refer generically to a participant’s “prefunded position” when there is not a need to distinguish between the current, supplemental, or combined position.

> 29 CHIPS Rule 12(b)(1)(B). A participant’s opening position requirement amount is determined by a formula “reasonably designed to facilitate the [CHIPS payment message] release methodology.” CHIPS Rule 12(b)(1)(A). The opening position requirement is recalculated weekly. A participant may also request and PayCo in its sole discretion may agree that a participant may have a predetermined opening position; however, it may not be less than the system-calculated position. _Id._

> 30 CHIPS Rule 2(c)(2)(B).

> 31 CHIPS Rule 12(c)(1).

> 32 CHIPS Rule 12(b)(1)(D).

> 33 CHIPS Rule 12(b)(2).

> 34 CHIPS Rule 12(c)(1).

> 35 CHIPS Rule 12(c)(2).

> 36 CHIPS Rule 12(d)(1).

<!-- page 18 -->

## **Payment Processing**

A CHIPS participant sends a payment message to the CHIPS service in an ISO 20022 structured format through one of two multiprotocol label switching (“MPLS”) private networks that are operated by different telecommunications carriers.<sup>37</sup> PayCo offers CHIPS participants industry standard methods of authenticating and securing messages exchanged between the CHIPS service and its participants. Additional measures were added with the migration to ISO 20022 messages. While the details of these protocols are available to CHIPS participants, they are not published here for security reasons.

Upon receipt of a payment message, the CHIPS service performs XML schema validation and cross-element rule checks to ensure each message meets certain requirements under the message usage guidelines established for the CHIPS service. If the message fails that validation check, it will be rejected. If it passes the validation check, it is passed to the CHIPS core processor for additional system syntax checks. Any payment message that does not pass those syntax checks will be rejected. A payment message that passes both XML schema validation and the additional system syntax checks will be placed in a queue where a computer algorithm determines whether to release it to the receiving participant.  The payment message is released if the algorithm determines that the payment message can be settled within the parameters set by the CHIPS Rules.<sup>38</sup>

More specifically, the CHIPS service controls the release of payment messages to ensure that no participant’s prefunded position ever falls below zero.<sup>39</sup> In addition, the release of payment messages is controlled to prevent any receiving participant from accumulating liquidity to a degree that could cause an imbalance in the availability of liquidity that hinders the system’s ability to release payment messages efficiently. To achieve this, payment messages will not be released to a participant if the receipt of payment messages would cause the receiving participant’s current primary position to exceed a multiple of its opening primary position (“maximum current primary position”).<sup>40</sup>

Under the CHIPS Rules, the release of a payment message obligates the sending participant to pay the amount of the payment message to the receiving participant. Settlement of this obligation takes place simultaneously with the release of the payment message by debit to

37 The option to send payments via a PayCo operated VPN was added in 2025.

> 38 _See_ CHIPS Rules 2(c), 13(a).

39 CHIPS Rule 12(e).

> 40 CHIPS Rule 12(e)(1). At present, the multiple is two times the opening primary position until

> 3:00 p.m. ET, at which time the multiple is increased by a predetermined factor specific to each participant that is tailored to maximize the flow of payment messages through the CHIPS service. The factor is reviewed annually and takes into account the participant’s average unresolved positions at

3pm.

<!-- page 19 -->

the position of the sending participant on the CHIPS ledger and an identical credit to the position of the receiving participant on the CHIPS ledger.

A participant’s position on the CHIPS ledger represents a contingent claim against all of the other CHIPS participants to get paid the amount of the ledger position at the close of the CHIPS operating day, if any, exclusively from the balance in the CHIPS Prefunded Balance Account.  Funds in the CHIPS Prefunded Balance Account are held for the joint benefit of all funding participants, and the disposition of the funds are subject to the CHIPS Rules.

## **Normal, High, or Urgent Payment Messages**

Participants have the option to designate any payment message as normal, high, or urgent. The CHIPS service is designed to prioritize the release of payment messages based on the priority designation. Specifically, urgent payment messages are released before high messages, and high payment messages are released before normal payment messages. All payment messages received without a preference designation are treated as having normal priority.<sup>41</sup>

A participant may designate any portion or the entire amount it has added to its supplemental position as a “reserved supplemental position” to be used exclusively for the settlement and release of its urgent and preferred payment messages. Alternatively, a participant may request the use of functionality that automatically reserves the portion of the participant’s supplemental position that is eligible to be reserved in the amount of any unreleased urgent payments that the participant has sent to the CHIPS service.

## **Accounting**

Until the CHIPS service closes for the delivery of new payment messages, the CHIPS service maintains a separate record of each participant’s current primary position and its current supplemental position. When a payment message is settled by deducting an amount from the sending participant’s current primary position, the receiving participant’s current primary position is increased by an identical amount. Similarly, when a payment message is settled by deducting an amount from the sending participant’s current supplemental position, the receiving participant’s current supplemental position is increased by an identical amount.<sup>42</sup> The CHIPS service ensures that neither of these positions ever falls below zero and that the maximum limits on these positions are not breached.<sup>43</sup>

The sum of a participant’s current primary position and its current supplemental position is its “combined position.”<sup>44</sup> Because it is the sum of two positive numbers, this combined

> 41 CHIPS Rule 13(a)(1)(B).

> 42 CHIPS Rule 13(b).

> 43 CHIPS Rule 13(a)(1)(A).

> 44 CHIPS Rule 12(d)(2).

<!-- page 20 -->

position cannot fall below zero. When the end-of-day closing procedure commences, however, the CHIPS service combines the primary and supplemental positions into the combined position and stops tracking separate primary and supplemental positions.<sup>45</sup>

## **Withdrawals**

No participant has the right to withdraw any amount from the CHIPS Prefunded Balance Account. Instead, a participant desiring a payout of a portion of its position must make a request to PayCo. If the request is consistent with the CHIPS Rules, PayCo, as agent for all funding participants, may then transfer funds to that participant from the CHIPS Prefunded Balance Account.<sup>46</sup>

Under the CHIPS Rules, a participant may never request a withdrawal of its primary position. The amount of a participant’s current supplemental position, however, may be withdrawn during the CHIPS operating day. If a participant is using Early Release,<sup>47</sup> it may request to withdraw all or a portion of the current supplemental position.<sup>48</sup> If a participant is not using Early Release, then it may only request to withdraw that portion of the current supplemental position that is less than or equal to the amount of supplemental transfers the participant has made to the CHIPS Prefunded Balance Account.<sup>49</sup> For example, if a participant has deposited $1 million to the CHIPS Prefunded Balance Account, resulting in a supplemental position of $1 million dollars then the participant may request a withdrawal of its supplemental position up to $1 million dollars; this is true even if the participant receives payment messages that results in  its current supplemental position exceeding $1 million, the participant may request PayCo to send it no more than $1 million from the CHIPS Prefunded Balance Account. Likewise, a participant that has not contributed any supplemental funding to the CHIPS Prefunded Balance Account and has not signed up for Early Release but that received CHIPS payments resulting in a current supplemental position may not request PayCo to send it any amount from the CHIPS Prefunded Balance Account.

## **Treatment and Status of Unreleased Payment Messages**

At the close of business, the CHIPS service takes the following actions: (i) cancels any payment messages that remain unreleased because the receiving participant did not prefund its opening position requirement and send a payment;<sup>51</sup> and (ii) nets, sets off, and

> 45 CHIPS Rule 13(c)(1).

> 46 CHIPS Rule 12(f)(2).

> 47 Early Release is a feature that PayCo introduced to the CHIPS service so CHIPS participants that wish to more actively manage their liquidity can do so. PayCo can enable and disable the Early Release capability for individual participants, as well as at the system level, if circumstances require.

> 48 As of August 2024, 19 CHIPS participants have enabled Early Release.

> 49 CHIPS Rule 12(f)(1).

> 51 The CHIPS service will not release a payment to a participant on any day until it has prefunded its initial opening position requirement and sent a payment. CHIPS Rule 2(c)(2)(B).

<!-- page 21 -->

releases as many of the remaining payment messages as possible, without regard for any participant’s maximum combined position (i.e., the maximum combined position restraint is removed, although the minimum combined position limit remains).<sup>52</sup> This process occasionally releases a few additional payment messages. Immediately following this procedure, the CHIPS service calculates a multilateral net balance for each participant based upon the remaining unreleased payment messages without actually netting, setting off, or releasing those payment messages.<sup>53</sup> The resulting multilateral net balance for each participant (debit or credit) is combined with that participant’s combined position (which is always zero or greater) to calculate the participant’s closing position.<sup>54</sup> Each participant then receives an administrative message from the CHIPS service advising it of its closing position; a negative closing position is a “closing position requirement.”<sup>55</sup> In 2023, the aggregate of these closing position requirements averaged $6.98 billion, or around 0.354% of the average operating day’s total value.

Each participant with a closing position requirement has 30 minutes from the time it is notified of the closing position requirement to send a Fedwire funds transfer in the amount of its closing position requirement to the CHIPS Prefunded Balance Account.<sup>56</sup> Once all funds transfers from participants with closing position requirements have been received in the CHIPS Prefunded Balance Account, the remaining unreleased CHIPS payment messages are netted, set off, and released.<sup>57</sup> Following this process each of the participants that provides a closing position will have a zero final position on the CHIPS ledger. the CHIPS service then sends each participant that has a positive final position a Fedwire funds transfer in the amount of its final position from the CHIPS Prefunded Balance Account.<sup>58</sup>

Although each participant with a closing position requirement is expected to send a Fedwire funds transfer in the amount of that requirement to the CHIPS Prefunded Balance Account, it is possible that a participant may be unable to do so in a timely manner. In that case, participants’ closing positions are recalculated using the available balances as adjusted by the addition of amounts from the participants that have paid their closing position requirements during the final funding phase.<sup>59</sup> The payment messages of any participant that did not send the required Fedwire funds transfers are included in this recalculation to allow the CHIPS service to release as many payment messages as possible.

> 52 CHIPS Rule 13(c)(1).

> 53 CHIPS Rule 13(c)(2).

> 54 _Id_ .

> 55 _Id_ .

> 56 CHIPS Rule 13(c)(3). A supervisory message is sent to all participants at CHIPS cutoff. An end-ofday balance report provides the closing position requirements.

> 57 CHIPS Rule 13(c)(3)(A)(i).

> 58 CHIPS Rule 13(c)(3)(A)(ii). A participant can have a positive final position or no final position (i.e., the position is 0); it can never have a negative final position.

> 59 CHIPS Rule 13(c)(3)(B).

<!-- page 22 -->

Any payment messages that remain unreleased following this procedure expire, and the participant that sent each expired payment message is notified that it was not released.<sup>60</sup> Participants may be able to make such payments through other means (e.g., through Fedwire Funds Service or a correspondent).

## **Operating Hours**

The CHIPS service opens at 9:00 p.m. Eastern time (“ET”) on the calendar day preceding each operating day (even if the preceding calendar day is a holiday or weekend) and closes at 6:00 p.m. ET each operating day. For example, the CHIPS service opens at 9:00 p.m. ET on Sunday night for the Monday operating day. The CHIPS service does not operate on weekends or certain designated holidays.<sup>61</sup>

> 60 CHIPS Rule 13(d).

> 61 The CHIPS holiday schedule is publicly available. _See_ CHIPS Holiday Schedule, _available at_ <u>https://media.theclearinghouse.org/-/media/New/TCH/Documents/PaymentSystems/CHIPS_Holiday_Schedule_06-22-2022.pdf?rev=36d39c3790244523ab3df55dd2ac85da.</u>

<!-- page 23 -->

# **IV.STANDARD-BY-STANDARD SUMMARY NARRATIVE**

Regulation HH requires a designated FMU to assess itself against the requirements set forth in Regulation HH. In some instances, the Regulation HH requirements incorporate into regulation the key considerations published by the CPMI-IOSCO related to the PFMIs. Where Regulation HH adopted the key considerations, PayCo’s assessment refers to the consideration as worded in the regulation. Where, however, Regulation HH simply reflects one of the principles, PayCo has assessed itself taking into account the CPMI-IOSCO key considerations.  Those key considerations refer to FMIs rather than designated FMUs. Hence, both terms are used in this Section IV.

# **Standard I: Legal Basis**

The designated FMU has a well-founded, clear, transparent, and enforceable legal basis for each material aspect of its activities in all relevant jurisdictions.<sup>**62**</sup>

The CHIPS service observes Standard I.

- **1.1 The legal basis should provide a high degree of certainty for each material aspect of an FMI’s activities in all relevant jurisdictions.**

- **1.2 An FMI should have rules, procedures, and contracts that are clear, understandable, and consistent with relevant laws and regulations.**

## **General Legal Framework**

The laws of the State of New York and the federal laws of the United States of America, including the netting provisions of FDICIA,<sup>63</sup> provide for a comprehensive and wellestablished legal framework for payment orders that are sent and settled over the CHIPS service. In addition, the CHIPS Participant Agreement and CHIPS Rules provide CHIPS participants with a clear explanation of their legal rights and responsibilities with respect to their participation in CHIPS and the CHIPS payments they send or receive.

The CHIPS Rules provide a comprehensive set of rules for all material aspects of the CHIPS service, including the following areas:

> 62 12 C.F.R. § 234.3(a)(1).

> 63 12 U.S.C. §§ 4401–4407.

<!-- page 24 -->

- Delivering, storing, releasing, and receiving payment messages;

- Connection to the CHIPS service;

- Primary and backup data centers;

- Confidentiality;

- Beneficiary identification;

- Settlement procedures;

- Liability;

- Fraudulent transfers;

- CHIPS Prefunded Balance Account;

- Participant positions on ledger;

- Rights and responsibilities of participants;

- Audit rights;

- Contingency procedures; and

- Indemnification.

As discussed in more detail in Standard II (Governance), the CHIPS Business Committee is authorized to establish, amend, repeal, or restate the CHIPS Rules. This authority was delegated to it by PayCo’s managing board of directors (“Managing Board”) as permitted by PayCo’s bylaws (“Bylaws”). Generally, PayCo initiates the rule change process by having PayCo lawyers draft proposed revisions to the CHIPS Rules and then soliciting feedback from the CHIPS Business Committee.  Business Committee members may involve appropriate lawyers and other stakeholders from their organizations to review the changes to the rules. When necessary, PayCo retains outside counsel to provide guidance on the applicability of U.S. law. Based on feedback received, PayCo may make further revisions before presenting the proposed rule changes for approval. This process ensures that the CHIPS Rules are clear and understandable.

Further, Regulation HH requires PayCo to provide at least 60 days’ advance notice to the Federal Reserve Board of any proposed change to its rules, procedures, or operations that could materially affect the nature or level of risks presented to the CHIPS service, CHIPS participants, or the market.<sup>64</sup> Accordingly, all CHIPS Rules revisions are assessed for materiality to determine whether they require advance notice to the Federal Reserve Board before implementation.

To enhance transparency, the CHIPS Rules are publicly accessible on PayCo’s website.<sup>65</sup>

> 64 12 C.F.R. § 234.4(a)(1). Regulation HH does permit designated FMUs to implement emergency changes in some circumstances with after the fact notification, however. _See_ 12 C.F.R. § 234.4(b)(1).

> 65 _See_ CHIPS Rules and Administrative Procedures (effective Mar. 1, 2024), _available at_ <u>https://media.theclearinghouse.org/-/media/New/TCH/Documents/Payment-</u>

> <u>Systems/CHIPS_Rules_and_Administrative_Procedures_03_01_2024.pdf?rev=2192b9738b3a4775b 2f7f13a32bcc321.</u>

<!-- page 25 -->

## **Applicable Law**

### **_New York U.C.C. Article 4-A_**

CHIPS Rule 3 provides that “[t]he rights and obligations of Participants and all other parties to a funds transfer of which a CHIPS payment message is a part, arising from the funds transfer or from these Rules, shall be governed by the laws of the State of New York.”

The principal New York law governing funds transfers is Article 4-A of the New York U.C.C. Article 4-A permits a funds transfer system operated by an association of banks, like PayCo, to establish funds- transfer system rules, such as the CHIPS Rules.

Under New York law:

A funds-transfer system rule may select the law of a particular jurisdiction to govern (i) the rights and obligations between participating banks with respect to payment orders transmitted or processed through the system, or (ii) the rights and obligations of some or all parties to a funds transfer any part of which is carried out by means of the system.<sup>66</sup>

Unlike the CHIPS Participant Agreement which is a bi-lateral contract between PayCo and each participant, subject to certain conditions, funds transfer system rules under Article 4- A can  affect another party to the funds transfer that does not consent to the rules.<sup>67</sup> Such rules may also be effective between participants even if they conflict with the Article 4-A unless the article expressly prohibits such conflict.

CHIPS Rule 3 selects New York law as the applicable law to funds transfers involving a CHIPS payment message.  The New York U.C.C. provides that this choice of law through fundstransfer system rule is effective “whether or not that law bears a reasonable relation to the matter in issue.”<sup>68</sup> Thus, CHIPS payment messages are governed by Article 4-A.

New York U.C.C. Article 4-A treats each branch or separate office of a bank as a separate bank for purposes of funds transfers.<sup>69</sup> Each CHIPS participant must be a U.S. depository institution, a U.S. branch or agency of a foreign bank, or a foreign bank with an office in the

> 66  N.Y. U.C.C. § 4-A–507(3).

> 67 N.Y. U.C.C. § 4-A–501(2). A funds-transfer system rule may also govern rights and obligations of parties other than participating banks using the system to the extent stated in certain specified sections of Article 4-A. _Id._

> 68 _Id._ New York law does in fact bear a reasonable relation to matters involving CHIPS payment messages because PayCo, which owns and operates the CHIPS service, is headquartered in New York City. The choice of New York law would therefore be effective under a more traditional choiceof-law analysis.

> 69  N.Y. U.C.C. § 4-A–105(1)(b).

<!-- page 26 -->

U.S.<sup>70</sup> A Participant’s telecommunication line that connects to the CHIPS service must terminate at an office of the participant located in the United States.<sup>71</sup> Since all CHIPS payment messages are sent and received by either a U.S. depository institution or a branch or office of foreign bank that is located in the U.S. and treated as a separate bank for fundstransfer purposes, both the sending bank and receiving bank of each CHIPS payment message are banks in the United States for purposes of the funds transfer.

Even where a participant sends a CHIPS payment message in execution of a payment order received from a foreign bank, U.S. law would generally apply to that payment order as well as to the CHIPS payment message because the receiving bank (i.e., the CHIPS sending participant) is located in the United States.<sup>72</sup> Article 4-A provides that parties to a funds transfer may choose the applicable law by agreement regardless of whether the funds transfer bears a reasonable relationship to the jurisdiction selected<sup>73</sup> and a funds-transfer system may select in its rules a law to govern the rights and obligations of some or all parties to a funds transfer<sup>74</sup> . The CHIPS service selected the law of New York to govern.<sup>75</sup> Even in the absence of an enforceable agreement as to governing law, the rights and obligations between a sender and a receiving bank are governed by the law of the jurisdiction in which the receiving bank is located and the rights and obligations between the beneficiary’s bank and the beneficiary are governed by the law of the jurisdiction in which the beneficiary’s bank is located.<sup>76</sup> Accordingly, although foreign laws may be applicable to originators, beneficiaries, or other parties to a funds transfer involving a CHIPS payment message, they are not relevant to any issues regarding the rights or obligations of any CHIPS participant with respect to a CHIPS payment message and specifically do not affect the finality of CHIPS payments.

> 70  CHIPS Rule 19.

> 71  CHIPS Rule 6.

> 72 _See_ § 4-A–507

> 73 § 4-A–507(b).

> 74 § 4-A–507(c).

> 75 CHIPS Rule 3.

> 76 § 4-A–507(a).

<!-- page 27 -->

_<u>Figure 3</u>_ <u>. Example of a Funds Transfer Through the CHIPS Service</u>

### **_The Law Governing Consumer Wire Transfers_**

In March 2012, the CHIPS Rules were revised to address an issue created by section 1073 of the Dodd-Frank Act, which would have made certain CHIPS messages no longer subject to Article 4-A of the New York U.C.C. Section 1073 added new section 919 to the Electronic Fund Transfer Act (“EFTA”)<sup>77</sup> extending EFTA’s coverage to any “remittance transfer,” which it defined as an electronic transfer of funds initiated by a consumer in the United States to any person located in a foreign country. At the time that section 1073 was enacted but prior to the effective date of the regulation implementing it, section 4-A–108 of the New York U.C.C. provided that Article 4-A did not apply to a funds transfer “any part of which is governed by the Electronic Fund Transfer Act of 1978 . . . as amended from time to time.” However, at that time the Electronic Fund Transfer Act excluded from its coverage any electronic fund transfer carried out over a wire transfer system including the CHIPS service. When section 1073 made funds transfers that were also remittance transfers subject to EFTA, such transfers became excluded from coverage by Article 4-A by virtue of section 4-A– 108.

Subsequent actions by PayCo and the State of New York have eliminated any such uncertainty. In March 2012, CHIPS Rule 3 was amended; it now reads in part as follows:

(a)   The rights and obligations of a Participant as Sending or Receiving Participant to a Payment Message shall be governed by these Rules and by the laws of the State of New York, including Article 4-A of the New York Uniform Commercial Code, regardless of whether the payment message is

<!-- page 28 -->

part of a funds transfer that is a remittance transfer governed by section 919 of the Electronic Fund Transfer Act, 15 U.S.C. § 1693o-1.

(b)   The rights and obligations of all other parties to a funds transfer of which a Payment Message is a part, shall be governed, to the greatest extent permitted by law, by these Rules and the law of the State of New York, including Article 4-A of the New York Uniform Commercial Code. In the case of a funds transfer that is a remittance transfer that is governed by section 919 of the Electronic Fund Transfer Act, 15 U.S.C. § 1693o-1, or a successor provision as amended from time to time, shall be governed by New York law, including Article 4A of the Uniform Commercial Code, except in the case of an inconsistency between New York law and the Electronic Fund Transfer Act, in which case the Electronic Fund Transfer Act shall govern.

In addition to changes in the CHIPS Rules, the New York legislature took action to preserve the applicability of Article 4-A to wire transfers that are also remittance transfers to the extent possible. On August 17, 2012, New York enacted an amendment to section 4-A–108 that added two new subdivisions to section 4-A–108:

(2)  This Article shall apply to a funds transfer that is a remittance transfer as defined in the Electronic Fund Transfer Act (15 U.S.C.  Sec. 1693o-1) as amended from time to time unless the remittance transfer is an electronic fund transfer as defined in the Electronic Fund Transfer Act (15 U.S.C. Sec. 1693a) as amended from time to time.

(3)  In a funds transfer to which this Article applies, in the event of an inconsistency between an applicable provision of this Article and an applicable provision of the Electronic Fund Transfer Act, the provision of the Electronic Fund Transfer Act governs to the extent of the inconsistency.<sup>78</sup>

With the 2012 amendments to CHIPS Rule 3 and section 4-A–108, it is clear that Article 4-A continues to apply to all funds transfers that are processed and settled through the CHIPS service.

## **Legal Basis for CHIPS Finality**

A chief benefit of the CHIPS service is that it allows the sending participant’s obligation to the receiving participant to be finally paid at the same time that the payment message is released. Section 4-A–403(2) of the New York U.C.C. provides that, as between members of a funds-transfer system that nets obligations multilaterally among participants (as the

> 78 2012 N.Y. Laws, chap. 399 (Aug. 17, 2012).

<!-- page 29 -->

CHIPS service does), “the receiving bank receives final settlement when settlement is complete in accordance with the rules of the system.”

### Section 4-A–403(2) further provides that:

The obligation of the sender to pay the amount of a payment order transmitted through the funds-transfer system may be satisfied, to the extent permitted by the rules of the system, by setting off and applying against the sender’s obligation the right of the sender to receive payment from the receiving bank of the amount of any other payment order transmitted to the sender by the receiving bank through the funds-transfer system. The aggregate balance of obligations owed by each sender to each receiving bank in the funds-transfer system may be satisfied, to the extent permitted by the rules of the system, by setting off and applying against that balance the aggregate balance of obligations owed to the sender by other members of the system.

Moreover, under section 4-A–403(1)(a), payment of a sender’s obligation to pay a receiving bank “occurs when the receiving bank receives final settlement of the obligation . . . through a funds-transfer system.”

Under the CHIPS finality arrangement, payment messages are released either individually or in batches. If a payment message is released individually, under the CHIPS Rules it is simultaneously settled and the sending participant’s obligation is paid by decreasing the position of the sending participant on the CHIPS ledger and increasing the position of the receiving participant on the CHIPS ledger in the amount of the payment message. These increases and decreases to the ledger positions of the sending and receiving participants are transfers of value and constitute final settlement under the CHIPS Rules and therefore under section 4-A–403(1)(a) of the New York U.C.C.

If payment messages are released in a batch, each payment message is settled by netting the sending and receiving participants’ obligations to one another (bilateral netting), and, if more than two participants have payment messages in the batch, by also netting the multilateral net balances of all participants in the same batch. Each participant’s balance that results from the netting (whether it is a bilateral net balance or a multilateral net balance) is simultaneously settled by increasing or decreasing the ledger positions of the participants that have payment messages in the batch in the net amounts of the payment messages in the batch. When this is done, settlement of those payment messages is complete in accordance with CHIPS Rule 13. This netting and adjustment of prefunded positions also results in the transfer of value and constitutes final settlement and payment under sections 4-A–403(2) and 4-A–403(1)(a) of the New York U.C.C.

<!-- page 30 -->

If the CHIPS receiving participant is the beneficiary or the beneficiary’s bank of the funds transfer, then the entire funds transfer, not just the CHIPS payment message, is also final upon release of the payment message to the receiving participant. Under section 4-A–406(1) of the New York U.C.C., the originator of a funds transfer has paid the beneficiary at the time a payment order for the benefit of the beneficiary is accepted by the beneficiary’s bank, and, under section 4-A–209(2)(b), the beneficiary’s bank accepts the payment order when it receives payment of the entire amount of the sender’s payment order. Since the receiving participant receives payment for a payment order at the time the CHIPS payment message with that payment order is released, the CHIPS payment is finally settled and the receiving participant (i.e., the beneficiary’s bank) has received payment for purposes of section 4-A– 209(2)(b), payment by the originator to the beneficiary has been completed,<sup>79</sup> and the originator’s obligation to pay the beneficiary has been legally discharged.<sup>80</sup>

If the receiving participant is not the beneficiary or the beneficiary’s bank (i.e., if it is an intermediary bank that must send a payment order to another bank in order for the funds transfer to be completed), then the funds transfer will not be completed until the beneficiary’s bank has accepted a payment order for the benefit of the beneficiary.<sup>81</sup> In these situations, the completion of the funds transfer would depend on the actions of a bank other than the CHIPS receiving participant. If a subsequent intermediary bank or the beneficiary’s bank fails to accept a payment order (e.g., it rejects the payment order or is unable to accept it because of legal prohibition or because it or an intermediary bank has failed), then the CHIPS receiving participant may be required to refund to the CHIPS sending participant the amount of the payment message it received through the CHIPS service.<sup>82</sup> This fact does not, however, affect the finality of the original CHIPS payment message; the refund obligation is a separate legal obligation and would be accomplished not through the reversal of the original CHIPS payment message but by the receiving participant sending a new CHIPS payment message in the amount of the incomplete funds transfer to the sending participant of the original payment message for the benefit of the originator of the original funds transfer.<sup>83</sup>

> 79 N.Y. U.C.C. § 4-A–406(1).

> 80 N.Y. U.C.C. § 4-A–406(2).

> 81 N.Y. U.C.C. § 4-A–104(1).

> 82 N.Y. U.C.C. § 4-A–402(3)–(5). This is true of any payment order that is part of an incomplete funds transfer, including a payment order sent through a real-time gross-settlement system like Fedwire Funds Service.

83 The refund could theoretically be effected through other means, such as a book transfer or a Fedwire payment order, but this would be unlikely because making the refund through a different funds-transfer system would be confusing to the participant that sent the original payment message. The CHIPS service facilitates the tracking of returned payments message by mandating specific identifiers for payments messages that return payments. _See_ CHIPS Admin. P. No. 3.

<!-- page 31 -->

- **1.3 An FMI should be able to articulate the legal basis for its activities to relevant authorities, participants, and, where relevant, participants’ customers, in a clear and understandable way.**

PayCo is established as a limited liability company under Delaware law. Pursuant to the limited liability company agreement establishing PayCo (“LLC Agreement”), PayCo may engage in any lawful business activity so long as it is an activity that may be performed directly or indirectly by a national bank or a member bank of the Federal Reserve System. Processing and settling payments, the activities involved in the operation of the CHIPS service, are activities that national banks and state member banks are permitted to carry out.<sup>84</sup>

- **1.4 An FMI should have rules, procedures, and contracts that are enforceable in all relevant jurisdictions. There should be a high degree of certainty that actions taken by the FMI under such rules and procedures will not be voided, reversed, or subject to stays.**

Each CHIPS participant is required to execute a CHIPS Participant Agreement under which it agrees to be bound by the CHIPS Rules. The CHIPS Participant Agreement also contains a representation that the agreement is legally valid and binding on the participant and enforceable according to its terms. This provision must be supported by a legal opinion to that effect, which provides the assurance that the CHIPS Rules are legally binding on all participants.

U.S. depository institutions and U.S. branches and agencies of foreign banks are subject to the resolution provisions of applicable federal, state, or territorial banking laws.  U.S. resolution  law does not include a zero-hour rule like some jurisdictions<sup>85</sup> and so would not void a settled funds transfer over the CHIPS system due to an insolvent participant. While under U.S. law a court could find a completed payment to be void after the fact as a fraudulent transfer, unlawful preference or due to inequitable conduct, such determinations, would be unrelated to the finality of a funds transfer made through the CHIPS service or of settlement for payment orders related to that funds transfer.

The finality of CHIPS payment messages that are released in bilateral or multilateral batches, is further supported by sections 403 and 404 of FDICIA. The provisions of FDICIA expressly

> 84 As a practical matter, PayCo must also ensure that its activities are permitted for certain state licensed non-member banks as a condition of their investment in PayCo.

> 85 A zero-hour rule is a provision in the insolvency law of a jurisdiction whereby transactions and contractual actions conducted by an insolvent institution after a set time on the date the institution is declared insolvent are automatically rendered ineffective by operation of law.

<!-- page 32 -->

apply notwithstanding that a financial institution is a failed financial institution.  Section 403(a) provides that:

Notwithstanding any other provision of State or Federal law . . . , the covered contractual payment obligations and the covered contractual payment entitlements between any two financial institutions shall be . . . netted in accordance with, and subject to the conditions of, the terms of any applicable netting contract.<sup>86</sup>

Similarly, section 404(a) provides that:

Notwithstanding any other provision of State or Federal law . . . , the covered contractual payment obligations and covered contractual payment entitlements of a member of a clearing organization to and from all other members of a clearing organization shall be . . . netted in accordance with and subject to the conditions of any applicable netting contract.<sup>87</sup>

The provisions of FDICIA ensure that the netting mechanism used to settle CHIPS payments is respected even  when a depository institution is insolvent.

### **1.5 An FMI conducting business in multiple jurisdictions should identify and mitigate the risks arising from any potential conflict of laws across jurisdictions.**

PayCo only operates in the United States.

> 86 12 U.S.C. § 4403(a). A “covered contractual payment obligation” and a “covered contractual payment entitlement” are, respectively, a financial institution’s obligation to make or its right to receive payment under a netting contract, including the rules of a clearing organization. 12 U.S.C. § 4402(4), (5), and (14).  PayCo is a clearing organization as the term is defined in § 4402(2).

> 87 12 U.S.C. § 4404(a).

<!-- page 33 -->

# **Standard II: Governance**

The designated FMU has governance arrangements that (i) are clear, transparent, and documented; (ii) promote the safety and efficiency of the designated FMU; (iii) support the stability of the broader financial system, other relevant public interest considerations, and the legitimate interests of relevant stakeholders, including the designated FMU’s owners, participants, and participants’ customers.<sup>88</sup>

The CHIPS service observes Standard II.

As noted in its LLC Agreement, PayCo operates payment systems, including the CHIPS service, to facilitate the exchange, clearance, and settlement of payments among participants and thereby promote bank safety and soundness and greater efficiency and convenience for financial institution customers. This objective is reflected on the PayCo public website where PayCo states that it is focused on safety, security, reliability, and efficiency of bank-owned payment systems and has a long history of operational resilience, having maintained operations  through  financial crises and natural and manmade disasters. To help ensure this objective is achieved, all staff have annual performance goals that include actions that are aligned with PayCo’s focus on payment system delivery, protection, innovation, and collaboration to the benefit of its people, its clients, and the industry. Staff also have annual risk culture goals.

In addition, the Managing Board charter directs the board, when considering PayCo as a DFMU in its operation of the CHIPS service, to consider and take actions in support of the stability of the broader financial system and other relevant public-interest considerations, such as fostering fair and efficient markets and furthering the legitimate interests of relevant stakeholders, including PayCo members, CHIPS participants, and their respective customers. This same direction is included in the charters for the Enterprise Risk Committee of the Managing Board and the CHIPS Business Committee. The CHIPS Business Committee charter also makes clear that its members are expected to provide leadership and support for industry initiatives to help ensure the continued safety and soundness of the payment system and to help ensure that the CHIPS service meets the future needs of the marketplace.

<!-- page 34 -->

### **2.1 The DFMU’s governance arrangements are designed to ensure lines of responsibility and accountability are clear and direct.**<sup>**89**</sup>

The principal governance arrangements for the CHIPS service that establish clear and direct lines of responsibility and accountability are documented in PayCo’s LLC Agreement, the bylaws that form part of the LLC Agreement (“Bylaws”), the charters of the PayCo Managing Board, Enterprise Risk Committee, and CHIPS Business Committee, and internal policies and procedures. The LLC Agreement provides that the Supervisory Board has overall responsibility for the business and affairs of PayCo, while the Managing Board, which reports to the Supervisory Board, is responsible for oversight of PayCo’s business and financial performance and for establishing PayCo’s strategic agenda. The LLC Agreement also makes clear that certain actions, such as establishing a new payment system, require the approval of a supermajority of one of the two boards. The Bylaws set forth criteria for individuals to serve on each board to help ensure they have sufficient stature and authority within their institutions to perform their governance duties effectively. The Bylaws also outline the responsibilities of various committees of the boards. In addition to these core organizational documents, charters provide more detail on roles and responsibilities for the Managing Board and its committees. The Managing Board’s charter is approved by the Supervisory Board, while charters of Managing Board committees are approved by the Managing Board.

In addition to providing these foundational documents to our owners and their direct participation in governance, the governance arrangements are disclosed to owners, relevant authorities, participants, and, at a more general level, the public, through the posting of this disclosure framework on PayCo’s public website.

- **2.2 The DFMU’s governance arrangements are designed to ensure the roles and responsibilities of the board of directors and senior management are clearly specified.**<sup>**90**</sup>

### **_Supervisory Board and Managing Board_**

As noted previously, PayCo has two boards of directors. Management of PayCo is by or under the direction of the Supervisory Board, which is the manager of PayCo within the meaning of section 18-101 of the Delaware LLC Act.

Each Class A member is entitled to appoint one representative to the Supervisory Board and one representative to the Managing Board, while the four Class AA members may collectively appoint one representative to the Managing Board. The Association, as organizing member, is not entitled to appoint representatives to either board. The Bylaws specify that each Class

> 89 12 C.F.R. § 234.3(a)(2)(iv)(A).

> 90 12 C.F.R. § 234.3(a)(2)(iv)(B).

<!-- page 35 -->

A member shall be represented on the Supervisory Board by its chief executive officer (“CEO”), though a Class A member may substitute an equivalent officer of its top-tier holding company or for those members not organized in the U.S. an equivalent officer of its division or similar business unit responsible for its U.S. operations.<sup>91</sup> Managing Board representatives must be senior executive officers of Class A or AA members (or of one of their affiliates) who have sufficient knowledge, authority, and influence to represent the multiple lines of business of the appointing members and who are able to make decisions and commitments on behalf of the members.<sup>92</sup>

Under the LLC Agreement, the Supervisory Board has responsibility for managing, or providing direction with respect to, PayCo’s business and affairs. The Managing Board reports to the Supervisory Board and has responsibility for oversight of PayCo’s business and financial performance and for establishing its strategic agenda. Specifically, in addition to other authorities specified in the LLC Agreement, the Managing Board has the authority under the Bylaws to (i) review and approve annual plans and operating budgets for PayCo; (ii) review and approve investment in new business initiatives; (iii) review and assess PayCo performance; (iv) review and assess the resources, plans, and monitoring efforts of PayCo’s audit and risk management departments; (v) review examination reports and monitor PayCo’s responses to such reports; (vi) establish charters for and appoint members to committees that it forms; (vii) oversee PayCo’s compensation plan and administration of that plan (apart of compensation relating to PayCo’s CEO, which is the responsibility of the Supervisory Board); and (viii) upon request, advise the Supervisory Board as to the performance of PayCo’s CEO relative to PayCo matters, and make recommendations to the Supervisory Board regarding: (1) dissolution, (2) admission of new Members, and (3) revisions to compensation plans.<sup>93</sup>

### **_Board Committees_**

### **CHIPS Business Committee**

The Managing Board has the authority to appoint a business committee for each of PayCo’s payment systems or lines of business.<sup>94</sup> Each Class A and Class AA member that participates in a payment system or business line may appoint a senior officer with expertise in that payment system or business line to the business committee for that payment system or business line.<sup>95</sup> In addition, upon the recommendation of a business committee, PayCo’s CEO may appoint additional members to that committee to provide institutions that are not

> 91 Bylaws § 1.1.

> 92 Bylaws §§ 2.2–2.3.

> 93 Bylaws § 2.1.

> 94 Bylaws § 3.11.

> 95 Id.

<!-- page 36 -->

members of PayCo or not yet participants in the payment system or business line a nonvoting seat on the committee.

One of the business committees the Managing Board has established is the CHIPS Business Committee. The CHIPS Business Committee is responsible for helping ensure the continuing success and vitality of the CHIPS service through strategic leadership, prudent risk management, high-quality, efficient operations, and customer support.<sup>96</sup> The CHIPS Business Committee serves in an advisory capacity to PayCo’s officers, except to the extent the Managing Board has delegated authority to it, such as with respect to establishing, amending, repealing, or restating the CHIPS Rules.<sup>97</sup> As stated in the CHIPS Business Committee charter, the CHIPS Business Committee has the following responsibilities:

- Providing input and guidance on strategy for the CHIPS service, taking into account the broader financial system and other relevant public-interest considerations, such as fostering fair and efficient markets and furthering the legitimate interests of relevant stakeholders, including PayCo members, CHIPS participants, and their respective customers;

- Reviewing PayCo’s cyber resiliency strategy with respect to the CHIPS service;

- Reviewing, with respect to the liquidity risk analysis for the CHIPS service, the methodology used, the scenarios selected, the frequency of simulations, and the forums for sharing results;

- Advising PayCo management regarding CHIPS-related service levels and business initiatives, including new products, expansion of services, acquisitions, and agreements with other payment companies, to help ensure that PayCo continues to provide value and meets the future needs of CHIPS participants;

- Providing leadership and support for industry initiatives to help ensure the continued safety and soundness of the payment system;

- Providing leadership and support for industry groups and initiatives that increase the volume of core products and that help ensure the CHIPS service meets the future needs of the marketplace;

- Reviewing operational performance of the CHIPS service, including business continuity;

- Providing PayCo’s CEO with recommendations concerning the addition of nonvoting representatives to the business committee; and

- Establishing, amending, repealing, or restating any of the CHIPS Rules.<sup>98</sup>

> 96 CHIPS Business Committee Charter (approved by Managing Board Nov. 1, 2023).

> 97 _Id._

> 98 _Id._ at 2.

<!-- page 37 -->

Membership of the CHIPS Business Committee consists of senior-level financial institution officers with extensive subject matter expertise in wire transfers and related lines of payment services from Class A and AA members that use the CHIPS service; one or more nonvoting representatives from other financial institutions appointed for one-year terms by PayCo’s CEO based on the recommendation from the CHIPS Business Committee, if any; and a board champion.<sup>99</sup> The board champion is a member of the Managing Board and maintains communication between the Managing Board and the CHIPS Business Committee.<sup>100</sup> While the board champion does not manage the committee or vote on committee matters, the board champion works closely with the committee chair to ensure the directives of the Managing Board are carried out and that the activities of the committee are communicated to and understood by the Managing Board.<sup>101</sup>

### **Other Committees**

In addition to the CHIPS Business Committee, the Managing Board has established other committees that play an important role in the governance of PayCo.

### <u>Executive Committee</u>

Under the Bylaws, the Managing Board’s Executive Committee is responsible for handling all PayCo matters falling under the authority of the Managing Board that occur between meetings of the Managing Board and for handling other matters at the Managing Board’s discretion except for actions that require a supermajority vote of the Managing Board. The Executive Committee consists of the chair of the Managing Board (who chairs the Executive Committee), the vice chair of the Managing Board, and the immediate past chair of the Managing Board (if that person is still a member of the Managing Board), and such other Managing Board members as the chair of the Managing Board may appoint. The Executive Committee reviews and approves PayCo’s succession plan at least once a year upon recommendation from the Managing Board’s Compensation Committee. The Executive Committee also has certain responsibilities relating to the self-assessment of the Managing Board and its committees, including advising PayCo staff on how to prepare and conduct the assessment surveys previously described and working with PayCo staff and the Managing Board to address weaknesses identified through those assessments. The Executive Committee, as noted above, also reviews the performance of individual members of the Managing Board and its committees against PayCo’s expectations for such members. Other responsibilities of the Executive Committee set forth in its charter include:

- Advising and assisting PayCo management in the development of strategic plans and long-term business objectives for PayCo and providing guidance to the Managing Board regarding the same;

> 99 _Id._ at 1.

> 100 Id.

> 101 Id.

<!-- page 38 -->

- Advising PayCo management regarding significant joint ventures, mergers, acquisitions, divestures, and other similar transactions; and

- Providing enhanced oversight of RTP business strategy and operations.

As discussed in more detail in the conflicts-of-interest section above, the Executive Committee also plays an important governance role under PayCo’s conflict0of-interest policy.

### <u>Audit Committee</u>

Pursuant to the Bylaws, the Audit Committee is responsible for assisting the Supervisory Board and the Managing Board in fulfilling their oversight responsibilities by reviewing PayCo’s financial statements, third-party information technology and other reviews of PayCo that will be provided to Class A and AA members and others, the system of internal controls that PayCo management has established, the qualifications and independence of PayCo’s external auditor, and PayCo’s internal audit function. The Managing Board appoints the members of the Audit Committee, which consists of at least five senior representatives from the audit departments of PayCo Class A members, all of whom must be independent of PayCo management, and a board champion.

### <u>Enterprise Risk Committee</u>

In accordance with the Bylaws and its charter, the Enterprise Risk Committee (“ERC”) is responsible for exercising risk management oversight, including overseeing the responsibilities of PayCo’s chief risk officer, PayCo’s Executive Risk Management Committee (“ERMC”), and other PayCo risk management activities (except to the extent the Managing Board has assigned such responsibilities to another of its committees). This oversight includes ensuring that PayCo’s Risk Office has sufficient independence, authority, and resources to carry out its responsibilities. The ERC also provides oversight of risk management issues relating to the responsibilities of PayCo’s chief information officer and PayCo’s technology and operations activities (also except to the extent the Managing Board has assigned such responsibilities to another of its committees). This oversight includes the provision of advice, counsel, and recommendations on key risk management policies and practices pertaining to PayCo. The ERC’s oversight responsibilities extend to material risks of any nature, including key risks specified in PayCo’s risk appetite statements (“RAS”). The ERC also assists the Managing Board in setting PayCo’s residual risk appetite and risk tolerance and provides proper oversight of functions related to enterprise risk management,

<!-- page 39 -->

information security, technology, operations, systemic and liquidity risk management, model risk management, risk assurance, and vendor risk management.

The ERC consists of at least seven senior-level financial institution officers with subjectmatter expertise in enterprise risk management, information security, technology, or payment operations, as well as a board champion.

### <u>Finance Committee</u>

In accordance with the Bylaws and its charter, the Finance Committee is responsible for reviewing PayCo’s financial affairs and for recommending to the Managing Board financial policies and courses of action that will effectively accommodate PayCo’s goals and operating strategies while ensuring PayCo maintains a sound financial condition. In particular, the Finance Committee responsibilities include (i) reviewing and assessing PayCo’s annual budget and financing plans, as well as interim changes, and making recommendations to the Managing Board regarding the same; (ii) reviewing the financial implications of PayCo’s strategic plans and long-term business objectives and making recommendations to the Managing Board regarding the same; (iii) reviewing PayCo’s financial performance quarterly and annually for reasonableness to budget and prior periods; (iv) reviewing the financial implications of proposed mergers, acquisitions, new ventures, divestitures, or other material financial matters and making recommendations to the Managing Board regarding the same; (v) reviewing PayCo’s capital adequacy annually; (vi) on an as-needed basis, reviewing and recommending for approval by the Managing Board the RWD Plan; and (vii) on an as-needed basis, reviewing and recommending for approval by the Managing Board plans for raising additional equity if PayCo’s equity should fall below amounts required by law (“Equity Plan”). The Finance Committee consists of at least five officers of Class A or AA members (or their affiliates) with suitable knowledge in matters pertaining to corporate finance, who are appointed by PayCo’s CEO after seeking nominations from members of the Managing Board, and a board champion.

### <u>Investment Committee</u>

In accordance with the Bylaws and its charter, the Investment Committee is responsible for overseeing the management of the investment of PayCo assets and of assets of PayCo benefit plans.  These responsibilities include establishing and updating investment policies that define objectives, asset allocation strategies, classes of permitted investments, and performance benchmarks for investment assets; appointing, removing, or replacing investment managers, custodians, or other investment professionals; reviewing periodic reports on the performance of invested assets compared to appropriate benchmarks; and monitoring investment manager compliance with investment policies. The Investment Committee consists of (i) PayCo’s CEO, (ii) PayCo’s general counsel, (iii) at least two other PayCo officers appointed by PayCo’s CEO, and (iv) at least three officers from Class A or AA members (or their affiliates) with responsibility for investment management at those

<!-- page 40 -->

members (or affiliates) , who are appointed by PayCo’s CEO after seeking nominations from members of the Supervisory Board. Committee members also constitute the Association’s investment committee, which is responsible for overseeing the Association’s investment assets.

### <u>Compensation Committee</u>

In accordance with the Bylaws and its charter, the Managing Board's Compensation Committee reviews and recommends to the Managing Board all general matters of PayCo compensation policy and metrics and reviews, assesses, and makes recommendations to the Managing Board’s Executive Committee regarding PayCo’s succession plan. The Compensation Committee consists of the chair of the Managing Board (who chairs the Compensation Committee), the chair of the Association’s managing board of directors, and at least two other members of the Managing Board who are appointed by the chair of the Managing Board.

In addition to the committees above, the Managing Board has three other business committees for PayCo’s other principal payment systems besides the CHIPS service. Each such business committee is responsible for helping to ensure the continuing success and vitality of the particular payment system through strategic leadership, prudent risk management, high-quality, efficient operations, and customer support.  These business committees are the RTP Business Committee, EPN Business Committee, and SVPCO Business Committee. The Managing Board has also established the ECCHO Business Committee, which has responsibility for helping to ensure the continuing success and vitality of the ECCHO business line through appropriate rules development and maintenance, highquality education, relevant advocacy, and ECCHO member support, in addition to strategic leadership for check image exchange. Like the CHIPS Business Committee, each of these four business committees serves in an advisory capacity to PayCo’s officers, except to the extent the Managing Board had delegated authority to it, such as in connection with rules for the respective payment system or business line.

### **2.3 The DFMU’s governance arrangements are designed to ensure the board of directors consists of  suitable individuals having  appropriate  to fulfill its multiple roles.**<sup>**102**</sup>

PayCo has governance arrangements that ensure its boards of directors consist of suitable individuals with appropriate skills to fulfill the boards’ multiple roles.  As described above, the Supervisory Board consists of the CEOs of the Class A members of PayCo. These CEOs bring extensive leadership experience and strategic oversight skills.

> 102 12 C.F.R. § 234.3(a)(2)(iv)(C).

<!-- page 41 -->

The Managing Board consists of senior executives of PayCo members who have sufficient knowledge, authority, and influence to represent the members’ multiple lines of business. Given these prerequisites, these executives are well suited to performing effective oversight of PayCo’s business and financial performance and to establishing PayCo’s strategic agenda.

Furthermore, PayCo has put in place measures, such as the annual self-assessments, discussed below, Managing Board and committee members conduct of the effectiveness of those bodies and the Executive Committee’s review of individual Managing Board member performance and committee member engagement, that help ensure suitable individuals serve on those bodies.

- **2.4 The DFMU’s governance arrangements are designed to ensure the board of directors includes a majority of individuals who are not executives, officers, or employees of the designated financial market utility or an affiliate of the designated financial market utility.**<sup>**103**</sup>

None of PayCo’s board members are executives, officers, or employees of PayCo or an affiliate of PayCo. As discussed above, PayCo board members are executives from its members.

- **2.5 The DFMU’s governance arrangements are designed to ensure the board of directors establishes policies and procedures to identify, address, and manage potential conflicts of interest of board members and to review its performance and the performance of individual board members on a regular basis.**<sup>**104**</sup>

The LLC Agreement includes provisions that address conflicts of interest of PayCo’s members (i.e., owner banks) and of members of the Supervisory Board, Managing Board, and various committee members. In addition, PayCo maintains a conflict-of-interest policy directed to representatives of financial institutions who serve on the Managing Board and all committees of the Managing Board. The purpose of the policy is to provide guidance to those representatives concerning their responsibility to address potential conflicts of interest arising from their personal or business interests, the interests of the financial institutions they represent, and PayCo’s interests. The conflict-of-interest policy is approved by the Managing Board.

The policy requires each such representative to identify actual or potential conflicts of interest in relation to discussions or decisions of the board or committee on which they

> 103 12 C.F.R. § 234.3(a)(2)(iv)(D).

> 104 12 C.F.R. § 234.3(a)(2)(iv)(E).

<!-- page 42 -->

serve. The policy outlines procedures for representatives to recuse themselves from decisions or discussions in which they have a conflict of interest, to disclose their conflict to the board or committee on which they serve, or to take further action to address the conflict. In addition, members of the Managing Board and of each business committee must complete a conflict-of-interest disclosure form annually. The Executive Committee of the Managing Board reviews disclosed conflicts and may require Managing Board or business committee members to disclose such conflicts to the board or committee on which they serve or to recuse themselves from any discussions or decisions relating to the disclosed matters.

In accordance with its charter, members of the Managing Board conduct an annual selfassessment of the Managing Board’s primary governance functions, planning and evaluation functions, management and counsel, director education, structure and operations, and committees. The self-assessment also obtains feedback on Board members’ skills, experience, and diversity of background, knowledge, expertise, and positions within member institutions to meet PayCo’s needs. The aggregate results of these self-assessments are shared with the Managing Board.<sup>105</sup> The Managing Board’s Executive Committee is charged, under its charter, with working with PayCo staff and the Managing Board to address any weaknesses identified through the assessments. In addition, once a year, also in accordance with its charter, the Executive Committee assesses the performance of individual members of the Managing Board and Managing Board committees against PayCo’s expectations for such members.

- **2.6 The DFMU’s governance arrangements are designed to ensure the board of directors establishes a clear, documented risk-management framework that includes the DFMU’s risk-tolerance policy, assigns responsibilities and accountability for risk decisions, and addresses decision making in crises and emergencies.**<sup>**106**</sup>

### **_Risk Management Framework_**

Working with PayCo’s senior management, the Managing Board has established a clear, documented Enterprise Risk Management Framework and has subsequently delegated authority to the ERC to review and approve on an annual basis. The Enterprise Risk Management Framework sets out four pillars to ensure fully functioning and effective risk management practices for PayCo: governance; information, methodology, and systems; identification and assessment; and resolution.  The framework describes the three-lines-of-

> 105 Members of Managing Board committees conduct similar assessments of the bodies on which they sit. Those results are aggregated and shared with both the committees in question and the Managing Board, and PayCo management draws up plans to address any weaknesses identified through them.

> 106 12 C.F.R. § 234.3(a)(2)(iv)(F).

<!-- page 43 -->

defense approach to risk management that PayCo uses to oversee and manage risk across the enterprise.

The RAS articulate the types and level of risks PayCo is willing to accept in the pursuit of its ongoing operational, strategic, and financial needs while staying consistent with its core values and culture of managing risk. Once the ERMC and ERC have reviewed and approved the RAS, they are presented to the Managing Board for final review and approval on an annual basis.

Pursuant to PayCo’s Risk Policy, the Chief Risk Officer is responsible for ensuring that:

- (1) The Enterprise Risk Management Framework effectively defines the organizational structure and operational processes that are used to support risk management activities for PayCo, including development and maintenance of the Enterprise Risk Management Framework and RAS, and defines appropriate risk management activities used by PayCo for risk identification, assessment, mitigation, monitoring, and reporting.

- (2) The risk governance structure incorporates PayCo’s three-lines-of-defense model and aligns with relevant industry and regulatory risk management standards where appropriate.

- (3) The RAS specify the type and the amount of risk, including qualitive and quantitative tolerances, that PayCo is willing to accept in meeting its objectives.

- (4) The Enterprise Risk Management Framework and RAS for PayCo is approved at least annually by the ERMC and ERC.

The ERC charter provides that the ERC has the following responsibilities, among others:

- Periodically evaluate and monitor the adequacy and effectiveness of PayCo’s risk governance practices and frameworks to ensure that management appropriately identifies, measures, aggregates, and continually reports material risks to PayCo’s executive management, to the ERC, and ultimately to the Managing Board, as appropriate, and oversee reasonable controls for those risks, as appropriate;

- Receive, review, and analyze periodic risk assessments and reports from the ERMC, senior managers leading the ERM function, the Chief Information Security Officer, the Chief Information Officer, and other PayCo officers as appropriate;

- Review and approve PayCo’s residual risk appetite and related risk tolerance levels (for all material risk types) based upon reporting from the ERMC at least once a year; and

- Review and provide advice to PayCo on its risk assessment process and results, with a particular focus on the most significant risks monitored by the ERMC.

The ERMC charter details the responsibilities of PayCo senior management for overseeing enterprise risk. The ERC in turn is responsible for overseeing the ERMC’s implementation and

<!-- page 44 -->

management of issues relating to PayCo’s conformance with enterprise-level risk management policies, procedures, limits, and tolerances.

### **_Incident Management and Emergencies_**

PayCo maintains an Enterprise Crisis Incident Response Plan (“ECIRP”) to ensure that there is a single response policy that addresses the needs of emergency response operations and recovery management during disasters or emergencies.  The ECIRP provides the high-level framework for how the company would respond to an incident, which groups would be involved in the response, and the responsibilities of those groups in the response.  The ECIRP in turn refers, as appropriate, to (i) the O&T Incident Response Procedure, which is primarily focused on PayCo’s operational response to an incident, (ii) the Information Security Incident Response Procedure, which is primarily focused on PayCo’s information security response to an incident; and (iii) PayCo’s Crisis Management Supplement, which is primarily focused on PayCo senior management and executive-level response to an incident.

Furthermore, the Bylaws provide for the establishment of an emergency board if an emergency arose that disrupted business activities such that not all members of the Managing Board were able to act.<sup>107</sup> This emergency board is empowered to act as the Managing Board until each director is again able to act or a replacement director is appointed. This ensures that critical decisions can still be made swiftly and effectively, even in extreme circumstances.<sup>108</sup>

- **2.7 The DFMU’s governance arrangements are designed to ensure senior management has the appropriate experience, skills, and integrity necessary to discharge operational and risk management responsibilities.**

### **_Management_**

The CHIPS service is managed and supported by employees of PayCo, including product, operations, technology, information security, customer relations, risk management, audit, and legal staff. The Bylaws provide that PayCo’s CEO is to have, subject to the control of the Supervisory Board and Managing Board, general charge and supervision of PayCo’s activities, those duties incident to the office of CEO of a corporation, and such other duties as the supervisory Board or Managing Board assign.<sup>109</sup> The officers and employees of PayCo are under the CEO’s direction and report directly or indirectly to the CEO.<sup>110</sup>

> 107 Bylaws § 2.11.

> 108 The CHIPS Rules also contemplate actions PayCo’s CEO may take under an emergency, such as extending the time to complete final funding, netting, and release; disconnecting a participant from the CHIPS service pending resolution of a problem; or other actions as deemed necessary. _See_ CHIPS Rules 17. 109 Bylaws § 4.3.

> 110 Id.

<!-- page 45 -->

### <u>Executive Team</u>

PayCo’s executive team brings deep expertise and many decades of experience to managing industrial-strength payment systems, developing next-generation payments technology, and engaging with the regulatory, legislative, legal, and law-enforcement communities to contribute to the rulemaking and standard-setting process affecting the banking system. The biographies of the executive team, including the CEO, are available on PayCo’s public website at <u>https://www.theclearinghouse.org/About/leadership-team</u> and reveal the breadth of experience and mix of skills necessary to manage the CHIPS service in a manner consistent with these principles.

The Supervisory Board and Managing Board provide comprehensive oversight of PayCo’s senior management through regular interactions, including at board meetings, and detailed reports on PayCo’s performance. This oversight helps ensure senior management meets high standards of competence and integrity. The Supervisory Board appoints the CEO and assesses the performance of the CEO. In addition, hiring decisions at the executive level are discussed with the Managing Board. To help drive results, the Managing Board uses a scorecard of PayCo’s performance across a range of categories, including operations and risk management, that helps determine short- and longer-term variable pay awards for PayCo employees.

PayCo also has an enterprise-wide code of conduct that is reviewed and approved by the ERMC and ERC. The code applies to all PayCo employees, including senior management. Among other things, it addresses conflicts of interest. It also places an affirmative obligation on each PayCo employee to report (i) suspicions of illegal, fraudulent, or unethical conduct relating to PayCo business or operations; (ii) knowledge of operational issues or concerns involving compliance with internal or third-party controls, information security, operating procedure safeguards, or physical security; or (iii) knowledge of violations of the code of conduct. This helps ensure PayCo employees, including senior management, behave in an ethical manner in the performance of their duties.

PayCo also conducts performance evaluations of every employee at least once a year. These evaluations specifically include evaluation of performance in achieving a risk culture-related goal and of adherence to company values, including integrity.

Finally, other bodies, including the Executive Committee, the ERC, ERMC, and the CHIPS Business Committee, regularly interact with senior management and provide oversight over, and review and challenge of, senior management relating to operational and riskmanagement responsibilities. They also help ensure that PayCo’s risk-management practices as a whole are effective and aligned with PayCo’s risk appetite. The ERC is also charged with reviewing information on the state of PayCo’s risk culture.

<!-- page 46 -->

In addition, PayCo’s company values lay the foundation for the common purpose that employees understand, work towards, and live by with a focus towards people, clients, and industry.  Focus areas include:

- Resiliency: provide a safe, secure, reliable, and trusted infrastructure for our clients

- Risk and Control: proactive identification, measurement, and management of risks across our landscape

- Commercial: expand the impact of all our products and services across both our client base and the economy

- People: ensure an inclusive, respectful, and impactful culture where we invest in our people

- Future of Payments: drive the industry forward and shape its development in a safe, sensible, and innovative manner

_<u>Figure 4</u>_ <u>. PayCo’s Core Values</u>

- **2.8 The DFMU’s governance arrangements are designed to ensure the risk-management function has sufficient authority, resources, and independence from other operations of the designated financial market utility, and has a direct reporting line to and is overseen by a committee of the board of directors.**<sup>**111**</sup>

<!-- page 47 -->

To ensure that PayCo’s risk-management function possesses sufficient authority, resources, and independence from PayCo’s other operations, the Managing Board has charged the ERC with responsibility to:

- Provide a formal assessment to the Managing Board of the performance and capabilities of the Risk Office once a year;

- Ensure that the Risk Office has sufficient independence, authority, and resources to execute its mandate; and

- Review the goals and objectives and associated plans of the various teams of PayCo’s Risk Office.

In addition, the Chief Risk Officer has a direct reporting line to the ERC. As discussed above, the ERC oversees the responsibilities of PayCo’s chief risk officer, the ERMC, and generally other PayCo risk management activities, which ensures that risk management practices are robust and aligned with PayCo’s risk appetite.

In addition, PayCo’s Chief Risk Officer attends all Managing Board meetings and provides regular updates and insights on risk management issues directly to the Managing Board. This direct reporting line to the Managing Board ensures the risk management function can share relevant information with the Managing Board and can participate in strategic decisionmaking processes.

PayCo’s Chief Risk Officer chairs the ERMC, which is an internal oversight body composed of representatives of PayCo’s senior management that reviews and discusses all aspects of enterprise risk and decides relevant issues.

These governance arrangements ensure that the risk management function at PayCo is well equipped to identify, assess, and mitigate risks effectively, as well as to support the stability and resiliency of the CHIPS service.

- **2.9 The DFMU’s governance arrangements are designed to ensure the internal audit function has sufficient authority, resources, and independence from management, and has a direct reporting line to and is overseen by a committee of the board of directors.**<sup>**112**</sup>

PayCo’s governance arrangements ensure its internal audit function possesses sufficient authority, resources, and independence from other operations.  This function maintains its independence from management through a direct reporting line to the Audit Committee, which is independent of PayCo management. The chief auditor also generally attends all Managing Board meetings and provides regular updates on audit activities, findings, and

> 112 12 C.F.R. § 234.3(a)(2)(iv)(I).

<!-- page 48 -->

other relevant matters. This arrangement ensures that the internal audit function remains autonomous and capable of conducting thorough, unbiased reviews of PayCo’s operations and controls.

In addition, the Audit Committee has been charged by the Managing Board with:

- Reviewing and concurring in the appointment, replacement, reassignment, or dismissal of the Chief Auditor by PayCo’s chief executive officer.

- Reviewing and approving the Chief Auditor’s annual compensation.

- Periodically meeting separately, with or without management present, with the Chief Auditor and the external auditor to discuss any matters the Committee, the Chief Auditor, or the external auditor believes should be discussed privately.

The chair of the Audit Committee appears before the Managing Board at least once a year to discuss internal and external audit plans, the results of external audits, and outstanding significant issues, among other things.

- **2.10  The DFMU’s governance arrangements are designed to ensure major decisions of the board of directors are clearly disclosed to relevant stakeholders, including the designated financial market utility's owners, participants, and participants' customers, and, where there is a broad market impact, the public.**<sup>**113**</sup>

PayCo has governance arrangements that ensure major decisions of its boards of directors are clearly disclosed to relevant stakeholders. Major decisions made by the Managing Board and Supervisory Board are known to PayCo’s owners since their representatives serve on those boards. Major decisions involving CHIPS generally require a revision to the CHIPS Rules. PayCo publishes the most recent version of the CHIPS Rules along with an explanation of the revisions made to its public website. This ensures direct, immediate dissemination of information.

PayCo has also established channels for communicating with CHIPS participants through the CHIPS Business Committee for those participants that have representatives sitting on that committee and through designated officers and operational contacts for all participants. This ensures that all participants are aware of major decisions impacting the CHIPS service. Major decisions involving CHIPS would likely require changes to the CHIPS Rules.  PayCo publishes a summary of rule changes when it publishes new versions of the CHIPS Rules.  This would serve as another form of disclosure about major board decisions. PayCo also hosts an annual meeting with all participants to further facilitate participant understanding of CHIPS initiatives. This forum provides an opportunity for direct engagement, discussion, and clarification of any CHIPS aspect.

<!-- page 49 -->

While it is unlikely that a decision by the Managing Board or Supervisory Board would have broad market impact, PayCo is prepared to communicate such decisions to the general public if necessary. This would be achieved through press releases and publication on PayCo’s website.

# **Standard III: Comprehensive Risk Management**

The designated FMU has a sound risk-management framework for comprehensively managing legal, credit, liquidity, operational, general business, custody, investment, and other risks that arise in or are borne by the designated FMU. This framework is subject to periodic review.<sup>114</sup>

The CHIPS service observes Standard III.

- **3.1: The DFMU’s sound risk-management framework includes risk-management policies, procedures and processes that enable the DFMU to identify, measure, monitor, and manage the risks that arise in or are borne by the DFMU, including posed by other entities as a result of interdependencies.**<sup>**115**</sup>

The CHIPS service is responsible for managing a range of risks as a DFMU. These risks include operational, strategic, reputational, legal and regulatory, and systemic and liquidity risks. PayCo employs a sound, enterprise-wide risk-management framework, company risk policy, company risk appetite framework, and risk appetite statements. In addition, PayCo uses associated policies, procedures, systems, metrics, and controls, as the basis for its comprehensive management of these risks with respect to the CHIPS service.

## **Enterprise Risk Management**

The enterprise-wide risk-management framework outlines the key components for enterprise risk identification, assessment, monitoring, and reporting processes necessary for an enterprise view of PayCo’s risk environment. This risk-management framework is applied to the CHIPS service to identify, monitor, and manage risks to the CHIPS service, its participants, and the financial system.

114 12 C.F.R. § 234.3(a)(3).

> 115 12 C.F.R. § 234.3(a)(3)(i).

<!-- page 50 -->

The enterprise-wide risk-management framework has been designed to be effective, sustainable, and compliant with risk management practices that support the achievement of PayCo’s strategic objectives and ongoing management of the enterprise, while at the same time staying within risk appetite. The enterprise-wide risk-management framework is used to inform and guide PayCo in executing its risk management practices, including:

- Governance of risk management, including committee oversight, governance operating model, risk appetite, policies, training, and company-wide risk culture.

- Establishing and maintaining data, systems, and methodologies required for risk management.

- Identifying and determining risk exposures and root causes.

- Determining resolution to risks and associated control deficiencies.

PayCo operates using the three-lines of defense model, which consists of three layers of oversight and management of risk for the CHIPS service. The governance committee structure is integrated with the three-lines of defense model with each line of defense providing performance and risk-related information to various governance bodies.

- The first line of defense (“FLOD”) consists of front-line business functions and corporate support functions which are directly involved in ensuring the reliability and continuous availability of client-facing systems for all PayCo products and services and assists the company in developing and delivering those products and services. These functions directly own the risks that exist in carrying out the processes they manage, including those carried out by third party vendors on PayCo’s behalf, including Federal Reserve Bank services. The FLOD is responsible for establishing appropriate policies, procedures, and structures to govern its operations and for executing controls to ensure that the company operates within its risk appetite. In addition to executing its controls, management within the FLOD has responsibility for awareness of its control environment, including reporting and remediating control deficiencies, and periodic testing of those controls to ensure they are operating effectively.

- The second line of defense (“SLOD”) generally refers to activities performed by the Risk Office (though there may be other functional areas such as Legal and Finance which also perform SLOD functions). The SLOD is responsible for developing and maintaining risk management-related frameworks and tools. It provides expertise, monitoring, assessment, and challenge to the FLOD related to the management of risk, and helps in the achievement of risk management objectives, such as information and technology security, risk assurance, internal control, and compliance with laws, regulations, and acceptable ethical behavior. The SLOD principally is comprised of the functions managed within the Risk Office, including Enterprise Risk Management, Information Security, Systemic and Liquidity Risk

<!-- page 51 -->

Management, Risk Assurance, Regulatory Affairs, Model Risk Management, and Vendor Risk Management, but also may consist of staff from other functional areas such as Legal, Finance, and HR who operate in a second line capacity from time to time. The SLOD is also responsible for providing ongoing guidance and consultation to the FLOD to help them understand, measure, and appropriately act on their risks. It also develops and delivers risk-related training to staff within the FLOD to help strengthen the risk management culture across the organization and to contribute to the development, implementation, and continuous improvement of risk management practices and controls at the process, systems, and entity level.

- The third line of defense (“TLOD”) is carried out by Internal Audit, which is responsible for providing independent, objective, and timely assurance to the Managing Board, the Audit Committee, senior management, and other stakeholders on the design and operating effectiveness of controls that mitigate current and emerging risks. Internal Audit’s goal is to partner effectively with all key stakeholders both internal and external, enhance the control culture at PayCo, and achieve operational efficiency while delivering effective assurance. Internal Audit activities include audit assessments of the organization’s processes and controls, monitoring and reporting on management’s corrective actions to remediate issues identified by audit or regulators, targeted and project reviews, continuous monitoring through data analytics, and determining compliance with policies, procedures, applicable laws, and regulations. Periodic reports are provided to the Audit Committee, the Managing Board, and senior management summarizing the status of the Audit Plan, results of audit activities, and details of any significant issues identified.

Risk appetite is a foundational component of risk governance in the enterprise-wide riskmanagement framework and is fundamental for business decision making and risk management. Risk appetite is articulated through risk appetite statements, which are leveraged for identifying and assessing different sources of enterprise-level risks that may impact PayCo’s ability to meet its commitments and objectives. The RAS inform how the company is to maintain a robust control framework. PayCo, through its RAS, documents and communicates the types and level of risks it is willing to accept in pursuit of its ongoing operational, strategic, and financial needs while staying consistent with its core values and culture of managing risk.

The current PayCo risk appetite statements provide measures of appetite for the following enterprise-level risks tied to PayCo’s objectives:

- **Operational Performance Risk:** The risk of not meeting expectations for the resiliency and reliability of its payment services, so as to not be in accordance with

<!-- page 52 -->

performance expectations or commitments made to customers and other stakeholders.

- **Information & Technology Security Risk** : The risk of the unavailability of critical systems or data, corruption, or lack of integrity of critical data, or undesired or unpermitted usage of sensitive information, due to a breach of information or technology security controls.

- **Strategic Risk:** The risk of failing to define a strategy that provides for and successfully establishes viable payment service solutions which meet with customer and banks’ current and evolving strategic needs.

- **Financial Risk** : The risk (due to insufficient financial resources, including insufficient capital or liquidity) of the following being in jeopardy: effective provision of core payment services/products to customers, growth of product offerings and services in-line with PayCo strategy, effective ongoing business operations, or support of critical PayCo transformation activities and initiatives.

- **Legal and Regulatory Risk:** The risk of (a) criminal or significant civil liability, including liability resulting from non-compliance with law or contractual obligations (including PayCo rules), or (b) not meeting supervisory expectations as applicable as a SIFMU and bank service provider.

- **Systemic and Liquidity Risk:**

   - **Systemic Risk:** The risk of products or services disrupting the payments sector within the broader financial markets such that the ability for sector participants in aggregate to move or access funds effectively is impeded.

   - **Liquidity Risk** : The risk of individual participants being unable, through usage of products and services, to effectively move or access funds in a timely manner, and adequately manage their liquidity.

- **Reputational Risk:** Risk of damage to reputation, or loss of existing or prospective customers or employees due to negative perception of PayCo.

PayCo RAS are maintained by ERM in collaboration with risk category owners and executive management, who have ultimate ownership. The RAS are reviewed at least annually and are assessed for the appropriateness and completeness of qualitative and quantitative appetite criteria, and alignment with corporate strategy and business objectives and commitments.

<!-- page 53 -->

Changes to the RAS must be approved by the Chief Risk Officer and the RAS must be reviewed at least annually and approved by PayCo risk committees and the Managing Board.

### **Monitoring and Reporting**

Pursuant to PayCo’s Enterprise Risk Management Framework,  PayCo identifies and measures risk arising in and borne by the CHIPS service through (i) quarterly reporting of the PayCo risk profile to risk committees and the Managing Board to ensure that enterprise-wide risk exposure across each risk category is monitored and communicated effectively, and that breaches of risk appetite are escalated in a timely manner; (ii) periodic risk and control assessments performed for business processes; (iii) continuous self-reporting by all departments of all newly identified risks; and (iv) a process for identifying and assessing potential changes to the operations, rules, or procedures of the CHIPS service to determine if they are material for purposes of the advance notice requirement in Regulation HH<sup>116</sup> .  Any risks that are determined to be inconsistent with PayCo’s Risk Appetite must be escalated to executive management and risk committees and the Managing Board and other governing bodies as necessary, and remediated or accepted in accordance with PayCo’s Risk Appetite Framework and Issues Management Program. Action plans are defined for management to follow to realign the risk category to the defined risk appetite level. PayCo monitors risk related to the operation of the CHIPS service through continuous tracking and reporting of:

- Qualitative assessments of risk appetite status as related to RAS core risks and both qualitative and quantitative criteria.

- Results of Key Risk Indicators as related to RAS core risks and quantitative criteria for determining risk appetite status.

- Metrics owned by the Enterprise Risk Management team measuring the health of PayCo’s risk culture.

- Summary assessments on specific risk themes that are inherent in PayCo’s enterprise risk profile. Examples include technology risks, key initiative risks, product risks, and emerging risks.

As part of its responsibilities, ERM ensures that enterprise risk reporting is relevant, regular, timely, and that it effectively communicates key risk exposures to internal and external stakeholders. ERM aggregates the results of the risk assessments with risk information from relevant and available sources (e.g., risk assessment results from Information Security Risk Assessments, Business Continuity Risk Assessments, and Vendor Risk Assessments). ERM analyzes the aggregated risk assessment information to identify top enterprise-wide risks facing the organization, assesses these risks against PayCo’s risk appetite, prioritizes these risks, and evaluates recommended mitigation strategies as needed. In addition, ERM maintains procedures to ensure an end-to-end process to ensure identified issues are communicated and remediated. Once identified, ERM monitors and tracks issues in a

<!-- page 54 -->

Governance, Risk, and Compliance tool until closure. This process also includes a periodic report detailing the status of identified issues that is provided to the issue owner, appropriate stakeholders, and executive management.

### **Interdependency Risks Management**

PayCo also identifies, measures, monitors, and manages risk posed by other entities in which PayCo has interdependencies, including FRFS, as the provider of the Fedwire Funds Service. As noted in the discussion of the CHIPS system design and operation, the CHIPS service is dependent on the Fedwire Funds Service for CHIPS participant funding and for withdrawals and final payouts. PayCo’s operations team monitors the Fedwire Funds Service daily. In addition, PayCo has developed operating plans in cooperation with FRFS to manage this dependency in emergency situations.

PayCo also monitors and manages risks posed by other critical vendors where there is a dependency on such entities for CHIPS regular functioning. Interdependencies can also include CHIPS participants from an information security risk, liquidity risk, and operational performance risk perspective. Pursuant to PayCo’s Enterprise Risk Management Framework, Systemic & Liquidity Risk Management program, and Vendor Risk Management program, PayCo identifies and measures risks that arise or are borne by other entities as a result of interdependencies as explained in the discussion of Standard VII (Liquidity Risk) and Standard XVII (Operational Risk).

Policies and procedures play a key role in guiding how PayCo manages risk. PayCo’s Policy on Policy Administration sets out the requirements for policies and defines and identifies policy-related requirements, such as policy issuance, approval and monitoring, as well as roles and responsibilities. Enterprise Policies addressing risk include:

- Access Control Policy

- Antitrust Compliance Policy

- Asset Classification and Management Policy

- Business Continuity Management

- Change Control Policy

- Code of Conduct Policy

- Communications and Operations Management

- Contract Authority Policy

- Incident Management Policy

- Information Security

- Information Systems Acquisition, Development, and Maintenance

- Media Response Policy

- Model Risk Governance Policy

<!-- page 55 -->

- New Products and Business Transactions Policy

- Physical Security and Environmental Policy

- Privacy Policy

- Record Retention Policy

- PayCo Company Risk Policy

- Vendor Risk Management

Procedures supporting each of these policies are developed by the areas responsible under the specific policy for implementing the policy’s requirements.

Information management, development of robust risk assessment and measurement methodologies, and usage of tools to assist with analytics, issues management, assessments, and reporting help ensure the outputs and analysis of risk-related activities are structured, managed, and conveyed in a meaningful manner. To better organize the thinking about risk, the organization leverages a risk taxonomy, which enables it to evaluate risks through a consistent lens. This risk taxonomy facilitates risk analyses and reporting to all concerned stakeholders to help identify PayCo’s risk concentration and enables risks to be aggregated to determine their overall impact to the organization.

The Risk Office supports the Enterprise Risk Management Framework through use of an Enterprise Governance, Risk, and Compliance management (“GRC”) solution. The GRC solution allows the Risk Office to maintain an integrated risk management database and to develop a consolidated view of risk for the organization. The tool also captures risk-related inputs in one system and provides cross-functional visibility and reporting of the enterprise risk management landscape. The GRC solution aids in the capture, monitoring, and reporting of risks to management and helps provide a consolidated view of business risks and issues on a firm-wide and business level perspective.

A useful element of a mature enterprise risk framework is the use of risk analytics tools and techniques to measure, quantify, and predict risk with more reliability. For certain areas of PayCo’s business that are suited for greater quantitative analysis, risk analytics are leveraged to synthesize information from multiple areas, develop more robust scenarios, and utilize dashboard tools to facilitate enhanced risk insights.

- **3.2: The DFMU’s sound risk-management framework includes risk-management policies, procedures and processes that enable the DFMU to identify, measure, monitor, and manage the risks that it poses to other entities, such as other financial market utilities, settlement banks, liquidity providers, or service providers, as a result of interdependencies.**<sup>**117**</sup>

<!-- page 56 -->

PayCo’s risk-management framework includes risk-management policies, procedures and processes that enable it to identify, measure, monitor, and manage the risks that the CHIPS service poses to other entities.  More specifically, PayCo has identified risks that its operation of the CHIPS service could pose to CHIPS participants including information security risk, liquidity risk, credit risk, and operational performance risk. Pursuant to PayCo’s Enterprise Risk Management Framework and Systemic Liquidity Risk Management program, PayCo identifies and measures risk that the CHIPS service poses to its participants as explained in the discussion of Standard IV (Credit Risk), Standard VII (Liquidity Risk), Standard XIII (Participant-Default Rules and Procedures), Standard XV (General Business Risk), and Standard XVII (Operational Risk). There are currently no interdependencies between the CHIPS service and other financial market utilities, settlement banks (other than in their capacity as CHIPS participants), liquidity providers, or service providers.

While FRFS’ Fedwire Funds Service operations is not dependent on the CHIPS service, PayCo recognizes that the CHIPS service is viewed as a possible contingency solution for a segment of the market should the Fedwire Funds Service experience an outage. In that regard, monitoring and managing the resiliency of the CHIPS service is critical to the industry.

- **3.3: The DFMU’s sound risk-management framework includes Integrated plans for the DFMU’s recovery and orderly wind-down that (i) identify the DFMU’s critical operations and services related to payment, clearing, and settlement; (ii) identify scenarios that may potentially prevent it from being able to provide its critical operations and services as a going concern, including uncovered credit losses, uncovered liquidity shortfalls, and general business losses; (iii) identify criteria that would trigger the implementation of the recovery or orderly wind-down plan; (iv) include rules, procedures, policies, and any other tools the DFMU would use in a recovery or orderly wind-down to address certain scenarios; (v) include procedures to ensure timely implementation of the recovery and orderly wind-down plans in certain scenarios; (vi) include procedures for informing the Federal Reserve Board, as soon as practicable, if the DFMU is considering initiating recovery or orderly winddown.**<sup>**118**</sup>

PayCo has completed an integrated recovery and orderly wind-down plan for the CHIPS service in accordance with the requirements of Regulation HH. Specifically, PayCo’s  plans for recovery and orderly wind-down of the CHIPS service:

- Identify CHIPS critical operations and services;

- Identify scenarios that may potentially prevent PayCo from being able to provide CHIPS critical operations and services as a going concern;

<!-- page 57 -->

- Identify criteria that could trigger the implementation of the recovery or orderly winddown plan;

- Include rules, procedures, policies, and other tools PayCo would use in a recovery or orderly wind-down to address the scenarios;

- Include procedures to ensure timely implementation of the recovery and orderly wind-down plans in the scenarios; and

- Include procedures for informing the Federal Reserve Board, as soon as practicable, if PayCo is considering initiating recovery or orderly wind-down.

In the formulation of its recovery and wind down plan PayCo also considers guidance provided by CPMI, IOSCO, and the Financial Stability Board.

As part of its recovery considerations, PayCo has identified the following as essential elements of the CHIPS service:

- Determination and communication of initial prefunding amounts;

- Receipt, verification, and recording of funding (including opening prefunding, intraday supplemental funding and withdrawals, and end-of-day (EOD) final funding);

- Intraday processing of payment instructions, including:

   - Receipt and validation of payment instructions from sending participants;

   - Queuing payment instructions;

   - Running of the CHIPS algorithm to check payment instructions against positive position caps and other thresholds, net payment instructions, and settle payment instructions;

   - Recording of adjusted participant ledger positions;

   - Release of payment instructions to receiving participants;

- Monitoring system performance, including operational performance, liquidity management, and security;

- Determination of EOD final prefunding requirements and generation of reports/instructions to participants;

- Payout of the balance in the central bank account based upon final ledger positions; and

- EOD processes, including generation of final activity reports to participants.

PayCo’s recovery and wind down plans set out options to restore the financial strength and viability of PayCo, as operator of the CHIPS service, should it come under severe stress. Should recovery efforts fail, the plan also describes the process PayCo will take to ensure an orderly wind-down of the CHIPS service. The recovery and wind down plans describe triggers for implementation as well as the procedures PayCo has implemented to help ensure that the plans would be triggered with sufficient time to execute. Finally, the plans describe PayCo’s communication strategy in the event that the plans are triggered. This strategy

<!-- page 58 -->

assigns clear responsibility and accountability for notifying the Board of Governors should the plan be triggered.

Regulation HH requires that the RWD Plan identify scenarios that “may potentially prevent [PayCo] from being able to provide its critical [CHIPS] operations and services as a going concern….”<sup>119</sup> Potential scenarios should consider the various risks to which a designated FMU is exposed, both from idiosyncratic and systemic or market-wide stresses. In PayCo’s case, these include stresses resulting from revenue shortfalls, cost increases (including large, one-time extraordinary costs), realization of investment losses, or operational failures. Such stresses and resulting impacts may be driven by general economic and market trends, reduced volumes due to competition, fewer members (e.g., mergers or failures), reputational concerns, operational events such as a cyber-incident, or strategic business missteps.

Regulation HH also requires a  DFMU’s to review its integrated recovery and wind-down plan the earlier of every two years or following changes to the system or the environment in which the designated FMU operates that would significantly affect the viability or execution of the plan.<sup>120</sup>

To ensure that it continues to comply with this principle, PayCo policies require that on at least an annual basis, the Chief Operating Officer recommends to the ERMC whether a refresh of the recovery and orderly wind down plan is necessary based on an assessment of whether any changes to PayCo or the environment in which it operates materially affect the viability or execution of the plan. The ERMC is responsible for determining whether a refresh of the plan is necessary based on the recommendation of the COO. Regardless of whether the ERMC determines a refresh is needed, PayCo’s policies require that its recovery and wind down plan be refreshed and reviewed by the Managing Board at least every two years.

In addition, one of the simulations SLRM conducts each year is always related to the wind down of the CHIPS service. When communicating the results of the CHIPS wind down simulation, CHIPS participants are reminded that they need to be prepared for the increased liquidity needs that would arise both in the short and long term.

> 119 12 C.F.R. § 234.3(a)(3)(iii)(B).

> 120 12 C.F.R. § 234.3(a)(3)(iii)(G).

<!-- page 59 -->

# **Standard IV: Credit Risk**

The designated FMU effectively measures, monitors, and manages its credit exposures to participants and those arising from its payment, clearing, and settlement processes.<sup>121</sup>

Standard IV is not applicable to the CHIPS service.

PayCo does not have any credit exposure to its participants or as a result of its payment, clearing, and settlement processes. PayCo is not a party to CHIPS payment messages and, thus, has no obligation to pay any CHIPS messages. Additionally, PayCo does not extend credit to its participants or any other parties as a part of its clearing and settlement processes. Furthermore, CHIPS participants do not have credit exposure to other participants from the processing on CHIPS messages because (i) CHIPS payment messages are finally settled immediately upon release, and (ii) messages are not released unless the sending participant has a sufficient position to settle the message.

The CHIPS service maintains separate records of each participant’s combined position (the sum of its current primary position and the current supplemental position). A participant’s combined position on the CHIPS ledger represents a contingent claim against all of the other CHIPS participants to get paid the amount of the ledger position at the close of the CHIPS operating day, if any, exclusively from the balance in the CHIPS Prefunded Balance Account. The CHIPS system design and CHIPS Rules ensure that the aggregate of all positions on the CHIPS ledger is backed dollar-for-dollar by the balance held in the CHIPS Prefunded Balance Account. In addition, under the CHIPS Prefunded Balance Account Agreement, funds in the CHIPS Prefunded Balance Account are held for the joint benefit of all funding participants and the disposition of the funds is subject to the CHIPS Rules. Given the design of the CHIPS system, the CHIPS Rules, and the CHIPS Prefunded Balance Account agreement, there is no credit risk to participants with respect to their final payout amounts (if any) because there is no risk of insufficient funds to cover each participant’s final position at the end of the day. Any potential credit risk to participants  is limited to FRBNY, which holds the CHIPS Prefunded Balance Account. However, this risk is negligible because FRBNY is part of the central bank of the United States.

<!-- page 60 -->

# **Standard V: Collateral**

If it requires collateral to manage its or its participants’ credit exposure, the designated FMU accepts collateral with low credit, liquidity, and market risks and sets and enforces conservative limits, in order to ensure the value of collateral in the event of liquidation and that the collateral can be used in a timely manner.<sup>122</sup>

Standard V is not applicable to the CHIPS service.

The CHIPS service does not use collateral in its operations as there is no credit exposure that need to be managed as a result of the clearing or settlement of CHIPS payment messages.

Although PayCo does not use collateral and there is no credit risk in the CHIPS service, the balance in the CHIPS Prefunded Balance Account on the books of FRBNY can be considered analogous to collateral. As explained in Section III (Prefunding and Prefunded Positions under System Design and Operation), as a result of the technical design of the CHIPS service and the CHIPS Rules, the aggregate of all positions on the CHIPS ledger is backed dollar-fordollar by the balance held in the CHIPS Prefunded Balance Account; in other words by central bank money.  Central bank money is generally viewed as having low credit, liquidity, and market risk, especially U.S. central bank money.

<!-- page 61 -->

# **Standard VI: Margin**

If it operates as a central counterparty, the designated FMU covers its credit exposures to its participants for all products by establishing a riskbased margin system.<sup>123</sup>

Standard VI is not applicable to the CHIPS service.

The CHIPS service is not a central counterparty.

<!-- page 62 -->

# **Standard VII: Liquidity Risk**

The designated FMU effectively measures, monitors, and manages the liquidity risk that arises in or is borne by the designated FMU.<sup>124</sup>

The CHIPS service observes Standard VII with respect to the liquidity risks of its participants. However, Standard VII’s provisions relating to the liquidity risk of a DFMU are not applicable to the CHIPS service.<sup>125</sup>

Liquidity risk is the risk that a party will have insufficient funds to meet its financial obligations as and when expected, although the party might do so in the future.<sup>126</sup> The financial obligations that exist in the CHIPS service fall into two categories. The first category is obligations that are essential to the operation of the CHIPS service: (i) final settlement of payments, and (ii) distribution of funds from the CHIPS Prefunded Balance Account at the end of the day to participants in a final positive position. The second category is obligations that are necessary for the efficiency and reliability of the CHIPS service but not essential to its operations: individual participant funding of their initial position requirement and closing position requirement (if any). As explained below, there is no liquidity risk with respect to the first category of financial obligations and with respect to the second category of financial obligations, PayCo effectively measures, monitors, and manages liquidity risk.

Beyond the financial obligations that exist in the CHIPS service, PayCo recognizes that the unavailability or impairment of the CHIPS service might impact CHIPS participants’ intraday liquidity due to the absence or diminishing effectiveness of CHIPS liquidity efficiency. Hence, PayCo also effectively measures, monitors, and manages this indirect risk to participant intraday liquidity.

124 12 C.F.R. § 234.3(a)(7).

125 In particular, Standard VII’s provisions regarding maintaining sufficient liquid resources, holding certain types of assets to meet a minimum liquid resource requirement, evaluating certain providers of liquidity arrangements, testing procedures for accessing liquid resources, validating a designated FMU’s liquidity risk-management model, and establishing rules and procedures that describe a designated FMU’s process for replenishing liquid assets after a stress event do not apply to the CHIPS service. _See_ 12 C.F.R. § 234.3(a)(7)(ii)-(viii).

126 Principles for Financial Market Infrastructures (2012) § 2.6.

<!-- page 63 -->

- **7.1  The DFMU has effective operational and analytical tools to identify, measure, and monitor its settlement and funding flows on an ongoing and timely basis, including its use of intraday liquidity.**<sup>**127**</sup>

## **No Liquidity Risk Related to PayCo**

PayCo neither creates nor bears any liquidity risk under either category of financial obligations described above. With respect to the settlement of payments, PayCo is not a party to and has no financial obligations regarding CHIPS payment messages. With respect to the distribution of funds from the CHIPS Prefunded Balance Account at the end of the day, PayCo’s only obligation is to instruct the Reserve Banks, as the agent of the funding participants, to make end of day payouts and only up to amount held in the account. With respect to the funding of opening and closing position requirements, this is an obligation of CHIPS participants, not PayCo.

## **Liquidity Risk Related to CHIPS Participants**

There is no liquidity risk related to financial obligations to settle payments and distribute funds at end-of-day. This is because there is no risk that a CHIPS participant will not pay for its payment messages when payment is due because, like RTGS systems, payments released over the CHIPS system are immediately and finally settled.<sup>128</sup> CHIPS Rules and the technical design do not allow the release of payment messages that would put a participant into a negative position. When a CHIPS payment message is released, the sending participant must have a sufficient current primary position or current supplemental position to settle the payment message.<sup>129</sup> Since CHIPS participants are unable to accrue a negative prefunded position, there is never a need for a participant to either receive payments or provide funding at a future point in time to cover its position on the CHIPS ledger.

In addition, under the CHIPS Rules, if a participant has a positive final position at the end of the day, the obligation to pay the position is owed by all funding participants jointly and solely from the balance in the CHIPS Prefunded Balance Account.<sup>130</sup> The joint obligation to pay is limited solely to payments from the balance in the Prefunded Balance Account.<sup>131</sup> Because all prefunded positions on the CHIPS ledger are backed dollar-for-dollar in the Prefunded Balance Account, there is no risk that there would be insufficient funds in the account to enable distribution of funds equal to each participant’s final position at the end of the day. Hence, there is no liquidity risk created or borne by CHIPS participants with respect to the first category of financial obligations that exists in the CHIPS service.

> 127 12 C.F.R. § 234.3(a)(7)(i).

> 128 CHIPS Rule 2(d).

> 129 CHIPS Rule 13(a)(1).

> 130 CHIPS Rule 12(f)(3)(B).

> 131 _Id._

<!-- page 64 -->

Effective Operational and Analytical Tools to Monitor Funding Flows

PayCo’s operations staff closely monitors the funding of opening and closing position requirements of each participant. If a participant has not provided initial funding within an hour of the time it is expected to fund, PayCo’s operations staff will contact the funding participant to inquire why funding has not yet been received. PayCo’s operations staff will contact a funding participant within minutes of it has failed to provide final funding requirement. Generally, this contact will prompt the participant to quickly fund.

In rare instances in which a participant is experiencing issues that delay its ability to fund, the contact enables PayCo’s operations staff to understand the nature of the issue, keep a line of communication open with the participant while the issue is being resolved, escalate the issue to PayCo’s product, risk management, legal, and other internal stakeholders, and prepare for any actions  that PayCo may need to take if funding is going to be significantly delayed or unable to be made. After any funding delay has occurred that is beyond established funding deadlines,<sup>132</sup> PayCo’s product and operations staff will also contact the participant to discuss the event to confirm what caused the delay and determine whether any actions are necessary to prevent similar delays in the future. However, it is important to note, that a participant’s delay in initial funding does not prevent the CHIPS service from operating; it only restricts that particular participant from sending or receiving payments. In contrast, a participant’s delay in final funding may delay CHIPS end of day settlement, which may result in minor payout delays for participants in positive positions by end-of-day. In an extreme scenario where a participant does not satisfy its final funding requirement, some of the unreleased CHIPS payments will be cancelled, including potentially payments that were sent by non-defaulting participants.

As previously discussed, payments messages will not be released if it would cause the receiving participant to breach its maximum limits on its position. This position limit is designed to ensure that the algorithm functions efficiently in the use of the liquidity that has been provided to the network. However, this restriction may, in some instances, delay the release of payments. To mitigate this, PayCo introduced Early Release of supplemental funding and payment prioritization as tools participants may use to manage payment flows. Allowing a participant to request to withdraw all or a portion of its current supplemental position helps ensure that excess liquidity is not trapped with the system.

## **7.2 The DFMU maintains sufficient liquid resources in all relevant currencies to effect same-day and, where applicable, intraday and multiday settlement of**

> 132 Participants must provide their opening position requirement by 9:00 a.m. ET and their closing position requirement (if any) within 30 minutes from the time that the system sends the administrative message to the Participant advising it of its closing position requirement. CHIPS Rules 12(b)(1)(B) and 13(c)(3); Admin. P. No. 12.

<!-- page 65 -->

**payment obligations with a high degree of confidence under a wide range of significantly different potential stress scenarios that includes the default of the participant and its affiliates that would generate the largest aggregate liquidity obligation for the DFMU in extreme but plausible market conditions.**<sup>**133**</sup>

The CHIPS algorithm that enables unilateral instant settlement, bilateral and multilateral netting, as well as the capability for participants to withdraw early funds from their supplemental position, makes the CHIPS service highly liquidity efficient and customizable to the needs of the participant. On average, the CHIPS service realizes a daily net liquidityefficiency ratio of roughly 26:1, meaning that each dollar a participant provides to the CHIPS Prefunded Balance Account will settle up to twenty-six dollars-worth of payments. By reducing the amount of funds needed to settle large value payments, the CHIPS service reduces liquidity risk for its participants.

Given the high liquidity efficiency of the CHIPS service, an interruption to its normal functioning, whether resulting from a technical issue, funding failure by a participant, or other exception event may impact the intraday liquidity demands on CHIPS participants and create systemic financial risk. While PayCo has been cognizant of this potential for indirect impact to CHIPS participants and has taken steps to measure, monitor, and manage the risk for many years, in 2014 PayCo adopted a Systemic and Liquidity Risk Management Framework to ensure that both PayCo and CHIPS participants are aware of risks that may occur in the event of a system disruption or a systemic event that could disrupt the payment flows through the CHIPS service. The framework provides a formal structure for performing and evaluating stress testing simulations, for monitoring and reporting of systemic risk, including communicating requirements on matters relating to systemic and liquidity risk issues to the appropriate governance bodies as well as to CHIPS participants. The framework is approved by the ERMC and ERC. In addition, participants are expected to manage their payment activities to ensure payment messages flow smoothly and may be released on a timely basis so as not to cause delays for other participants.<sup>134</sup> The general guidelines provide that each participant should send 70% of its total volume and 60% of its total value by noon each operating day.<sup>135</sup> PayCo monitors compliance with these guidelines.<sup>136</sup>

The SLRM team’s fundamental mandate is to perform and drive management of risks as defined in the PayCo risk appetite statement for Systemic and Liquidity Risk. As such, SLRM’s mandate is to:

> 133 12 C.F.R. § 234.3(a)(7)(ii).

> 134 CHIPS Admin. P. No. 12(b).

> 135 _Id_ .

> 136 _Id_ .

<!-- page 66 -->

- Define and drive governance of product performance and management as it relates to liquidity, including monitoring and reporting of participant activity, and CHIPS liquidity effectiveness;

- Detect, model, and monitor for potential systemic threats;

- Assist in identifying ways to maximize liquidity efficiency provided to participants through PayCo products and services; and

- Review and identify risks associated with changes to PayCo products and services that have the potential to materially impact the payment sector within the broader financial markets and challenge the controls in place to mitigate or monitor such risks.

### **_Monitoring and Reporting_**

In addition to the simulation stress testing responsibilities, SLRM has certain ongoing monitoring responsibilities. This monitoring is to ensure systemic and liquidity risks are identified, controlled, and mitigated. Such activities include:

   - Performing daily monitoring of CHIPS production activity and escalating for further analysis and action if there are conditions that breach defined risk tolerances;

   - Monitoring of daily simulation results where supplemental funding is completely omitted from the system to evaluate the potential impact to the CHIPS service given supplemental funding is voluntary;

   - Performing monthly and quarterly reporting of CHIPS activity and participant behavior to identify any negative trends that could cause a payment imbalance or system disruption, and presenting quarterly results to the ERMC; and

   - Monitoring macroeconomic risk factors impacting the banking sector to evaluate the potential impact to the CHIPS service.

- **7.3 The DFMU holds, for purposes of meeting the minimum liquid resource required under [7.3] (i) cash in each relevant currency at the central bank of issue or creditworthy commercial banks; (ii) assets that are readily available and convertible into cash, through committed arrangements without material adverse change conditions, such as collateralized lines of credit, foreign exchange swaps, and repurchase agreements; or; (iii) subject to the determination of the Board, highly marketable collateral and investments that are readily available and convertible into cash with prearranged and highly reliable funding arrangements, even in extreme but plausible market conditions.**<sup>**137**</sup>

Required prefunding and supplemental funding is held in central bank money in the CHIPS Prefunded Balance Account at FRBNY. The funds in the account are jointly owned by CHIPS funding participants. PayCo acts only as the agent with respect to the account and is only

> 137 12 C.F.R. § 234.3(a)(7)(iii).

<!-- page 67 -->

obligated to disburse amounts up to the balance held in the account. PayCo does not need other sources of liquidity to operate the CHIPS service.

- **7.4 The DFMU evaluates and confirms, at least annually, whether each provider of the arrangements as described in [7.4 (ii) and (iii)] has sufficient information to understand and manage that provider's associated liquidity risks, and whether the provider has the capacity to perform.**<sup>**138**</sup>

PayCo does not rely on liquidity providers for the operation of the CHIPS service.

As discussed throughout discussion of this standard, the efficient and orderly flow of payments over the CHIPS network depends on the CHIPS participants abilities to provide initial funding and any required final funding.  To help to ensure that this funding is available to the system, the CHIPS Rules provide that each participant “must have access to sources of credit and liquidity to enable it to pay promptly each day its opening position requirement and its closing position requirement.”<sup>139</sup> PayCo judges whether a prospective participant has the required liquidity to be a CHIPS participant, in part, through credit reports from a recognized rating agency and an evaluation of the potential participant’s financial condition. With respect to current participants, PayCo monitors the timeliness of participant funding, publicly available information, and, when necessary, credit reports in order to identify potential changes in financial health that may impact a participant’s ability to fund its positions. If it appears from any of PayCo’s various monitoring mechanisms that a participant’s financial condition may prevent the participant from funding its position, PayCo will engage its product, risk management, legal, and customer relationship groups to evaluate whether the participant presents risk to the CHIPS service and, if so, any action that is needed to mitigate the risk.

- **7.5 The DFMU maintains and tests its procedures and operational capacity for accessing each type of liquid resource required under this [standard] at least annually.**<sup>**140**</sup>

This is not applicable to the CHIPS service.

- **7.6 The DFMU determines the amount and regularly tests the sufficiency of the liquid resources necessary to meet the minimum liquid resource requirement under this [standard] by (i) on a daily basis, conducting a stress test of its liquid resources using standard and predetermined stress scenarios, parameters, and assumptions; (ii) on at least a monthly basis, and more frequently when products cleared or markets**

> 138 12 C.F.R. § 234.3(a)(7)(iv).

> 139 CHIPS Rule 19(a)(2).

> 140 12 C.F.R. § 234.3(a)(7)(v).

<!-- page 68 -->

**served experience high volatility or become less liquid, or when the size or concentration of positions held by the designated financial market utility's participants increases significantly, conducting a comprehensive and thorough analysis of the existing stress scenarios, models, and underlying parameters and assumptions such that the designated financial market utility meets its identified liquidity needs and resources in light of current and evolving market conditions; and (iii) having clear procedures to report the results of its stress tests to decisionmakers at the designated financial market utility and using these results to evaluate the adequacy of and make adjustments to its liquidity risk-management framework.**<sup>**141**</sup>

Each CHIPS participant must arrange for its opening position requirement to be deposited into the CHIPS Prefunded Balance Account before it can receive funds transfers over the CHIPS service.

This opening position requirement amount is determined by a formula “reasonably designed to facilitate the [CHIPS payment message] release methodology”<sup>142</sup> and is recalculated weekly. A participant may also request and PayCo in its sole discretion may agree that a participant may have a predetermined opening position; however, it may not be less than the system-calculated position.<sup>143</sup>

### **_Stress Testing Simulations_**

PayCo has run simulations of various liquidity stress events for several years.  These simulations inform both PayCo and CHIPS participants’ understanding of the potential effect that different exception scenarios might have on the functioning of the CHIPS service and each individual participant’s liquidity and payment operations. Currently under PayCo’s Systemic and Liquidity Risk Management Framework, simulations are performed based on scenarios developed in consultation with a Simulation Steering Committee comprised of liquidity subject matter experts from member banks that are CHIPS participants. The scenarios, assumptions, and results are reviewed by the Simulation Steering Committee, which serves in its capacity as an advisory committee of the CHIPS Business Committee. SLRM employs quantitative and qualitative techniques to ensure that comprehensive simulation analyses are produced, which accurately represent the potential risks faced by the CHIPS service and its participants.

Each simulation scenario is run against an actual CHIPS operating day’s activity and the production data from the day is used as the baseline to measure the impact of the stress event. The simulation results are presented both at a summary level to show the impact to

141 12 C.F.R. § 234.3(a)(7)(vi).

> 142 CHIPS Rule 12(b)(1)(A).

> 143 _Id._

<!-- page 69 -->

the operations of the CHIPS service and at a participant level. Any simulations resulting in observed systemic and liquidity concerns are required to be reported to PayCo’s Chief Risk Officer. Such results will also be shared with other internal stakeholders for further evaluation and analysis.

PayCo has guidelines for communicating the results of simulations with CHIPS participants. Consistent with those guidelines, all CHIPS participants receive customized presentations that show how simulated events would impact their CHIPS activity. In addition, PayCo Systemic and Liquidity Risk Management staff have a detailed conversation regarding simulation results SLRM incorporate the feedback provided by participants into future stress testing simulations, as applicable.

When communicating the results of the CHIPS wind down simulation, CHIPS participants are reminded that participants need to be prepared for the increased liquidity needs that would arise both in the short and longer terms.

- **7.7 The DFMU at least annually, provides for a validation of its liquidity risk-management model by a qualified person who does not perform functions associated with the model (except as part of the annual model validation), does not report to such a person, and does not have a financial interest in whether the model is determined to be valid.**<sup>**144**</sup>

PayCo has created a model risk management team within its second line risk office.  The team is responsible for, among other things:

- Conducting annual Model Risk training for relevant PayCo employees.

- Ensuring TCH’s Model Inventory is complete and Model information is up to date.

- Performing Model Certification and assigning Model Risk Tier.

- Conducting Model Validation or reviewing and assessing Model Validation if performed by a third party, and assigning Model Validation Rating.

- Approving Models that have undergone change requiring Model Validation, or new business use for an existing Model.

Under the Model Risk Governance policy, all models, which includes the CHIPS pre-funding algorithm and netting engine, are captured in a model inventory, assigned a risk tier classification by the model risk management team,  and subject to an annual model certification process.  Models are also subject to model validation by the model risk management team or an independent third party on a periodic cycle based on the model’s assigned risk tier.  The model risk team sits within the Risk office and, thus, do not perform

> 144 12 C.F.R. § 234.3(a)(7)(vii).

<!-- page 70 -->

functions associated with the models they validate and have no financial interest in whether models are determined valid.

- **7.8 The DFMU establishes rules and procedures that explicitly (i) address potential liquidity shortfalls that would not be covered by the DFMU's liquid resources and avoid unwinding, revoking, or delaying the same-day settlement of payment obligations; and (ii) describe the DFMU's process to replenish any liquid resources that it may employ during a stress event, including a participant default.**<sup>**145**</sup>

### **_Monitoring Unreleased Messages at End-of-Day_**

In the event CHIPS payments are cancelled at end-of-day due a participant’s failure to provide its final funding requirement, participants may resend payments via Fedwire Funds Service.<sup>146</sup> Nevertheless, PayCo strives to minimize the likelihood of cancelled CHIPS payments in order to minimize any disruptions such cancellation might cause. Additionally, high end-of-day funding requirements may present challenges to participants. For these reasons PayCo has rules aimed at minimizing the likelihood of high-end of day funding requirements and monitors the amount of payment messages that remain unreleased when the CHIPS service begins its end-of-day processing.

CHIPS Rule 23 and Administrative Procedure 14 provide guidelines for the amount of unreleased payment messages for the system as a whole. Under Administrative Procedure 14(b), PayCo monitors the size of the aggregate closing position requirements for all CHIPS participants. If this amount exceeds 1% of the total value of all payment messages processed on that day, PayCo may ask any participant whose closing position requirement was 10% or more of the total position requirement to provide information regarding the circumstances that resulted in the value of its unreleased payment messages exceeding the guideline.

The 1% guideline is an extremely conservative measure, and by itself does not indicate high risk.  PayCo monitors each instance in which the guideline is exceeded, looks for trends that could indicate an increasing risk, and addresses each situation as deemed necessary. All instances of exceeding the 1% guideline are reported to the CHIPS Business Committee at its quarterly meetings and subject to further discussion.

> 145 12 C.F.R. § 234.3(a)(7)(viii).

> 146 The CHIPS service usually completes its end-of-day procedures around 6:15 p.m. ET, 45 minutes before Fedwire Funds Service closes for commercial payments. Hence, there is time to resend a payment to Fedwire Funds Service if it is cancelled by the CHIPS service at end-of-day.

<!-- page 71 -->

# **Standard VIII: Settlement Finality**

The designated FMU provides clear and certain final settlement intraday or in real time, as appropriate, and at a minimum, by the end of the value date. The designated FMU clearly defines the point at which settlement is final and the point after which unsettled payments, transfer instructions, or other settlement instructions may not be revoked by a participant.<sup>147</sup>

The CHIPS service observes Standard VIII.

### **8.1 An FMI’s rules and procedures should clearly define the point at which settlement is final.**

As discussed in more detail in Standard I (Legal Basis for CHIPS Finality), the CHIPS Rules, the CHIPS Participant Agreement, and the laws of the State of New York and the federal laws of the United States of America provide for the comprehensive and well-established legal framework for payment orders that are sent and settled over the CHIPS service. The CHIPS Rules, which all participants are bound by through the execution of the CHIPS Participant Agreement, selects New York law as applicable to the funds transfers involving a CHIPS payment message.<sup>148</sup> The principal New York law is provided by Article 4-A of the New York U.C.C., which governs funds transfers. Adopted by the New York State Legislature in 1990, Article 4-A was designed to define the rights and obligations that arise from wire transfers.<sup>149</sup>

Section 4-A–402 generally establishes the obligation of the sender of a payment order to pay the receiving bank.<sup>150</sup> For a payment order issued to the beneficiary’s bank, the “acceptance of the order by the bank obliges the sender to pay the bank the amount or the order”.<sup>151</sup> For a payment order issued to a receiving bank other than the beneficiary’s bank, “acceptance of the order by the receiving bank obliges the sender to pay the bank the amount of the sender’s order.”<sup>152</sup> Section 4-A–403 further details how the sender’s obligation to pay the receiving bank under Section 4-A–402 may be settled.<sup>153</sup> The sender’s obligation to pay may be discharged through multiple methods, including through “final settlement . . . through a

> 147 12 C.F.R. § 234.3(a)(8).

> 148 CHIPS Rule 3.

> 149 _See_ Uniform Laws Annotated, U.C.C. Article 4A, Prefatory Note (1989).

> 150 _See_ N.Y. U.C.C. § 4-A–402.

> 151 N.Y. U.C.C. § 4-A–402(b).

> 152 N.Y. U.C.C. § 4-A–402(c).

> 153 _See_ N.Y. U.C.C. § 4-A–403.

<!-- page 72 -->

Federal Reserve Bank or through a funds-transfer system.”<sup>154</sup> In addition, Section 4-A–403 also allows discharge of multilateral settlements made through a funds transfer system, such as the CHIPS service.<sup>155</sup> “The obligation of the sender to pay the amount of a payment order transmitted through the funds-transfer system may be satisfied, to the extent permitted by the rules of the system, by setting off and applying against the sender’s obligation the right of the sender to receive payment from the receiving bank of the amount of any other payment order transmitted to the sender by the receiving bank through the funds-transfer system.”<sup>156</sup>

The CHIPS Rules provide that payment by the sender of the payment order to the receiving bank is final when the payment order is released and processed by the CHIPS service. Specifically, CHIPS Rule 13 provides that when the CHIPS service adjusts its records to reflect the released payment order, the payment is finally settled and the obligation of the sender to pay the amount of the released payment order to the receiving bank is finally discharged.<sup>157</sup> The CHIPS Rules expressly provide that both intraday and end-of-day settlement are final upon settlement completion.<sup>158</sup>

The end of day payouts from the CHIPS Prefunded Balance Account to each CHIPS participant is also finally settled over the Fedwire Funds Service. The finality of these settlements is described in detail in the Fedwire Funds Service PFMI disclosure available at <u>https://www.frbservices.org/binaries/content/assets/crsocms/financialservices/wires/funds-service-disclosure.pdf.</u>

As discussed in Standard I (Legal Basis), the liquidation provisions of U.S. banking law do not contain a zero-hour rule and the provisions of FDICIA ensure that the netting mechanism used to settle CHIPS payments is respected even when a depository institution is insolvent. A court may rule that a payment made over the CHIPS service by an insolvent payee was fraudulent, however, even then the payment over the CHIPS service is not void.

### **8.2 An FMI should complete final settlement no later than the end of the value date, and preferably intraday or in real time, to reduce settlement risk. An LVPS or SSS should consider adopting RTGS or multiple-batch processing during the settlement day.**

As discussed in Section III, the CHIPS service is a hybrid settlement system. It continuously settles individual payments or nets payment obligations between participants (rather than netting once or periodically during the operating day) and immediately and finally settles

> 154 N.Y. U.C.C. § 4-A–403(a)(1).

> 155 _See_ N.Y. U.C.C. § 4-A–403(b).

> 156 N.Y. U.C.C. § 4-A–403(b).

> 157 CHIPS Rule 13.

> 158 See id.

<!-- page 73 -->

payments upon their release (settling net amounts rather than gross amounts). To accomplish this hybrid settlement, the CHIPS service stores inbound payments in a queue and uses a liquidity-saving algorithm to select payments from the queue for release and settlement in a liquidity efficient manner. Payments may be released individually or may be off set (bilaterally or multilaterally) and released. Based on data from Q4 2025, approximately 87% of payments are released within 1 minute and approximately 95.1% of payments are released within 15 minutes.<sup>159</sup> Although almost payments are released with 15 minutes, some payments may remain until end of day given that the CHIPS service controls the release of payment messages to ensure that no participant’s prefunded position ever falls below zero. Additionally, payment messages will not be released to a participant if the receipt of payment messages would cause the receiving participant’s current primary position to exceed a multiple of its opening primary position.

Because CHIPS messages can remain stored in the queue, the CHIPS service provides participants with tools that enable the participant to have the CHIPS service immediately release and settle its payments even where the liquidity savings algorithm would not identify the payment for release.  These tools, supplemental funding, and priority designations are discussed in more detail in Section III.

The CHIPS end of day procedures, described in Section III, ensure that any CHIPS messages remaining in the queue at the end of the CHIPS value date are released and settled.<sup>160</sup>

### **8.3 An FMI should clearly define the point after which unsettled payments, transfer instructions, or other obligations may not be revoked by a participant.**

Under the CHIPS Rules, a participant may cancel a CHIPS message at any point prior to its release by the CHIPS service. Specifically, CHIPS Rule 2 provides that a participant may delete a stored payment message until the CHIPS service has closed for the delivery of payment messages unless the CHIPS service has released the payment message to the receiving participant. After a payment message has been released by the CHIPS service, it cannot be deleted by the sending participant.

> 159 Based on data from Q1 2025 showing payment release times between 9:00 p.m. and 5:00 p.m.

> 160 The CHIPS Rules provide for the automatic expiration of any payment messages that remain unreleased after final end-of-day release due to a participant’s failure to fund its closing position requirement. Since 2000, this has occurred one time on September 12, 2001 due to operational issues at the participant.

<!-- page 74 -->

# **Standard IX: Money Settlements**

The designated FMU conducts its money settlements in central bank money where practical and available. If central bank money is not used, the designated financial market utility minimizes and strictly controls the credit and liquidity risks arising from conducting its money settlements in commercial bank money, including settlement on its own books.<sup>161</sup>

The CHIPS service observes Standard IX.

Each CHIPS payment message is settled by deducting the amount of the payment message from the sending participant’s current primary position, current supplemental position, or both, and adding an identical amount to the receiving participant’s corresponding current primary position, current supplemental position, or both. Under this arrangement, the current primary and supplemental positions of the participants are the asset through which CHIPS payment messages are settled. Thus, the settlement asset used to settle CHIPS payments is positions on the ledger.

Under the CHIPS Rules a participant’s current primary or supplemental position at any point in time represents the amount that will become due to that participant following the close of business on that day if the participant does not send or receive any additional payment messages that are settled through additions to or subtractions from its current primary or supplemental positions. That obligation to pay, when and if it becomes due, is owed jointly by all of the funding participants and is payable solely from the balance in the prefunded balance account.

While the CHIPS service does not settle in central bank money, the legal and technical design of the CHIPS service ensures that its settlement asset, the positions on the CHIPS ledger, has no credit or liquidity risk. As discussed more fully in Standard I (Legal Basis) and Standard V (Collateral), this is achieved through the funding requirements and processing limits that are designed to ensure that the total amount of all the participants’ current primary and supplemental positions is backed, dollar-for-dollar, by the balance in the CHIPS Prefunded Balance Account at the FRBNY.  In this way, the positions on the ledger are supported one hundred percent by central bank money.

<!-- page 75 -->

## **Prefunded Balance Account**

The CHIPS Prefunded Balance Account is a special deposit account that FRBNY has opened on its books for the benefit of all CHIPS funding participants. As part of the agreement creating the prefunded balance account, the funding participants have designated PayCo as their exclusive agent with respect to the account, giving PayCo exclusive control over the account. No funding participant or other CHIPS participant has a separate, individual claim against the Reserve Banks with respect to any balance in the account, and the Reserve Banks have no obligation to pay any amount under the agreement other than the amount that is then in the account, and even then, is the Reserve Banks are  to pay only in accordance with PayCo’s instructions.<sup>162</sup>

The remainder of the considerations in Regulation HH do not apply to the CHIPS service as the CHIPS service does not settle in commercial bank money.

<!-- page 76 -->

# **Standard X: Physical Deliveries**

A designated FMU that operates as a central counterparty, securities settlement system, or central securities depository clearly states its obligations with respect to the delivery of physical instruments or commodities and identifies, monitors, and manages the risks associated with such physical deliveries.<sup>163</sup>

Standard X is not applicable to the CHIPS service.

The CHIPS service does not operate as a securities settlement system or central securities depository.

<!-- page 77 -->

# **Standard XI: Central Securities Depositories**

A designated FMU that operates as a central securities depository has appropriate rules and procedures to help ensure the integrity of securities issues and minimizes and manages the risks associated with the safekeeping and transfer of securities. In this regard, the designated financial market utility maintains securities in an immobilized or dematerialized form for their transfer by book entry.<sup>164</sup>

Standard XI is not applicable to the CHIPS service.

The CHIPS service does not operate as a securities settlement system or central securities depository.

<!-- page 78 -->

# **Standard XII: Exchange of Value Settlement Systems**

If it settles transactions that involve the settlement of two linked obligations, such as a transfer of securities against payment or the exchange of one currency for another, the designated FMU eliminates principal risk by conditioning the final settlement of one obligation upon the final settlement of the other.<sup>165</sup>

Standard XII is not applicable to the CHIPS service.

The CHIPS service does not settle transactions that involve the settlement of two linked obligations.

<!-- page 79 -->

# **Standard XIII: Participant-Default Rules and Procedures**

The designated FMU has effective and clearly defined rules and procedures to manage a participant default that are designed to ensure that the designated FMU can take timely action to contain losses and liquidity pressures so that it can continue to meet its obligations. In this regard, the designated FMU tests and reviews its default procedures, including any closeout procedures, at least annually or following material changes to these rules and procedures.<sup>166</sup>

The CHIPS service observes Standard XIII.

### **13.1 An FMI should have default rules and procedures that enable the FMI to continue to meet its obligations in the event of a participant default and that address the replenishment of resources following a default.**

There can be no settlement default for a payment that is processed over the CHIPS service because a participant does not have an obligation to pay for a payment message it sends until the message is released<sup>167</sup> , at which time it is immediately and finally settled through a simultaneous deduction to the position of the sending participant and credit to the receiving bank’s position.<sup>168</sup> Since a payment message cannot be released on the CHIPS service unless the sending participant’s position is equal to or greater than the amount of the message (or netted messages), a sending participant’s default cannot affect settlement. Settlement is discussed in more detail in Standard I (Legal Basis for CHIPS Finality) and

166 12 C.F.R. § 234.3(a)(13).

167 It is also clear that, absent an agreement between the sending participant and its sender, a sending participant has no obligation to its own sender with respect to a CHIPS payment message prior to release of the payment message to the receiving participant. A CHIPS payment message is often only one part of a funds transfer that includes several payment orders, and a CHIPS sending participant is frequently an originator’s bank or an intermediary bank in the funds transfer. Article 4-A provides that a receiving bank becomes obligated on a payment order only upon acceptance of the order, and that a receiving bank (other than the beneficiary’s bank) accepts a payment order only upon execution of the payment order, i.e., by sending a corresponding payment order to the next bank in the funds transfer. _See_ N.Y. U.C.C. §§ 4-A–209, 4-A–301, 4-A–302. If a bank uses a fundstransfer system to transmit a payment order to a receiving participant, the system is the sender’s agent. _See_ N.Y. U.C.C. § 4-A–206(1). Thus, prior to release of the payment message by the CHIPS service, the payment message has not been sent to the receiving participant, has not been executed or accepted by the sending participant, and may be subject to cancellation or amendment by the sending participant’s sender. _See_ N.Y. U.C.C. § 4-A–211; _see also_ CHIPS Rule 2(a). 168 _See_ CHIPS Rules 2(d) and 13(b)-(c).

<!-- page 80 -->

Standard VIII (Settlement Finality). Hence, losses through settlement default are not possible on the CHIPS service.

In contrast, a CHIPS participant could default on its opening and closing position requirements. Participant default is primarily managed through CHIPS design, operations, and rules which generally limit the impact of any such default. The CHIPS Rules (i) prevent a participant from participating in the CHIPS service on any day on which it fails to fund its opening position requirement, and (ii) provide for the automatic expiration of any payment messages that remain unreleased after final end-of-day release due to a participant’s failure to fund its closing position requirement.

In the event that a CHIPS participant fails to fund its opening position requirement, the CHIPS service will not release any payment message sent by or to the participant unless the participant funds before the close of the CHIPS service.<sup>169</sup> Hence, the participant that has not funded will not be able to participate in CHIPS clearing and settlement for the day unless it funds before the close of the CHIPS service.

The default of a participant with respect to its final funding obligation is addressed in CHIPS Rule 13. In the event that a CHIPS participant fails to fund its closing position requirement within the 30 minute timeframe allowed for funding or any extensions of the timeframe, PayCo will net, set off, and release as many of the remaining<sup>170</sup> payment messages as possible based on the available positions of participants that have fully or partially funded their closing position requirements.<sup>171</sup> Any payment messages that remain unreleased<sup>172</sup> after this final netting, setting off, and release expire.<sup>173</sup> Such expiration is effective as the cancellation of the payment message by the sending participant.<sup>174</sup> However, participants have the option to make the payment through other means, such as through Fedwire Funds Service.

With regard to liquidity pressure, as discussed in more detail under Standard VII (Liquidity Risk), PayCo bears no liquidity risk. Thus, a participant’s failure to fund its opening or closing position requirement will not prevent PayCo from clearing and settling CHIPS payment messages. However, to the extent there is less funding in the prefunded balance account due to a participant’s default on its opening funding requirement and, correspondingly, lower liquidity in the system, the liquidity savings of CHIPS multilateral netting may be diminished

> 169 CHIPS Rule 2(c)(2).

> 170 As discussed under Standard VII (Liquidity Risk), only a small fraction of payment messages remains unreleased at end-of-day.

> 171 CHIPS Rule 13(c)(B)(i).

> 172 These may be payment messages of the participant that failed to provide its final funding obligation or another sending participant. 173 CHIPS Rule 13(c)(B)(ii).

> 174 Id.

<!-- page 81 -->

and other participants may need to provide additional supplemental funding during the day so that their payment messages will be quickly released. It could also lead to higher final funding requirements.

### **13.2 An FMI should be well prepared to implement its default rules and procedures, including any appropriate discretionary procedures provided for in its rules.**

The CHIPS service does not generally need specialized default rules and procedures for CHIPS settlement, except with respect to the default of a participant with a closing position requirement.  The PayCo operations staff review the procedures for handling non-funding events, in addition to other exception procedures, on a regular basis and are prepared to implement the partial funding end of day procedures if needed. In the extreme scenario where a participant has failed to provide its closing position requirement by the deadline, PayCo staff would contact the participant to understand what caused the delay and determine whether any actions are necessary to prevent similar delays in the future.

### **13.3 An FMI should publicly disclose key aspects of its default rules and procedures.**

As discussed in 13.1, the default of a CHIPS participant does not generally require special rules except if the default relates to a participant’s closing position requirement. The CHIPS Rules, including the rules that apply when a participant fails to fund its closing position, are publicly available, see Standard XXIII (Disclosure of Rules and Key Procedures).

- **13.4 An FMI should involve its participants and other stakeholders in the testing and review of the FMI’s default procedures, including any close-out procedures. Such testing and review should be conducted at least annually or following material changes to the rules and procedures to ensure that they are practical and effective.**

With the exception of a partial end of day funding event, PayCo does not have and does not need default procedures.  The end of day partial funding procedures do not require any action on the part of the CHIPS participants as they are carried out exclusively by PayCo staff.

<!-- page 82 -->

# **Standard XIV: Segregation and Portability**

A designated FMU that operates as a central counterparty has rules and procedures that enable the segregation and portability of positions of a participant’s customers and the collateral provided to the designated FMU with respect to those positions.<sup>175</sup>

Standards XIV is not applicable to the CHIPS service.

The CHIPS service does not operate as a central counterparty.

<!-- page 83 -->

# **Standard XV: General Business Risk**

The designated FMU identifies, monitors, and manages its general business risk, which is the risk of losses that may arise from its administration and operation as a business enterprise (including losses from execution of business strategy, negative cash flows, or unexpected and excessively large operating expenses) that are neither related to participant default nor separately covered by financial resources maintained for credit and liquidity risk.<sup>176</sup>

The CHIPS service observes Standard XV.

PayCo identifies, monitors, and manages its general business risk and potential risk exposure of operating the CHIPS service through its Enterprise Risk Management Framework and by carefully controlling and monitoring costs on an ongoing basis, projecting revenues, and ensuring projected costs are closely scrutinized as part of the annual budgeting process. PayCo also manages general business risk through holding of unencumbered liquid financial assets in an amount that is the greater of (a) six months of current operating expenses for the CHIPS service, or (b) the cost to implement the CHIPS recovery and wind down plan and maintain a viable plan for reducing cost, increasing revenue, or obtaining additional equity if PayCo’s liquid net assets fall below that which is required by Regulation HH.<sup>177</sup>

## **Enterprise Risk Management**

Consistent with its Enterprise Risk Management Framework, PayCo manages its general business risk through quarterly assessment and reporting of the PayCo risk profile to risk committee and the Managing Board to ensure that enterprise-wide risk exposure across each risk category is monitored and communicated effectively, and that breaches of risk appetite are escalated in a timely manner; periodic risk and control self-assessments performed for all business processes; continuous self-reporting of newly identified risks and risk mitigation; and a process for identifying and assessing potential changes to the operations, rules, or procedures of the CHIPS service to determine if they are material for purposes of the advance notice requirement in Regulation HH<sup>178</sup> . In addition, formal risk

> 176 12 C.F.R. § 234.3(a)(15).

> 177 _See_ 12 C.F.R. § 234.3(a)(15)(i)-(ii). PayCo’s LLC Agreement generally prohibits PayCo from requiring capital contributions from its members, other than upon admission as a member of PayCo. The LLC Agreement does allow the Supervisory Board or Managing Board, by a supermajority vote, to require contributions of Class A members. Accordingly, PayCo’s RWD Plan provides for measures to reduce costs and increase revenues.

> 178 12 C.F.R. § 234.4(a).

<!-- page 84 -->

assessments are performed for changes deemed to be material to the operation of the CHIPS service within the scope of Regulation HH’s advance-notice requirements. The risk assessment evaluates the product change proposed and provides a summary of potential risk exposure and of existing or proposed controls to ensure risks are managed within the company’s Risk Appetite.

PayCo monitors risk across its enterprise by monitoring various risk inputs, including (i) risk assessments, (ii) business, operational, and other metrics, (iii) key risk indicators, (iv) issues (e.g., policy deviations and exceptions, self-identified issues, audit findings, etc.), and (v) emerging risks.  These inputs are continuously tracked and reported.  PayCo manages identified risk through a process by which business units either accept or mitigate risks identified through any of risk assessments or other monitoring inputs. Any risks that are not consistent with PayCo’s Risk Appetite must be escalated to executive management and risk committees and the Managing Board and other governing bodies as necessary, and remediated or accepted in accordance with PayCo’s Risk Appetite Framework and issue management procedures. Action plans should be defined for management to follow to realign the risk category to the defined risk appetite level.

Consistent with its Enterprise Risk Management Framework, PayCo identifies and measures its risks related to its designated FMU operations through (i) risk events, issues, and incidents; (ii) risk assessments, including (a) risk and control self-assessments, (b) product assessments, (c) key initiatives assessments, (d) information security and technology assessments, (e) vendors assessments; (f) emerging risk assessments; (iii) continuous monitoring through key risk indicators and metrics; (iv) control testing; (v) scenario analysis; and (vi) audits and supervisory examinations.

PayCo considers risk across seven risk categories: Operational Performance, Information and Technology Security, Systemic and Liquidity Risk, Strategic, Reputational, Legal and Regulatory, and Financial (including investment risk). While these risks are all relevant to PayCo, over the past several years, strategic and financial risks have been especially relevant. When considering each of these risks, PayCo considers the degree to which the risk might manifest as a reduction of capital necessary to run the operations generally as a result of a decrease in projected revenues, unanticipated increase in expenses, or other changes in cash flow including investment losses. Because PayCo does not hold or serve as custodian for participant assets, it does not consider custody risk other than custody risk related to its own assets, which are held at supervised and regulated institutions. Risks from climate change are tracked as emerging risks for the company and are not risks that currently factor into the company’s risk assessment.

As a general matter, the criticality of identified risks is essential to effective risk management and control. Risk assessment allows management to determine areas with the greatest

<!-- page 85 -->

criticality, prioritize efforts, and allocate resources accordingly. The business functions and PayCo’s ERM function assess key risks, using quantitative and/or qualitative techniques, on a consistent basis in accordance with ERM risk measurement and methodology guidelines. Risks generally are considered in terms of inherent and residual risk exposure. The inherent risk exposure is the maximum risk that could reasonably be judged to implicitly exist and the residual risk exposure is risk that could reasonably be judged to exist considering the effectiveness and completeness of controls that are currently in place. Residual risk is monitored by ERM against PayCo’s risk appetite for determining exposures that are out of or approaching appetite and that may require risk remediation.

The assessment of risk also takes into consideration performance of PayCo’s key risk indicators, management of issues and associated remediation plans, product risk profiles, and other emerging risks that may affect the business. Taken together, these activities help management better understand the potential for risks to be realized, the level of exposure, and the risk profile of the organization.

When considering general business risk, PayCo considers potential adverse scenarios resulting from revenue shortfalls, cost increases (including large, one-time extraordinary costs), realization of investment losses, and operational failures. Such stresses and resulting impacts may be driven by general economic and market trends, reduced volumes due to competition, fewer owners of PayCo (as a consequence, for example, of mergers or failures), reputational concerns, operational events such as cyber incidents, or strategic business missteps.

Financial reporting and other key risk indicators are reviewed monthly by company management and on a quarterly basis with the ERMC, the Finance Committee, the ERC, and the Managing Board.

- **15.1 An FMI should maintain liquid net assets funded by equity that are at all times sufficient to ensure a recovery or orderly wind-down of critical operations and services such that it holds unencumbered liquid financial assets, such as cash or highly liquid securities, that are sufficient to cover the greater of the cost to implement the plans to address general business losses as required under paragraph (a)(3)(iii) of this section [i.e., the recovery and wind down plans] and six months of current operating expenses or as otherwise determined by the Board; and holds equity, such as common stock, disclosed reserves, and other retained earnings, that is at all times greater than or equal to the amount of unencumbered liquid financial assets.**<sup>**179**</sup>

> 179 12 C.F.R. § 234.3(a)(15)(i).

<!-- page 86 -->

PayCo holds liquid net assets funded by equity (“LNAFE”) so that it can continue operations and services as a going concern with respect to its designated FMU activities. PayCo understands LNAFE to mean cash, government securities, or highly marketable investments that are readily available and convertible into cash. As noted above, PayCo considers revenue shortfalls, cost increases (including large, one-time extraordinary costs such as legal expenses and judgments), realization of investment losses, and operational failures. Such stresses and resulting impacts may be driven by general economic and market trends, reduced volumes due to competition, fewer owners of the company (as a consequence, for example, of mergers or failures), reputational concerns, operational events such as cyber incidents, or strategic business missteps.

When determining whether the designated FMU has sufficient unencumbered liquid financial assets on its balance sheet to equal or exceed its Liquid Assets Requirement as well as sufficient equity, the designated FMU may use the assets and equity held at the legal entity level that would be available to meet the requirement rather than having to attribute assets and equity to a certain business line.

As required by Regulation HH, PayCo calculates the amount of LNAFE that it needs as a combination of its required capital (the greater of (1) the cost to implement Payco’s RWD plan and (2) six months of current operating expenses) and an additional amount that PayCo has chosen to hold as a management reserve. Both the required capital calculation and the proposed management reserve are reviewed by the ERMC, the Finance Committee, and the ERC and are approved by the board of directors.

PayCo calculates its six-month current operating expense for the CHIPS service on an annual basis using the last six months of operating expenses reflected in its audited financial statements. PayCo adds a buffer amount for inflationary pressures. Because only a portion of PayCo’s activities are related to the designated FMU activities, PayCo also adds a further buffer to its calculation of current operating expenses to address potential faulty assumptions regarding expense allocations across activities, as well as unanticipated expenses.

PayCo calculates the cost to implement its RWD plan based on the normal operating expenses needed for the period it projects it would take to recover and wind down the CHIPS service, plus an increase in shared company expenses needing to be covered by the profit and loss (“P&L”) of the CHIPS service, and extraordinary expenses due to recovery. The assumptions related to PayCo’s calculation of the cost to implement its RWD plan are reviewed annually.

### **15.2 An FMI should maintain a viable plan, approved by the board of directors, for raising additional equity should the designated FMU’s equity fall below the amount**

<!-- page 87 -->

### **required, and updates the plan the earlier of every two years or following changes to the designated financial market utility or the environment in which it operates that would significantly affect the viability or execution of the plan.**<sup>**180**</sup>

PayCo maintains an Equity Plan for raising additional equity as required by Regulation HH. PayCo’s Equity Plan sets forth (i) the situations under which PayCo envisions needing to raise additional capital including  due to PayCo’s LNAFE having fallen below or nearing the amount required under Regulation HH  (“triggering events”), (ii) the options PayCo has identified as the most viable for raising capital, (iii) the steps that would need to be taken for each option for raising capital, along with an estimate of the time that it would take to execute each step, (iv) the persons within PayCo responsible for each step in the options for raising capital, and (v) the manner in which the Equity Plan is maintained.

While PayCo’s LLC Agreement generally prohibits PayCo from requiring capital contributions from its members, it does allow the Supervisory Board or Managing Board, by a supermajority vote, to require contributions of Class A members. This option would allow PayCo to raise capital, if needed and approved by the Supervisory or Managing Boards. PayCo has additional committed funding in place that it can obtain without Supervisory or Managing Board approval under certain specific circumstances.

PayCo’s Equity Plan is approved by the Managing Board and is updated the earlier of every two years or following changes to the designated FMU or the environment in which it operates that would significantly affect the viability or execution of the plan.  Before being presented to the Managing Board for approval, the refreshed plan is reviewed by the ERMC, Finance Committee, and the ERC.

<!-- page 88 -->

# **Standard XVI: Custody and Investment Risks**

The designated FMU (i) safeguards its own and its participants’ assets and minimizes the risk of loss on and delay in access to these assets by (A) holding its own and its participants’ assets at supervised and regulated entities that have accounting practices, safekeeping procedures, and internal controls that fully protect these assets; and (B) evaluating its exposures to its custodian banks, taking into the full scope of its relationships with each; and (ii) invests its own and its participants’ assets (A) in instruments with minimal credit, market, and liquidity risks, such as investments that are secured by, or are claims on high-quality obligors and investments that allow for timely liquidation with little, if any, adverse price effect; and (B) using an investment strategy that is consistent with its overall risk-management strategy and fully disclosed to its participants.<sup>181</sup>

The CHIPS service observes Standard XVI.

- **16.1 The designated FMU (i) safeguards its own and its participants’ assets and minimizes the risk of loss on and delay in access to these assets by (A) holding its own and its participants’ assets at supervised and regulated entities that have accounting practices, safekeeping procedures, and internal controls that fully protect these assets; and (B) evaluating its exposures to its custodian banks, taking into the full scope of its relationships with each.**<sup>**182**</sup>

## **Participant Assets**

PayCo does not hold or serve as custodian for participant assets. As discussed in more detail in Section III (System Design and Operation) and Standard IX (Money Settlements), as a condition for using the CHIPS service, participants must send required funding to an account held at the FRBNY. FRBNY provides the CHIPS Prefunded Balance Account, over which PayCo serves as exclusive agent. CHIPS participants arrange to have funding provided to the CHIPS Prefunded Balance Account and this funding is recorded as positions on CHIPS ledger. However, while PayCo is the agent with exclusive control over operation of the account, the funds held in the CHIPS Prefunded Balance Account are held for the joint benefit of all the funding participants, with the disposition of such funds subject to the CHIPS Rules. In light of the fact that the FRBNY is part of the U.S. central bank, there is no custodial risk that results from the balance being maintained by the FRBNY. In addition, the balance is

> 181 12 C.F.R. § 234.3(a)(16).

> 182 12 C.F.R. § 234.3(a)(16)(i).

<!-- page 89 -->

not held overnight and is not invested intraday in order to ensure its availability for use for end of day payouts.

## **PayCo Assets**

PayCo has a conservative composition of unencumbered liquid assets with holdings in cash and cash equivalents and in a diversified investment portfolio of publicly traded mutual funds comprised of fixed income securities and equity comprised of domestic, international, and emerging market holdings inclusive of large cap and small cap holdings with the majority of the holdings in lower risk fixed income securities. PayCo does not hold any investments in alternative investments, hedge funds, or other non-liquid assets.

PayCo safeguards its investment assets by holding its funds at supervised and regulated banks or investment management companies. The company also safeguards its investment assets by investing in funds that have diversified public market holdings and can be liquidated intra-day.

- **16.2 The designated FMU invests its own and its participants’ assets (A) in instruments with minimal credit, market, and liquidity risks, such as investments that are secured by, or are claims on high-quality obligors and investments that allow for timely liquidation with little, if any, adverse price effect; and (B) using an investment strategy that is consistent with its overall risk-management strategy and fully disclosed to its participants.**<sup>**183**</sup>

As discussed in Standard II (Governance), PayCo has an Investment Committee that is responsible for overseeing the management of the investment of PayCo assets.  The Investment Committee establishes and updates from time to time (as it considers appropriate) investment policies that define objectives, asset allocation strategies, classes of permitted investments, and performance benchmarks for investment assets. The Investment Committee also appoints, removes, or replaces investment managers, custodians, or other investment professionals.

The investment manager appointed by the Committee and retained by PayCo is responsible for managing the asset allocation, determining investment strategy, and implementing security selection decisions for the mutual funds managed by the investment manager in accordance with the investment policy approved by the Investment Committee. The Investment Committee reviews on a quarterly basis the performance of invested assets compared to appropriate benchmarks as well as monitors investment manager compliance with the investment policy established by the committee.

> 183 12 C.F.R. § 234.3(a)(16)(ii).

<!-- page 90 -->

As PayCo does not hold or invest participant assets, it does not disclose its investment policy statement to CHIPS participants.

<!-- page 91 -->

# **Standard XVII: Operational Risk**

The designated FMU manages its operational risks by establishing a robust operational risk-management framework that is approved by the board of directors.<sup>184</sup>

The CHIPS service observes Standard XVII.

- **17.1: The designated FMU identifies the plausible sources of operational risk, both internal and external, and mitigates their impact through the use of appropriate systems, policies, procedures, and controls—including those specific systems, policies, procedures, or controls required pursuant to this—that are reviewed, audited, and tested periodically and after major changes such that:**

   - **The designated FMU conducts tests (i) in accordance with a documented testing framework that addresses, at a minimum, scope, frequency, participation, interdependencies, and reporting, and (ii) that assess whether the designated financial market utility’s systems, policies, procedures, or controls function as intended;**

   - **The designated FMU reviews the design, implementation, and testing of affected and similar systems, policies, procedures, and controls, after material operational incidents or after changes to the environment in which the designated FMU operates that could significantly affect the plausible sources or mitigants of operational risk; and**

   - **The designated FMU remediates as soon as possible, following established governance processes, deficiencies in systems, policies, procedures, or controls identified in the process of review or testing.**<sup>**185**</sup>

Operational risk is a key component of PayCo’s Enterprise Risk Management Framework and is assessed for all products and key initiatives. PayCo uses various processes, tools, and reports, including self-assessments, incident and issue reporting, internal audit evaluations, and risk appetite reporting. PayCo evaluates operational risk to the CHIPS service across a range of factors and scenarios that would affect the provision and/or performance of services. As described in Standard III (Comprehensive Risk Management), PayCo employs a three-lines-of-defense risk-management model that emphasizes interaction and communication between the first line of defense and second line of defense, with independent oversight by the third line of defense. PayCo conducts tests in accordance with

> 184 12 C.F.R. § 234.3(a)(17).

> 185 12 C.F.R. § 234.3(a)(17)(i).

<!-- page 92 -->

a documented testing framework, which consists of the various policies and procedures PayCo uses to mitigate operational risk. These policies and procedures specify testing requirements.

PayCo identifies plausible sources of operational risk through a variety of methods, including the following:

- Periodic risk assessments such as risk and control self-assessments (“RCSA”), targeted risk assessment on material CHIPS changes, vendor risk assessments, information security risk assessments, penetration testing and periodic reporting on the overall risk profile to the CHIPS service, including reporting of Key Risk Indicators and emerging risks.

- A process for identifying and assessing potential changes to CHIPS operations, rules, and procedures to determine if they are material and understand whether the change would materially decrease or increase the level of risk to the CHIPS service or participants.

- A cyber scenario review process.

- The SLRM team (i) monitoring and reporting participant activity and CHIPS liquidity effectiveness; and (ii) detecting, modeling, and monitoring for potential systemic threats.

PayCo mitigates plausible sources of operational risk through a variety of different systems, policies, procedures, or controls, such as the following:

- Under the PayCo’s incident management policies and procedures, both O&T and Information Security maintain procedures for the identification, assessment, response, recovery, and reporting of both operational and cyber incidents.

- Under the Vendor Risk Management Policy, the VRM team ensures that the risks associated with the use of vendor-provided products and services are effectively identified, assessed, managed, and monitored. This includes conducting vendor risk assessments when vendor relationships are initially established and periodically thereafter.

- The SLRM team is responsible for, among other items, (i) reviewing and identifying risks associated with changes to PayCo services, including the CHIPS service, that have the potential to materially impact broader financial markets; and (ii) challenging the controls in place to mitigate or monitor such risks.

- Under the Model Risk Governance Policy, the Model Risk Management team maintains the model risk strategy, maintains a firm-wide inventory of all models, provides oversight of model certification, conducts model validation, performs the initial and periodic risk assessment of all models, and determines the final risk rating. This ensures that models function as intended.

<!-- page 93 -->

- The Business Continuity Management Policy covers the development, maintenance, and testing of business continuity plans and disaster recovery plans for business units across the organization.

- The Physical and Environment Security Policy covers the controls designed to ensure the safety and security of all PayCo facilities and technology systems, among other things.

- As outlined in the Access Control Policy, Information Security established access control requirements for certain PayCo equipment and systems to protect PayCo corporate and customer information from exposure to unauthorized use and access.

- The Risk Office supports the Enterprise Risk Management Framework through use of an Enterprise Governance, Risk, and Compliance (“GRC”) management solution. The GRC solution allows the Risk Office to maintain an integrated risk management database and to develop a consolidated view of risk, including operational risk, for the organization. The tool also captures risk-related inputs in one system and provides cross-functional visibility and reporting of the enterprise risk management landscape. The GRC solution aids in the capture, monitoring, and reporting of risks to management and helps provide a consolidated view of business risks and issues (including remediation plans) on a firm-wide and business level perspective.

Further, these systems, policies, procedures, and controls are reviewed, audited, and tested periodically, including as follows:

- Pursuant to the Business Continuity Management Policy, business continuity plans must undergo periodic testing. This includes using an alternate site as a recovery site to meet test requirements; completing pre-test documentation prior to an exercise; documenting live contingency events; among other items. As one example, PayCo conducts four mandatory disaster-recovery tests per year, which includes failing the CHIPS application and CHIPS participants network connections to the other primary site. CHIPS participants are also required to complete at least one test a year with PayCo from their back-up data center.

- ERM manages periodic RCSA for key business processes through a continuous selfassessment process.

- Internal Audit provides independent and objective assurance on the design and operating effectiveness of controls that mitigate current and emerging risks. Internal Audit performs risk assessments across departments of PayCo (an “auditable entity”). A risk assessment involves an assessment of the inherent risks, control environment, and emerging risks for the auditable entity to derive a composite risk rating. Internal Audit also monitors and reports on management’s corrective actions to remediate issues identified by audit or regulators, which ensures that the actions taken sufficiently mitigate the risk.

<!-- page 94 -->

PayCo also performs a variety of different testing to assess that systems, policies, procedures, and controls related to identifying and mitigating risk function as intended:

- Stress Testing: PayCo performs annual stress testing with CHIPS participants to ensure CHIPS participants would be able to manage any increased liquidity needs that would arise with a participant outage.

- Crisis Management Tabletops: Information Security performs annual tabletop exercises, both internal to PayCo and external with CHIPS participants, to simulate different emerging threats. This also tests the Enterprise Crisis & Incident Response Plan and corresponding Information Security and O&T incident response procedures work as intended.

These systems, policies, procedures, and controls are also reviewed, audited, and tested after major changes. As a matter of practice, internal projects for major changes include identifying relevant risk mitigation policies and procedures that need to be evaluated and potentially re-tested as a result of the change. In addition to the above role of Internal Audit, Internal Audit also performs project reviews for major company initiatives. As outlined in the Internal Audit manual, the objective of a project review is to ensure a comprehensive review of key project initiatives that have significant impact for PayCo to assess the project readiness and identify potential findings that can be remediated prior to production deployment. Internal Audit will evaluate certain areas throughout the entire project lifecycle. In addition, Internal Audit performs ‘targeted reviews’ for new products and technology, which may include pre- and post-implementation audits.

In addition, under the CHIPS materiality process, representatives across the organization convene in two separate forums to discuss potential risks to the CHIPS service and participants that could result from proposed changes to CHIPS operations, rules, or procedures.

PayCo also maintains policies, frameworks, and procedures to ensure the effective management and timely resolution of operational and cyber incidents that may impact the CHIPS service and the components that support it. These incident notification and management procedures document processes by which PayCo monitors the functioning of the CHIPS service, restores service in the event of disruptions, identifies the root cause of incidents, and tracks remediation of such root causes to prevent the reoccurrence of incidents. These procedures also ensure timely communication to participants and other stakeholders of incidents that impact or may impact the CHIPS service. Finally, these procedures also address business processes including system development and testing and change management to mitigate the risk of negative impacts to the CHIPS service.

Finally, PayCo has established governance processes for remediating deficiencies as soon as possible. As already noted, the incident notification and management procedures detail

<!-- page 95 -->

the incident assessment and identification of any necessary follow-up actions to remediate any identified deficiencies. The Issues Management Procedures also detail how FLOD and ERM identifies, monitors, and closes any control deficiency or process gap to ensure remediation or risk acceptance. Internal Audit also monitors and reports on management’s corrective actions to remediate issues identified by audit or regulators, which ensures that the actions taken sufficiently mitigate the risk.

### **17.2: The designated FMU Identifies, monitors, and manages the risks its operations might pose to other financial market utilities and trade repositories, if any.**<sup>**186**</sup>

This is not applicable to the CHIPS service. PayCo’s operation of the CHIPS service does not pose risks to other financial market utilities or to trade repositories.

### **17.3: The designated FMU has policies and systems that are designed to achieve clearly defined objectives to ensure a high degree of security and operational reliability.**<sup>**187**</sup>

PayCo sets clearly defined standards (goals) for its operational performance that ensure a high degree of efficiency, security, and operational reliability. These standards are achieved through comprehensive policies and systems that include the Enterprise Risk Framework, regular testing of contingency procedures, and stringent information security standards.

PayCo maintains back-up facilities and is capable of switching the operation of the CHIPS service from the primary data center to the back-up data center within 60 minutes from the time a decision is made to go to contingency due to system impairment or unavailability. PayCo also maintains a tertiary site with fail-over capabilities. PayCo requires CHIPS participants to have connections to each of the locations from which it can operate the CHIPS service. The CHIPS Rules require participants to maintain adequate primary and back-up data centers for their CHIPS operations.<sup>188</sup> In addition, PayCo requires participants to adhere to legal terms governing electronic access to the CHIPS service and standalone technical requirements for endpoint security. PayCo conducts tests of its CHIPS contingency procedures on a quarterly basis and CHIPS participants are required to complete at least one test a year with PayCo from their back-up data center.  In addition, PayCo has comprehensive physical, information, and cyber-security policies, procedures, and controls.

The reliability of the CHIPS service depends upon, among other things, the availability and proper functioning of the CHIPS system applications, their environment, and networks. Application outages are defined as disruptions in the CHIPS system applications software.

> 186 12 C.F.R. § 234.3(a)(17)(ii).

> 187 12 C.F.R. § 234.3(a)(17)(iii).

> 188 CHIPS Rule 7(b).

<!-- page 96 -->

Environmental outages involve the loss of the supporting hardware or software required to run the CHIPS applications. Examples of hardware and software losses are storage equipment failure or operating-system disruptions. Network outages occur when any segment of the connections between CHIPS environments and CHIPS participants is not functioning.

PayCo has an availability standard of 99.97% for each of the primary components of the CHIPS service: mainframe, network, and distributed systems. The CHIPS service consistently meets those standards. PayCo also sets a number of other operational standards, including the number of operational incidents or settlement delays caused by PayCo software, hardware, or procedural failures. Operational performance is measured against these standards on a monthly basis and reported to the CHIPS Business Committee at each meeting and the ERMC, ERC, and Managing Board on a regular basis.

### **17.4: The designated FMU has systems that have adequate, scalable capacity to handle increasing stress volumes and achieve the designated FMU’s service-level objectives.**<sup>**189**</sup>

PayCo ensures that the CHIPS service has adequate, scalable capacity to handle increasing stress volumes while achieving service-level objectives. To maintain this capability, PayCo validates CHIPS capacity regularly in the course of its standard regression testing routines. One important part of regression testing is performance and capacity testing, which assures that any changes in the system will not degrade performance or capacity of the main processing system or any of its subsystems. Additionally, PayCo monitors CHIPS volumes against the maximum capacity tested on a monthly basis. The CHIPS service also has ample capacity to process all payment messages that participants are likely to send.  The system has been tested and found to be able to process more than twice the number of payment messages that were sent on its highest volume day.<sup>190</sup> By implementing rigorous testing and monitoring practices, PayCo ensures that the CHIPS service can accommodate future growth while consistently meeting PayCo’s operational standards and service-level objectives.

### **17.5: The designated FMU has comprehensive physical, information, and cyber security policies, procedures, and controls that that enable the designated FMU to identify, monitor, and manage potential and evolving vulnerabilities and threats.**<sup>**191**</sup>

> 189 12 C.F.R. § 234.3(a)(17)(iv).

> 190 Even though the CHIPS service has been tested for twice the highest recorded volume, PayCo believes that the CHIPS service has ample capacity in excess of that amount based upon the review of utilization of communications networks, CPU utilization, and disk utilization during regression tests.

> 191 12 C.F.R. § 234.3(a)(17)(v).

<!-- page 97 -->

PayCo has numerous policies regarding security, including policies regarding information security, physical and environmental security, access control, incident management, and change control.  These policies are updated periodically to ensure they address potential and evolving vulnerabilities and threats and reviewed by the Enterprise Risk Committee on behalf of the Managing Board, and other internal information security stakeholders. PayCo has comprehensive procedures and controls to effectuate these policies. PayCo also maintains a comprehensive cyber resiliency plan that is reviewed by the ERMC, the ERC, and the CHIPS Business Committee, and approved by the Managing Board.

### <u>System Security</u>

As part of its information security program PayCo employs an in-depth security strategy with both detective and preventative controls, including internal logical and physical access controls, encryption, sender authentication, and change controls.<sup>192</sup> PayCo reviews and modifies its information security program on at least an annual basis to reflect industry standards, evolving threats, and PayCo-specific requirements. For example, PayCo uses public and non-public industry information sharing resources to stay abreast of evolving cyber security threats in the wholesale payment space and other vectors of the financial system. PayCo incorporates such information into its ongoing assessment and adaption of its information security program. PayCo also maintains a comprehensive cyber resiliency plan, which is reviewed biennially based on emerging risks.

With respect to the transmission of CHIPS messages, CHIPS participants are authenticated each time a secure communications channel is established. CHIPS participants are responsible for the security of their internal systems used to originate and receive CHIPS payment messages.<sup>193</sup> Participants must also have reasonable contingency capabilities in place with respect to their CHIPS operations. This includes the ability to provide opening positions and final funding requirements in a timely manner using information available in a web-based customer portal or verbal instructions from PayCo to designated participant contacts in the event the participant is unable to receive this information from the CHIPS service in the usual manner.<sup>194</sup>

### <u>Endpoint Security Requirements</u>

While participants are generally responsible for developing their own contingency and recovery plans, to ensure participants have the ability to continue CHIPS operations in the event of an equipment failure or other operational interruption, the CHIPS Rules require that

> 192 For security reasons, information security procedures are not made public.

> 193 PayCo also relies on the supervisory and regulatory framework that applies to U.S. depository institutions as the primary assurance that its participants operate in a safe and sound manner, including with respect to information security.

> 194 CHIPS Rule 19.

<!-- page 98 -->

each participant maintain a back-up data center that is (i) able to emulate fully the participant’s primary data center with respect to functions, capacity, and level of message authentication security as the primary data center, and (ii) located in a different power grid than the primary data center.<sup>195</sup> The rules further require that back-up data center must meet relevant contingency standards adopted by PayCo.<sup>196</sup>

In addition, PayCo mandates endpoint security requirements for CHIPS participants through (i) legal terms governing electronic access to the CHIPS service; (ii) standalone technical requirements for endpoint security with which participants must comply; and (iii) CHIPS Rules that require participants to comply with the technical requirements for endpoint security.

The legal terms governing electronic access to the CHIPS service  detail expectations and practices for electronic access to the CHIPS service.<sup>197</sup> For example, the legal terms provide that (i) a participant must meet PayCo test requirements to access the CHIPS service; (ii) PayCo may specify third-party suppliers through which a participant obtains hardware or software for access to the CHIPS service; (iii) PayCo may arrange for the delivery, installation, and repair of equipment but is not financially responsible for their cost; (iv) PayCo may act on any communication or data it receives through an electronic connection to the CHIPS service; and (v) a participant must comply with access control features that PayCo specifies for electronic connection to the CHIPS service. In addition, the legal terms require participants to have policies, procedures, and to take commercially reasonable measures to implement endpoint security requirements that are detailed in the Endpoint Security Guide. Finally, the legal terms establish additional requirements for electronic access to the CHIPS service, including that (i) if PayCo suspends or disconnects a participant’s electronic access method, the participant must cooperate with PayCo to investigate, identify, and correct the issues that led to the suspension or disconnection; (ii) participants must promptly notify PayCo in the event of a security event; and  (iii) PayCo reserves the right to audit a participant to ensure compliance with the legal terms.

The Endpoint Security Guide generally specifies technical requirements for endpoint security. These requirements generally fall into five categories:

- Network-connection specific requirements: This category include requirements that are specific to the two types of network connections that are used to access the CHIPS service and associated applications (i.e., MPLS and SSL VPN).

> 195 CHIPS Rule 7(b). 196 Id.

> 197 _See_ Appendix Governing Electronic Access to CHIPS (Aug. 18, 2023), _available at_ <u>https://media.theclearinghouse.org/-/media/New/TCH/Documents/PaymentSystems/Appendix_Governing_Electronic_Access_to_CHIPS_08_18_2023.pdf?rev=72411dec65b045 9c9d83bcba509d5a1d.</u>

<!-- page 99 -->

- Universal requirements: This category includes requirements that would apply regardless of connection method.

   - Physical access requirements: This category includes requirements that are related to physical security, such as restrictions on access to certain hardware.

   - Logical access requirements: This category includes requirements related to logical security, such as access controls, strong passwords, and multifactor authentication.

   - Detection and response requirements: This category includes requirements related to the detection of security incidents and the response to such incidents.

- **17.6: The designated FMU has a documented framework for incident management that provides for the prompt detection, analysis, and escalation of an incident, appropriate procedures for addressing an incident, and incorporation of lessons learned following an incident. This framework includes a plan for notification and communication of material operational incidents to identified relevant entities that ensures the designated financial market utility:**

   - **Immediately notifies the Federal Reserve Board, in accordance with the process established by the Board, when the designated FMU activates its business continuity plan or has a reasonable basis to conclude that (i) there is an actual or likely disruption, or material degradation, to any critical operations or services, or to its ability to fulfill its obligations on time, or (ii) there is unauthorized entry or a vulnerability that could allow unauthorized entry into the designated FMU’s computer, network, electronic, technical, automated, or similar systems that affects or has the potential to affect its critical operations or services; and**

   - **Establishes criteria and processes providing for timely communication and responsible disclosure of material operational incidents to the designated FMU’s participants and other relevant entities, such that (i) affected participants are notified immediately of actual disruptions or material degradations to any critical operations or services, or to the designated FMU’s ability to fulfill its obligations on time, and (ii) participants and other relevant entities, as identified in the designated FMU’s plan for notification and communication, are notified in a timely manner of material operational incidents, as appropriate, taking into account the risks and benefits of the disclosure to the designated FMU and such participants and other relevant entities.**<sup>**198**</sup>

PayCo has a robust incident management framework that ensures the detection, analysis, and escalation of incidents. PayCo maintains documented procedures that outline the monitoring, service restoration, root cause identification, and remediation efforts, among

> 198 12 C.F.R. § 234.3(a)(17)(vi).

<!-- page 100 -->

other items. These procedures detail how frontline operations and other departments should respond during and after an incident, including to restore service during the incident and incorporate lessons learned after the incident. The procedures incorporate incident notification requirements, such as immediate notification to the Federal Reserve Board and/or affected participants as well as timely notification to unaffected participants and other relevant entities of certain operational incidents.

PayCo has set a recovery time objective of one hour with an overall objective for the CHIPS service to resume payment operations as soon as safely possible in the wake of incident. PayCo maintains an Enterprise Crisis Incident Response Plan to ensure that there is a single response policy that addresses all incidents, including cyber-related incidents. The ECIRP provides the high-level framework for how the company would respond to an incident, which groups would be involved in the response, and the responsibilities of those groups in the response.  The ECIRP in turn refers, as appropriate, to (i) the O&T Incident Response Procedure, which is primarily focused on PayCo’s operational response to an incident, (ii) the Information Security Incident Response Procedure, which is primarily focused on PayCo’s information security response to an incident; and (iii) PayCo’s Crisis Management Supplement, which is primarily focused on PayCo senior management and executive-level response to an incident.

### **17.7: The designated FMU has business continuity management that provides for rapid recovery and timely resumption of critical operations and fulfillment of its obligations, including in the event of a wide-scale disruption or a major disruption.**<sup>**199**</sup>

PayCo has a comprehensive business continuity management framework.  To ensure that the framework is followed, PayCo has a business continuity manager who is responsible for managing and maintaining the business continuity and disaster recovery framework and related activities across the enterprise. Key activities of the business continuity manager include facilitating the business continuity and disaster recovery plans review process and ensuring plans are adequately tested and approved according to established procedures. Additionally, the business continuity manager is responsible for assisting the leadership team and other stakeholders during incidents.

Under the business continuity framework, each PayCo business unit is required to conduct a business impact analysis using PayCo’s recovery planning system that, among other things, identifies each business process carried out by the business unit and the site locations for each process. Based on the business impact analysis, PayCo’s recovery planning system assigns a criticality rating and an associated recovery time objective. In addition to business impact assessments, all business units are required to develop

<!-- page 101 -->

business continuity plans that address the business unit’s strategy to achieve the assigned recovery time objective.  Business continuity plans and impact analyses are reviewed and tested on a periodic basis based on the level of criticality of the business unit.

The business continuity management framework requires that each production application, such as the CHIPS application, have an application business owner.  The application business owner is responsible for setting the applications recovery time objective.  If the application hosts data, the application business owner must also set a recovery point objective which is the maximum acceptable amount of data loss measured in time. It is the age of the files or data in backup storage required to resume normal operations if a computer system or network failure occurs.

In addition to an application business owner, each production application must have an application owner that is responsible for creating disaster recovery plans documented in PayCo’s recovery planning system.  All disaster recovery plans must contain enough information including a disaster recovery strategy to ensure PayCo's ability to recover the applications.  Disaster recovery plans must address the recovery time objective and recovery point objective defined for the application and must address a single site outage lasting a minimum of six weeks.  Disaster recovery plans must reflect all application components essential to recovery and must provide sufficient capacity to support normal business volumes. The disaster recovery location must be geographically dispersed from the primary production location.

PayCo’s business continuity framework requires that disaster recovery plans be tested periodically based on the criticality level.  There must be test scripts created in advance of testing and critical issues that prevent successful testing and non-critical issues that exist following the test must be documented.  Completed test scripts and test results must be documented.

### **17.8: The designated FMU has a business continuity plan that:**

- **Incorporates the use of two sites providing for sufficient redundancy supporting critical operations that are located at a sufficient geographical distance from each other to have a distinct risk profile;**

- **Is designed to enable critical systems, including information technology systems, to recover and resume critical operations and services no later than two hours following disruptive events;**

- **Is designed to enable it to complete settlement by the end of the day of the disruption, even in case of extreme circumstances;**

- **Sets out criteria and processes by which the designated FMU will reestablish availability for affected participants and other entities following a disruption to the designated FMU’s critical operations or services;**

<!-- page 102 -->

- **Provides for testing, at least annually, of the designated FMU’s business continuity arrangements, including the people, processes, and technologies of the sites, such that (i) the designated FMU can demonstrate that it can run live production at the sites; (ii) the designated FMU assesses the capability of its systems and effectiveness of its procedures for data recovery and data reconciliation to meet the recovery and resumption objectives, even in case of extreme circumstances, including in the event of data loss or data corruption; and (iii) the designated FMU can demonstrate that it has geographically dispersed staff who can effectively run the operations and manage the business of the designated financial market utility; and**

- **Is reviewed, at least annually, in order to (i) incorporate lessons learned from actual and averted disruptions; and (ii) Update scenarios and assumptions in order to ensure responsiveness to the evolving risk environment and incorporate new and evolving sources of operational risk.**<sup>**200**</sup>

PayCo ensures rapid recovery and timely resumption of CHIPS operations through a comprehensive business continuity management framework. This includes maintaining redundant data centers, conducting mandatory disaster recovery tests, and the establishment of a contingency funding arrangement with FRFS through NSS. In addition, PayCo requires participants to comply with endpoint security requirements in order to align with industry standards for security and mitigate evolving threats. These measures ensure that the CHIPS service can swiftly recover and continue critical operations even in the event of a major disruption.

PayCo operates a live back-up site that is located at a sufficient geographical distance from CHIPS primary site to have a distinct geographic risk profile from the primary site. The backup site can resume CHIPS operations within 60 minutes of the primary site’s failure and can perform all the functions of the primary site, including settlement and end-of-day distribution of funds from the CHIPS Prefunded Account. CHIPS operations are tested at the back-up site quarterly. PayCo also maintains a tertiary site with failover capabilities to further enhance operational resilience. PayCo has network operations staff located in at least two geographically separated locations that can run operations. In order to enhance its coverage model, the Network Operations Center split its critical staff into two teams and all operators can work remotely on an ongoing basis. This is tested every year by moving the CHIPS service from the primary data center to the secondary data center.

PayCo also maintains a reconnection checklist that outlines how PayCo will reestablish availability for impacted participants following a disruption to the CHIPS service. This checklist includes assurance steps that PayCo would take to demonstrate that it has taken

> 200 12 C.F.R. § 234.3(a)(17)(viii).

<!-- page 103 -->

appropriate actions to remediate the incident prior to reestablishing availability for participants.

### <u>Data Centers</u>

PayCo employs a number of technological and business planning features to ensure that its business continuity capabilities are commensurate with its role as a designated FMU. CHIPS centralized mainframe computers operate out of two fully redundant data centers. PayCo uses one of these sites as a main processing center for the CHIPS service and the second as a live, real-time, hot back-up facility.  This back-up facility can be brought online within 60 minutes from the time a decision is made to go to contingency due to system impairment or unavailability. CHIPS operations at the hot back-up facility would be activated upon a failure of the primary data center. The two data centers are located in different regions of the country to mitigate the effects of regional power and telecommunication outages.

Each data center has been designed with the following contingency features:

- Redundant electrical power feeds at both data centers from locally diverse power substations, non-interruptible power supply systems, power distribution units, and diesel generator back-up systems at each data center.

- Environmental and emergency control systems, including redundant air handlers, cooling towers, separate air zones, and fire suppression systems.

- Redundant communication management environments and network-management systems with automatic cut-over features.

- Redundant management environments and focal-point management systems with automatic cut-over features to manage the identification and reporting of problems.

- Dual network-operations centers: continuous communication monitoring and management by network-operations staff located at two geographically separated operations centers.

### <u>Testing</u>

PayCo conducts four mandatory disaster-recovery tests per year in which all CHIPS participants must actively participate.<sup>201</sup> Network connectivity pathways and associated payment volumes are tested to ensure that the CHIPS service can recover each type of connection in the event of a disaster. The tests include all CHIPS participants to ensure adequate volume testing of the communications facilities. Business-resumption tests include primary data center failures tests, network recovery, and alternate and tertiary data

> 201 CHIPS Rule 19(h).

<!-- page 104 -->

center recovery. Additional testing is performed to ensure that other business contingency processes for funding and disbursements from the CHIPS Prefunded Balance Account will operate effectively in an actual contingency event.

### <u>NSS Arrangement</u>

PayCo has contingency procedures in place with FRFS by which PayCo can request an extension of Fedwire Funds Service or instruct end-of-day distributions through offline procedures. PayCo has also established the NSS arrangement with FRFS to provide a contingency means for funding and disbursements.

More specifically, PayCo established an NSS arrangement with FRFS as a contingency means of funding and disbursements from the CHIPS Prefunded Balance Account in the event that Fedwire Funds Service and/or access to Federal Reserve electronic connections is not working for an extended period of time.<sup>202</sup>

Under the contingency NSS arrangement, PayCo serves as the agent<sup>203</sup> of the CHIPS participants for purposes of instructing debits or credits to their (or their Funding Participant’s) Federal Reserve accounts by sending NSS files to NSS . Amounts debited from Participants’ Federal Reserve accounts would be credited to the CHIPS Prefunded Balance Account and serve as initial, supplemental, or final funding. Amounts credited to Participants’ Federal Reserve accounts would be debited from the CHIPS Prefunded Balance Account as end of day payout. All participants are required to participate in the contingency NSS arrangement. With this contingency NSS arrangement, PayCo has an additional tool available to support the funding of the CHIPS service during a Federal Reserve contingency event and PayCo’s resiliency profile is enhanced and strengthened. PayCo and FRFS also developed an additional manual contingency procedure to enable funding in the event of extended, concurrent unavailability of both Fedwire Funds Service and NSS.<sup>204</sup>

- **17.9: The designated FMU has systems, policies, procedures, and controls that effectively identify, monitor, and manage risks associated with third-party relationships, and that ensure that, for any service that is performed for the designated FMU by a third party, risks are identified, monitored, and managed to the same extent as if the designated FMU were performing the service itself. In this regard, the designated FMU:**

> 202 _See_ CHIPS Admin. P. No. 6.

> 203 CHIPS participants agreed to the terms of Operating Circular 12 (NSS) and designated PayCo as their agent through the revised CHIPS Prefunded Balance Account Agreement.

> 204 PayCo and FRBNY amended the CHIPS Prefunded Balance Account Agreement and the contingency NSS procedures to accommodate the manual processing of settlement instructions for the CHIPS Prefunded Balance Account and participant master accounts under the extension of the contingency NSS arrangement.

<!-- page 105 -->

- **Regularly conducts risk assessments of third parties;**

- **Establishes information-sharing arrangements, as appropriate, with third parties that provide services material to any of the designated FMU’s critical operations or services; and**

- **Addresses in its business continuity management and testing, as appropriate, third parties that provide services material to any of the designated FMU’s critical operations or services.**<sup>**205**</sup>

PayCo has a mature third-party risk management program that is aligned to the company’s risk management framework. Under the vendor risk management program, the VRM team ensures that the risks associated with the use of vendor-provided products and services are affectively identified, assessed, managed, and monitored. This includes executing vendor risk assessments on an initial and ongoing basis. The program is governed in accordance with relevant policies, and process execution is supported by defined procedures. Key objectives of the program include ensuring that risks are identified, reported, assessed, monitored, managed, and communicated to relevant stakeholders ahead of engaging a new third-party relationship and on an ongoing basis. This includes a defined cadence for reperformance of risk assessments. There are information sharing arrangements in place that require certain third parties to share relevant documentation and information to allow PayCo to assess risks associated with the use of third-party products and services, and, where appropriate, contractual clauses that require the third-party to share information related to third-party issues and incidents.

In other cases, PayCo employs risk mitigants to reduce dependence on third parties that provide material services critical to CHIPS critical operations or services. Third parties that are needed for the day-to-day operation of the CHIPS service include telecommunication carriers and the Federal Reserve Banks (for their operation of Fedwire Funds Service and NSS). A disruption at a telecommunication carrier would hinder CHIPS ability to process payments due to the loss of communication channels. However, to mitigate the risk associated with a telecom outage, PayCo requires the use of two independent telecom providers at each Payco and client location that processes CHIPS transactions. Such third parties are also addressed in PayCo’s business continuity plan. Similarly, a disruption with Fedwire Funds Service at the Federal Reserve Banks could prevent CHIPS participants from providing initial or final funding to the CHIPS Prefunded Balance Account. Because the CHIPS service cannot begin operations without initial funding and cannot complete its end of day procedures without final funding and payout, this would have a significant impact on CHIPS payment processing. However, as noted above, PayCo established an NSS contingency arrangement with FRFS, which would enable funding through NSS when Fedwire Funds Service is down or through a manual process if both Fedwire Funds Service and NSS

<!-- page 106 -->

are down. In comparison, certain third parties, although essential to the CHIPS service, would not affect CHIPS payment processing if they experienced an operational or cyber disruption. For example, Unisys, provides hardware used in connection with the CHIPS service within PayCo data centers. However, Unisys has no network connectivity to PayCo data centers in any capacity. Consequently, disruptions at such third parties would not impact the continuous operation of CHIPS payment processing.

<!-- page 107 -->

# **Standard XVIII: Access and Participant Requirements**

The designated FMU has objective, risk-based, and publicly disclosed criteria for participation, which permit fair and open access.<sup>206</sup>

The CHIPS service observes Standard XVIII.

- **18.1: The designated FMU monitors compliance with its participation requirements on an ongoing basis and has the authority to impose more stringent restrictions or other risk controls on a participant in situations where the designated FMU determines the participant poses heightened risk to the designated FMU.**<sup>**207**</sup>

PayCo monitors compliance with its participation requirements through its monitoring of participant activity, publicly available information, and private reporting services. PayCo controls its risk related to any participant that poses a heightened risk to the CHIPS service through its proactive meetings with participants to address matters of concern and, if necessary, its ability to terminate a participant at any time.

Participation in the CHIPS service is available to any depository institution or foreign bank that meets the requirements detailed in the CHIPS Rules, which are publicly available. Pursuant to CHIPS Rule 19, a participant must (i) have an office located in the United States that is subject to regulation by a federal or state regulator, (ii) be a “financial institution” covered by the Federal Deposit Insurance Corporation Improvement Act, (iii) establish a “connection” to the CHIPS service that meets the requirements of the CHIPS Rules, and (iv) maintain primary and back-up data centers as required by the CHIPS Rules.<sup>208</sup>

In addition, each participant must have access to sources of credit and liquidity sufficient to enable it to pay its opening position requirement and its closing position requirement promptly, and it must be able to manage its operations in a way that will not delay or complicate the operations of the CHIPS service.<sup>209</sup> CHIPS participants that are foreign banks must agree that the obligations that they incur on the CHIPS service are obligations of the entire bank, not just its branch or agency in the United States.<sup>210</sup>

> 206 12 C.F.R. § 234.3(a)(18). 207 12 C.F.R. § 234.3(a)(18)(i).

> 208 CHIPS Rule 19(a)(1).

> 209 CHIPS Rule 19(a)(2).

> 210 CHIPS Rule 19(b).

<!-- page 108 -->

Because the CHIPS service supports correspondent banking, any depository institution that does not wish to, or is not eligible to, become a direct CHIPS participant can still send CHIPS messages indirectly through a CHIPS participant.

## **Onboarding New Participants**

PayCo employs a risk-based approach to its acceptance of participants by reviewing the financial condition, ownership, and other relevant information of potential participants as part of its onboarding process. This review includes publicly available information about the potential participant as well as rating agency reports and financial statements provided by the potential participant. Prospective participants must also provide a legal opinion confirming that certain representations made in the CHIPS Participant Agreement are correct. If PayCo management determines that a prospective participant could materially affect the nature or level of risks presented by the CHIPS service, the prospective participant must be approved by PayCo’s Enterprise Risk Committee. New participants, including those approved by the Enterprise Risk Committee, must establish a technical connection to the CHIPS service, perform technical testing, and receive a technical certification before being permitted to access the CHIPS production environment.

## **Ongoing Review of Existing Participants**

To assess whether existing participants may present a risk to the reliable and effective operation of the CHIPS service, PayCo monitors their activity, including adherence to funding obligations, as well as publicly available information about participants, and (when necessary) data from private reporting services. To the extent PayCo becomes concerned about a participant’s activity or ability to meet its participation requirements, PayCo will meet with the participant to advise, discuss, and come to an agreed upon solution to remediate the concern. Discussions with participants often resolve concerns as PayCo better understands the reasons for a matter that caused concern or the participant is able to improve performance of its obligations.

### **18.2: The designated FMU has clearly defined and publicly disclosed procedures for facilitating the suspension and orderly exit of a participant that fails to meet the participation requirements.**<sup>**211**</sup>

Under the CHIPS Rules, a participant may be terminated or suspended at any time.<sup>212</sup> In the event PayCo determines to terminate a participant, PayCo will accommodate a transition period for the participant so long as such accommodation can be provided without exceeding risk beyond PayCo’s risk appetite which includes the need to comply with law.

> 211 12 C.F.R. § 234.3(a)(18)(ii).

> 212 CHIPS Rule 19(c). The Managing Board has the authority to countermand the termination or suspension of a participant.

<!-- page 109 -->

PayCo has clearly defined operational and technical procedures for cutting off a participant’s access to the CHIPS service which can be employed intraday or after close of operating hours. PayCo also has clearly defined risk escalation and mitigation procedures, which would be utilized in the event a participant was terminated.

With respect to participants in resolution and consistent with international guidance,<sup>213</sup> PayCo recognizes that effective resolution regimes should ensure continuity of systemically important financial services and payment, clearing and settlement functions. PayCo is committed to working with distressed participants and, as appropriate, resolution authorities to facilitate orderly resolution and to limit the likelihood of systemic disruption to the global financial system. This commitment is subject to PayCo’s responsibility to ensure that a participant’s continuing access does not increase risk to PayCo beyond its Risk Appetite, impair its risk management, conflict with laws, or disrupt the safe and orderly operation of the CHIPS service.

PayCo does not make these procedures publicly available though it has a standard “Continuity of Access to CHIPS Frequently Asked Questions” document that it makes available to participants, if requested. PayCo has held a number of discussions with individual participants regarding how they would be treated under various resolution scenarios.

> 213 Financial Stability Board, Guidance on Continuity of Access to Financial Market Infrastructures for a Firm in Resolution (Jul. 2017).

<!-- page 110 -->

# **Standard XIX: Tiered Participant Arrangements**

The designated FMU identifies, monitors, and manages the material risks arising from arrangements in which firms that are not direct participants in the designated FMU rely on the services provided by direct participants to access the designated FMU’s payment, clearing, or settlement facilities, whether the risks are borne by the designated FMU or by its participants as a result of their participation.<sup>214</sup>

The CHIPS service observes Standard XIX.

### **19.1: The designated FMU conducts an analysis to determine whether material risks arise from tiered participation arrangements.**<sup>**215**</sup>

The CHIPS Rules do not establish categories for indirect or tiered participants in the CHIPS service. Rather, CHIPS participants may use the CHIPS service to clear and settle payments sent to them by their non-participant, correspondent bank customers.

Regulation HH requires a designated FMU to conduct an analysis to determine whether material risks arise from tiered participation arrangements. In the preamble to the 2014 revision to Regulation HH the Federal Reserve Board stated:

[I]n an FMU in which a direct participant processes large transaction values on behalf of a large customer such as a large correspondent bank, the failure of the customer could jeopardize the direct participant’s ability to meet its obligations to the FMU or to the other participants in the FMU. The failure to meet these obligations could result in liquidity dislocations that would pose significant liquidity risk to the FMU or to the other participants in the FMU. The [Federal Reserve] Board acknowledges that certain designated FMUs with particular system designs may not face material risks arising from tiered participation arrangements, but these designated FMUs should present an analysis to that effect.<sup>216</sup>

The CHIPS service is a designated FMU that by design does not face material risks arising from tiered participation arrangements. The inability of a participant’s bank customer to

> 214 12 C.F.R. § 234.3(a)(19).

> 215 12 C.F.R. § 234.3(a)(19)(i).

> 216 79 Fed. Reg. 65,543, at 65,553 (Nov. 5, 2014).

<!-- page 111 -->

meet its obligations to the participant cannot create credit or liquidity risk for the CHIPS service or for other CHIPS participants. As described in more detail in Standard IV (Credit Risk) and Standard VII (Liquidity Risk), CHIPS participants do not have credit or liquidity risk from the processing of CHIPS messages because, under the CHIPS Rules and technical design, (i) CHIPS payment messages are settled immediately upon release, and (ii) messages are not released unless the sending participant has a sufficient position to settle the message.  Because participants do not have credit or liquidity risk in this respect, no bank customers of participants present material risk to other participants or to PayCo.

To demonstrate this point and in compliance with Regulation HH’s requirement to conduct an analysis of tiered participation arrangements, PayCo has conducted its analysis focusing on risks that correspondent banking concentrations might create for the CHIPS service or its participants since the CHIPS Rules do not otherwise provide for indirect participation.

PayCo performed an analysis in 2023 to determine if the correspondent banking relationships might present a material risk to the CHIPS service in one of the following ways:

- a non-participant’s failure negatively impacting the ability of a participant to provide its opening position requirement or closing position requirements,

- a non-participant’s failure negatively impacting the liquidity efficiency of the CHIPS service and resulting in the value of payments that remain unreleased when the CHIPS service closes for the day to exceed a PayCo metric that is used to measure potential liquidity strain on participants at the end of the day,

- a non-participant’s payment activity to cause peaks in volume that exceed CHIPS processing capacity, or

- a non-participant’s inability to conduct its payment activity if a CHIPS participant is unable to send or receive CHIPS payments.

To perform this analysis PayCo first looked at the volume and value of CHIPS payments from the second quarter of 2023 in which a non-participant instructed a payment to a CHIPS participant. Any such non-participants that were identified in CHIPS payments that accounted for 1% or more<sup>217</sup> of the average CHIPS daily volume or value in the second quarter

> 217 PayCo set the threshold at 1% based on the assumption that a non-participant whose activity accounted for less than 1% of daily average volume or value is unlikely to present material risk to the CHIPS service. Various simulations run by SLRM have consistently illustrated that the CHIPS service is able to operate without any negative impact to its payment netting and to stay within its target coverage ratio even under extreme scenarios.

<!-- page 112 -->

of 2023 were selected for further analysis. These non-participants will be referred to in this section as “identified non-participants”.

PayCo next looked at the payments from the second quarter of 2023 to determine which CHIPS participants sent payments for the identified non-participants. Participants that sent payments in which an identified non-participant accounted for 1% or more of their payments will be referred to in this section as “identified participants”.

PayCo then analyzed potential risks presented by CHIPS payment activity involving the identified non-participants and identified participants. PayCo conducts its analysis by running simulations that explore what would happen on the CHIPS service if the identified non-participant banks were to fail. For its 2023 analysis, PayCo determined:

- with respect to an identified non-participant’s failure negatively impacting an identified participant’s ability to provide its opening position requirement or closing position requirement, that these funding obligations were all within the identified participant’s capabilities based upon the identified participants’ publicly reported high quality liquid asset requirements which were magnitudes higher than their CHIPS funding requirements and, thus, an identified non-participant’s failure would not impact the identified participants’ ability to meet their funding requirements in the CHIPS service;

- with respect to an identified non-participant’s failure negatively impacting the liquidity efficiency of the CHIPS service and resulting in the value of payments that remain unreleased when the CHIPS service closes for the day to exceed a PayCo metric that is used to measure potential liquidity strain on participants at the end of the day, the failure of any or all of the identified non-participants would not cause value of payments that remain unreleased when the CHIPS service closes to exceed the metric, based on simulations that PayCo performed;

- with respect to an identified non-participant’s payment activity causing peaks in volume that exceed CHIPS processing capacity, PayCo found that the percentage of average daily total volume of CHIPS payments involving these identified nonparticipants is less than 1% and even when the average daily payments involving the identified non-participants are combined, the payments constitute only 1.7% of CHIPS average daily volume and, thus, did not present a material risk of causing volume peaks beyond CHIPS capacity; and

<!-- page 113 -->

- with respect to a non-participant’s inability to conduct its payment activity if a CHIPS participant is unable to send or receive CHIPS payments<sup>218</sup> , PayCo found that each of the identified non-participants had payment activity that was sent through other participants and, thus, the identified non-participants likely had the ability to reroute payments through these other participants in the event an identified participant failed.

Based on PayCo’s analysis of payments data from the second quarter of 2025, there is no material risk to the CHIPS service arising from tiered participation arrangements. PayCo shares the results with participants that PayCo identified as having correspondent banking concentrations for awareness in case there are actions that those participants might want to take internally based on the analysis notwithstanding the fact that PayCo did not find material risk.

### **19.2: The designated FMU, where material risks are identified, mitigates, or manages such risks.**<sup>**219**</sup>

PayCo did not identify any material risks.

- **19.3: The designated FMU reviews and updates the analysis the earlier of every two years or following material changes to the system design or operations or the environment in which the designated financial market utility operates if those changes could affect the analysis.**<sup>**220**</sup>

PayCo updates its tiered participation analysis in compliance with this Regulation HH requirement.  PayCo expects to refine the methodology that it uses for the CHIPS tiered participation analysis utilizing the new data fields incorporated into the database following the CHIPS ISO 20022 implementation and expects the refined methodology will provide additional confidence in its findings.

> 218 It is also important to note that with respect to correspondent bank customers of participants, the customers are not contracting with participants for access to the CHIPS service. Rather, they are contracting with participants to carry out their USD payment instructions, which can be carried out without the CHIPS service. Specifically, a participant can send a USD payment through Fedwire Funds Service or through direct instruction with another U.S. bank with which the participant holds an account. Indeed, many large CHIPS participants have extensive correspondent networks and can execute payment instructions using book transfers that do not go through the CHIPS service or any other system.

> 219 12 C.F.R. § 234.3(a)(19)(ii).

> 220 12 C.F.R. § 234.3(a)(19)(iii).

<!-- page 114 -->

# **Standard XX: Links**

If it operates as a central counterparty, securities settlement system, or central securities depository and establishes a link with one or more of these types of financial market utilities or trade repositories, the designated financial market utility identifies, monitors, and manages the risks related to this link. In this regard, each central counterparty in a link arrangement with another central counterparty covers, at least on a daily basis, its current and potential future exposures to the linked central counterparty and its participants, if any, fully with a high degree of confidence without reducing the central counterparty’s ability to fulfil its obligations to its own participants.<sup>221</sup>

Standard XX is not applicable to the CHIPS service.

The CHIPS service does not operate as a central counterparty, securities settlement system, or central securities depository.

<!-- page 115 -->

# **Standard XXI: Efficiency and Effectiveness**

The designated FMU is (i) efficient and effective in meeting the requirements of its participants and the market it serves; (ii) has clearly defined goals and objectives that are measurable and achievable, such as minimum service levels, risk-management expectations, and business priorities; and (iii) has policies and procedures for the regular review of its efficiency and effectiveness.<sup>222</sup>

The CHIPS service observes Standard XXI.

- **21.1: The designated FMU is efficient and effective in meeting the requirements of its participants and the market, in particular with regard to its (i) clearing and settlement arrangement; (ii) risk-management policies, procedures, and systems; (iii) scope of products cleared and settled; and (iv) use of technology and communication procedures.**<sup>**223**</sup>

## **Efficiency and Effectiveness for Participants**

### **_Services_**

PayCo operates the CHIPS service with a focus on efficiently and effectively meeting the needs of its participants in providing high-value payment system. As discussed in more detail in Section III, the CHIPS service is primarily used to clear and settle the U.S. dollar leg of cross-border funds transfers and approximately 95% of payments that clear and settle through the CHIPS service begin or end outside the U.S. The CHIPS service consistently achieves its availability target of greater than 99.97%.

The CHIPS hybrid settlement model reduces the liquidity needed to settle payments relative to a real-time gross settlement system and enables final settlement of net positions to occur immediately upon the release of payments (instantly settled or netted) to the CHIPS receiving participant. It is designed to provide both liquidity efficiency and immediate, final settlement. Accordingly, the CHIPS service realizes a daily net liquidity-efficiency ratio of roughly 26:1 for processing payment transactions, meaning that each dollar a participant provides to the CHIPS Prefunded Balance Account will settle up to twenty-six dollars-worth of payments. This is a significant benefit to participants that the CHIPS service provides as compared to traditional real-time gross settlement systems which do not use netting algorithms.

> 222 12 C.F.R. § 234.3(a)(21).

> 223 12 C.F.R. § 234.3(a)(21)(i).

<!-- page 116 -->

The CHIPS service provides its participants with a suite of services that together make it an efficient and effective way of making payments. For instance, PayCo maintains a CHIPS Name and Address File that contains certain account information for banks and business firms that are customers of CHIPS participants (no consumer accounts). The CHIPS service has assigned each of these entities a universal identification code (“UID”) that a sending participant can use to identify a beneficiary or beneficiary’s bank.<sup>224</sup> Participants may use the information in the Name and Address File to qualify payment messages in order to facilitate increased automation of payment processing.

The CHIPS service also provides its participants with a number of tools that they can use to manage their CHIPS activity. Participants can see their positions relative to their counterparties’ positions, inquire about the status of pending payment messages, and manage other aspects of their CHIPS activities. As previously discussed, CHIPS participants also have the ability to add supplemental funding and priority designations to ensure that any CHIPS payment stored in the queue can be immediately released.  These services are available for participants on-line through a secure internet connection.

### **_Consultation_**

As discussed in more detail in Standard II (Governance), PayCo consults closely with the CHIPS Business Committee to obtain feedback on a range of matters (as outlined in its charter), including strategic input and direction for the CHIPS service that takes into account the broader financial system and other relevant public-interest considerations, such as fostering fair and efficient markets and furthering the legitimate interests of relevant stakeholder. PayCo meets quarterly with the CHIPS Business Committee to discuss CHIPS matters and understand the needs of participants with respect to CHIPS initiatives. PayCo also meets with all participants annually and regularly seeks input on issues through discussions with individual participants and customer surveys. The CHIPS Rules specifically encourage participants to become actively engaged in the process of improving the CHIPS service and provide suggestions for changes to the CHIPS product team.<sup>225</sup> In addition, PayCo conducts an annual customer satisfaction survey to understand how the CHIPS service is meeting its goals, including whether the CHIPS service (i) delivers reliable day-today business operations, (ii) incorporates the voice of the client into business practices; (iii) offers products and services that area good value for the money; (iv) is considered a trusted business partner; (v) is easy to do business with; and (vi) makes continuous improvements in the efficiency and performance of its products and services.

PayCo also participates in several external groups and forums, such as the SWIFT CrossBorder Payments and Reporting Plus U.S. mirror and High Value Payments Systems Plus

> 224 CHIPS Rules 9 and 10; CHIPS Admin. P. No. 5.

> 225 CHIPS Admin. P. No. 15.

<!-- page 117 -->

working groups, to obtain information on best practices, innovations in the market, and business needs for new features.

### **_Pricing_**

Pricing to participate on the CHIPS service is disclosed to all participants on an annual basis.

## **Efficiency and Effectiveness for the Market**

As noted above in Standard II (Governance), when considering PayCo as a systemically important financial market utility in respect of its operation of the CHIPS service, the Managing Board must consider and take actions in support of the stability of the broader financial system and other relevant public-interest considerations, such as fostering fair and efficient markets and furthering the legitimate interests of relevant stakeholders. This same direction is included in the charter of the CHIPS Business Committee, which makes clear that its members are expected to provide leadership and support for industry initiatives to help ensure the continued safety and soundness of the payment system and to help ensure that the CHIPS service meets the future needs of the marketplace.

Given the significance of U.S. dollar payments to global commerce and the prevalent use of CHIPS payments as the U.S. dollar leg of funds transfers that begin and end in other countries, the CHIPS service provides substantial benefits to the U.S. and world markets. In addition to these factors, the market benefits enormously from having a private-sector U.S. dollar clearing alternative to the central bank’s funds-transfer system for payments that involve correspondent banking.

PayCo prides itself on its excellent customer service and fast response to customer changing needs. The CHIPS service also has a proven track record of continuous improvement and innovation, with rigorous testing and implementation standards to ensure that each new feature is introduced seamlessly and without any disruption to its participants.

Because Fedwire Funds Service, the Federal Reserve Banks’ funds-transfer system, faces continuous competition from an innovative, service-oriented system, it is forced to match the CHIPS service in both performance and service quality. This competition forces both the CHIPS service and Fedwire Funds Service–as participants in a market that supports correspondent banking and multi-step payments–to be better than either would likely be if there were only one funds-transfer service in the United States.

PayCo also makes key information available to the market through its public website, including a list of current participants, annual statistics dating back to 1970, and the ability to search UIDs.<sup>226</sup>

> 226 _See_ CHIPS Resources, _available at_ <u>https://www.theclearinghouse.org/payment-systems/CHIPS.</u>

<!-- page 118 -->

### **21.2: The designated FMU has clearly defined goals and objectives that are measurable and achievable, such as minimum service levels, risk-management expectations, and business priorities.**<sup>**227**</sup>

As detailed in the discussion of Standard III (Comprehensive Risk Management) and Standard XVII (Operational Risk), PayCo sets and measures itself against a number of clear goals and objectives regarding CHIPS operational performance, customer service support, business objectives (e.g., revenue and volume growth) and level of acceptable risk.

PayCo sets clearly defined goals for its operational performance to ensure a high degree of operational reliability, including the CHIPS availability target of greater than 99.97%. These goals are achieved through comprehensive policies and systems that include the Enterprise Risk Framework, regular testing of contingency procedures, and stringent information security standards. In addition, PayCo developed an annual scorecard, approved by the Managing Board, against which PayCo is measured on a number of business priorities and goals, including service levels for the CHIPS service and the other payment systems PayCo operates.

### **21.3: The designated FMU has policies and procedures for the regular review of its efficiency and effectiveness.**<sup>**228**</sup>

Many of PayCo’s goals and objectives for the CHIPS service are measured on a daily, monthly, quarterly, and annual basis pursuant to business, technology and risk management policies. The metrics related to these goals and objectives are reviewed and discussed on an on-going basis by PayCo’s product, operations, and risk staff. The metrics are also reviewed and discussed with the CHIPS Business Committee with particular focus on whether the CHIPS service is operating effectively for current needs and anticipated future needs. The Managing Board also receives reports on CHIPS performance.

Additionally, for several years, PayCo has conducted a customer satisfaction survey of both its owner and non-owner customers for each of its payment systems. These survey results serve as an additional measure of CHIPS efficiency and effectiveness in meeting participant needs. Hence, there are multiple metrics for reviewing CHIPS efficiency and effectiveness that are reviewed on an on-going basis and at different levels of PayCo’s governance structure. This on-going review process informs PayCo’s short- and long-term planning for sustaining and improving the efficiency and effectiveness of the CHIPS service. PayCo also

> 227 12 C.F.R. § 234.3(a)(21)(ii).

> 228 12 C.F.R. § 234.3(a)(21)(iii).

<!-- page 119 -->

hosts an annual meeting with all participants to facilitate direct engagement and provide an opportunity to gain comprehensive feedback on its performance from all participants.

<!-- page 120 -->

# **Standard XXII: Communication Procedures and Standards**

The designated FMU uses, or at a minimum accommodates, relevant internationally accepted communication procedures and standards in order to facilitate efficient payment, clearing, and settlement.<sup>229</sup>

The CHIPS service observes Standard XXII.

### **22.1: An FMI should use, or at a minimum accommodate, internationally accepted communication procedures and standards in order to facilitate efficient payment, clearing, and settlement.**

## **Connection Type**

All CHIPS payment-message traffic is transmitted over secure, private MPLS networks, which are operated by two telecommunication carriers and managed by PayCo. These carriers effectively mitigate potential risks by utilizing diverse telecommunication channels. These communication protocols align with internationally accepted communication standards, which ensures efficient payment, clearing, and settlement.

As discussed in more detail in Standard XVII (Operational Risk), PayCo maintains formalized endpoint security requirements that apply to participants for electronic access to the CHIPS service. These requirements are applicable to the communication links used by participants and mandate that participants must maintain a minimum level of both physical and logical access security. This ensures the integrity of CHIPS transactions and fortifies the overall security posture of the system.

## **Message Format**

The CHIPS service further accommodates internationally accepted communication procedures and standards through the use of a message format that is documented and communicated to participants. Beginning with the April 8, 2024, operating day, the CHIPS service migrated to the ISO 20022 message format for its payment and payment-related messages.<sup>230</sup> The CHIPS service previously relied on a proprietary format for messaging. The

229 12 C.F.R. § 234.3(a)(22).

> 230 The International Organization for Standardization (“ISO”) is an independent, nongovernmental organization that develops and publishes international standards across many different aspects of technology, management, and manufacturing. ISO developed the ISO 20022 standard, which outlines how financial services messages are to be developed, registered, and stored. _See_ International Standards Organization, About ISO, _available at_ <u>https://www.iso.org/about-us.html.</u>

<!-- page 121 -->

adoption of the ISO 20022 message format enhances the efficiency of payments processing, allows participants and end-user customers to glean value from enriched data content and structured message formats, and supports the dollar as a global reserve and settlement currency.

More specifically, the CHIPS ISO 20022 message format follows the High Value Payments Systems Plus (“HVPS+”)<sup>231</sup> message usage guidelines in all material respects and only deviates from the HVPS+ guidelines where necessary to accommodate the unique processing requirements for the CHIPS service. The HVPS+ guidelines were created to help ensure harmonization of ISO 20022 message usage guidelines across high-value payment systems, and they are the basis for several major market infrastructures ISO 20022 implementations. Accordingly, these guidelines are compatible with and easily mapped to both SWIFT Cross-Border Payments and Reporting Plus (“CBPR+”),<sup>232</sup> and Fedwire ISO 20022 messages.<sup>233</sup>

PayCo supports the HVPS+ Charter and regularly meets with the US Observer and Market Practice Group and HVPS+ work groups to ensure interoperability of message formats with the Federal Reserve’s Wholesale Payments Office domestically and with SWIFT and other market infrastructures globally to enable synchronized changes to the CHIPS ISO 20022 message guidelines format.

> 231 <mark>HVPS+ is a self-governed and autonomous group, consisting of representatives of market infrastructures from around the globe. Its mission is to drive better market practices and correct use of standards, to achieve full straight-through processing and improved customer outcomes, and to promote interoperability between market infrastructures. The HVPS+ group maintains a set of HVPS+ Message Usage Guidelines, which act as a template for market infrastructures to base their own message collection on to achieve interoperability and harmonization.</mark> _<mark>See</mark>_ <mark>SWIFT, High Value Payments Systems Plus,</mark> _<mark>available at</mark>_ <u><mark>https://www.swift.com/standards/market-practice/high-valuepayments-systems-plus.</mark></u>

232 CBPR+ is a workgroup of payments experts whose mission is to create global ISO 20022 Market Practice and Implementation Guidelines to ensure a common roll-out and implementation of ISO 20022 by banks. SWIFT, ISO 20022 for Payments for Financial Institutions, _available at_ <u>https://www.swift.com/standards/iso-20022/iso-20022-programme/cbpr-roadmap.</u>

233 FRFS is scheduled to adopt the ISO 20022 message format for Fedwire Funds Service on March 10, 2025. 87 Fed. Reg. 64,217 (Oct. 24, 2022).

<!-- page 122 -->

# **Standard XXIII: Disclosure of Rules and Key Procedures**

The designated FMU has clear and comprehensive rules and procedures; publicly discloses all rules and key procedures, including key aspects of its default rules and procedures; provides sufficient information to enable participants to have an accurate understanding of the risks, fees, and other material costs they incur by participating in the designated FMU and provides a comprehensive public disclosure of its legal, governance, risk management, and operating framework.<sup>234</sup>

The CHIPS service observes Standard XXIII.

### **23.1 The designated financial market utility has clear and comprehensive rules and procedures.**<sup>**235**</sup>

The CHIPS Rules and Administrative Procedures are designed to be clear and comprehensive, and they provide detailed descriptions of the critical aspects of CHIPS operations. These include:

- Rights and responsibilities of participants

- Primary and back-up data center requirements

- Prefunded balance account requirements

- Settlement procedures

- Contingency procedures

As noted in Standard XXI (Efficiency and Effectiveness), the CHIPS Rules provide participants with an opportunity for input.<sup>236</sup> Participants are encouraged to send suggestions for changes to the CHIPS Rules to the CHIPS product team.<sup>237</sup>

Additionally, the CHIPS Systems and Operations Manual provides detailed descriptions of CHIPS features, functions, procedures, connectivity, message formats, and standards for data centers. This manual provides CHIPS participants with the essential information to understand and utilize the CHIPS service effectively. It is made available to all CHIPS participants.

> 234 12 C.F.R. § 234.3(a)(23).

> 235 12 C.F.R. § 234.3(a)(23)(i).

> 236 CHIPS Admin. P. No. 15.

> 237 _Id._

<!-- page 123 -->

New York UCC Article 4-A, which establishes important aspects of the rules governing the CHIPS service, is also readily available on the public internet.<sup>238</sup>

### **23.2 The designated financial market utility publicly discloses all rules and key procedures, including key aspects of its default rules and procedures.**<sup>**239**</sup>

The CHIPS Rules are fully accessible to participants and the general public on PayCo’s public website.<sup>240</sup> To ensure all CHIPS participants are promptly informed of any changes, PayCo has an established process of providing the revised rules to all CHIPS participants via email bulletin as well as updating the public website to reflect the latest version of the CHIPS Rules. Along with the distribution of the revised CHIPS Rules, a summary of the changes is provided to highlight the updates and ensure that participants understand the changes. This process ensures that all stakeholders remain informed.

CHIPS Rules address a participant’s failure to fund its opening position requirement or closing position requirement; the only two obligations of a participant under the CHIPS Rules on which there could be a participant default.<sup>241</sup> Every CHIPS participant must arrange to have its opening position requirement deposited into the CHIPS Prefunded Balance Account and is also permitted to transfer additional funds beyond the opening position requirement.<sup>242</sup> A payment message is only released if it passes certain risk controls, such as having a sufficient position on the CHIPS ledger and ensuring the payment would not result not result in an excessive concentration of liquidity for the receiving participant. In the event that a CHIPS participant fails to fund its opening position requirement, the CHIPS service will not release any payment message sent by or to the participant unless the participant funds before the close of the CHIPS service.<sup>243</sup> In addition, each participant with a closing position requirement must send a Fedwire funds transfer to the CHIPS Prefunded Balance Account within 30 minutes. If a participant fails to provide its closing position requirement, participants’ closing positions are recalculated and the CHIPS service releases

> 238 _See_ The New York Senate, Legislation, Article 4-A, _available at_ <u>https://www.nysenate.gov/legislation/laws/UCC/A4-A.</u>

> 239 12 C.F.R. § 234.3(a)(23)(ii).

> 240 _See_ CHIPS Rules and Administrative Procedures (effective Mar. 1, 2024), _available at_ <u>https://media.theclearinghouse.org/-/media/New/TCH/Documents/PaymentSystems/CHIPS_Rules_and_Administrative_Procedures_03_01_2024.pdf?rev=2192b9738b3a4775b 2f7f13a32bcc321.</u>

> 241 _See_ CHIPS Rules 2(c)(2) and 13(c)(3)(B).

242 CHIPS Rules 12(b)(1)(B) and 12(c)(1). 243 CHIPS Rule 2(c)(2).

<!-- page 124 -->

as many payment messages as possible. Any payment messages that remain unreleased expire.<sup>244</sup>

### **23.3 The designated financial market utility provides sufficient information to enable participants to have an accurate understanding of the risks, fees, and other material costs they incur by participating in the designated financial market utility.**<sup>**245**</sup>

The CHIPS Rules provide detailed and sufficient information that enable CHIPS participants to understand the risks of participating in the CHIPS service. The rules also specify certain indemnification and loss sharing arrangements.<sup>246</sup> In addition, as explained in the discussion of Standard VII (Liquidity Risk), CHIPS participants are provided with customized reports of the impact of various stress scenarios on their CHIPS activity.

Fees and material costs for participation are disclosed to CHIPS participants on an annual basis.

In addition, new participants are providing with additional information during the onboarding process to ensure they have a comprehensive understanding of the CHIPS service. This includes technical specification documents and other operational procedures. The thorough onboarding process helps new participants utilize the CHIPS service and ensures they are well-prepared to comply with all relevant requirements.

PayCo also hosts an annual meeting with all participants to further facilitate participant understanding of CHIPS initiatives. This forum provides an opportunity for direct engagement, discussion, and clarification of any CHIPS aspect. Additionally, PayCo’s client relationship team regularly engages with CHIPS participants to provide ongoing support, address any concerns, and ensure a seamless experience for all participants.

- **23.4 The designated financial market utility provides a comprehensive public disclosure of its legal, governance, risk management, and operating framework, that includes—**

   - **(A) Executive summary;**

   - **(B) Summary of major changes since the last update of the disclosure;**

   - **(C) General background on the designated financial market utility;**

   - **(D) Standard-by-standard summary narrative; and**

   - **(E) List of publicly available resources.**<sup>**247**</sup>

> 244 Participants may be able to make such payments through other means (e.g., through Fedwire Funds Service or a correspond ent).

> 245 12 C.F.R. § 234.3(a)(23)(III).

> 246 _See_ CHIPS Rules 14 and 15.

> 247 12 C.F.R. § 234.3(a)(23)(iv).

<!-- page 125 -->

This document serves as PayCo’s public disclosure of its legal, governance, risk management and operating framework.

- **23.5 The designated financial market utility updates the public disclosure the earlier of every two years or to reflect changes to its system or the environment in which it operates that would significantly change the accuracy of the statements in the public disclosure.**<sup>**248**</sup>

PayCo updates this public disclosure document as required under Regulation HH.

<!-- page 126 -->

# **Standard XXIV: Disclosure of Market Data by Trade Repositories**

A trade repository should provide timely and accurate data to relevant authorities and the public in line with their respective needs.<sup>249</sup>

Standard XXIV is not applicable to the CHIPS service.

The CHIPS service does not operate as a trade repository.

> 249 Committee on Payment and Settlement Systems, Bank for International Settlements, Principles for Financial Market Infrastructures at 124 (Apr. 2012), _available at_ <u>http://www.bis.org/cpmi/publ/d101a.pdf.</u>

<!-- page 127 -->

# **V. LIST OF PUBLICLY AVAILABLE RESOURCES**

The following resources are available on the CHIPS website (as of September 2026):<sup>250</sup>

- <u>UID Lookup</u>

- <u>CHIPS® Network Historical Volume and Value Statistics</u>

- <u>CHIPS Participants</u>

- <u>Mandatory Disaster Recovery Schedule</u>

- <u>Mandatory Test Contact Information</u>

- <u>Test System Calendar</u>

- <u>CHIPS ISO 20022 and the Travel Rule</u>

- <u>Legal Notes to CHIPS Message Usage Guidelines</u>

- <u>CHIPS ISO 20022 Message Usage Guideline Resources</u>

- <u>CHIPS Public Disclosure of Legal, Governance, Risk Management, and Operating Framework</u>

- <u>Appendix Governing Electronic Access to CHIPS</u>

- <u>CHIPS Rules and Administrative Procedures June 4, 2026</u>

- <u>Compendium of CHIPS Rule Change Summaries</u>

- <u>CHIPS Interbank Compensation Rules</u>

- <u>BAFT TCH Guiding Principles Sanctions Issues Related to Shipping and Financial Products</u>

> 250 The Clearing House, CHIPS, _available at_ <u>https://www.theclearinghouse.org/paymentsystems/chips.</u>

<!-- page 128 -->

# **APPENDIX A**

CHIPS PARTICIPANTS AS OF MAY 2026

1. Banco Bilbao Vizcaya Argentaria, S.A.

2. Banco do Brasil, S.A.

3. Bangkok Bank Public Company Limited

4. Bank of America, National Association

5. Bank of China

6. Bank of Communications

7. The Bank of New York Mellon

8. Barclays Bank PLC

9. BNP Paribas

10. Brown Brothers Harriman & Co.

11. China Merchants Bank

12. Citibank, N.A.

13. Commerzbank AG

14. Credit Agricole Corporate & Investment Bank

15. Deutsche Bank AG

16. Deutsche Bank Trust Company Americas

17. Fifth Third Bank, National Association

18. Habib American Bank

19. HSBC Bank USA, National Association

20. Huntington National Bank

21. Industrial & Commercial Bank of China

22. Intesa Sanpaolo S.P.A.

23. Israel Discount Bank of New York

24. JPMorgan Chase Bank, National Association

25. KBC Bank N.V.

26. Manufacturers and Traders Trust Company

27. Mashreqbank psc

28. Mega International Commercial Bank Co., Ltd.

29. Mizuho Bank, Ltd.

30. Morgan Stanley Bank

31. MUFG Bank, Ltd.

32. The Northern Trust Company

33. PNC Bank, National Association

34. Société Générale

35. Standard Chartered Bank

36. State Bank of India

37. State Street Bank and Trust Company

<!-- page 129 -->

38. Sumitomo Mitsui Bank and Trust Company

39. Truist Bank

40. UBS AG

41. Valley National Bank

42. Wells Fargo Bank, National Association

<!-- page 130 -->

# **APPENDIX B**

MEMBERS OF THE CLEARING HOUSE PAYMENTS COMPANY L.L.C. AS OF AUGUST 2024

### <u>Organizing Member</u>

The Clearing House Association L.L.C.

### <u>Class A Members</u>

Banco Santander, S.A. Bank of America, National Association The Bank of New York Mellon Barclays Bank PLC BMO Bank National Association Capital One, National Association Citibank, N.A. Citizens Bank, National Association Deutsche Bank Trust Company Americas Fifth Third Bank, National Association HSBC Bank USA, National Association The Huntington National Bank JPMorgan Chase Bank, National Association KeyBank National Association Manufacturers and Traders Trust Company PNC Bank, National Association Regions Bank The Toronto-Dominion Bank Truist Bank

U.S. Bank National Association

Wells Fargo Bank, National Association

### <u>Class AA Members</u>

City National Bank First-Citizens Bank & Trust Company MUFG Bank Ltd., New York Branch State Street Bank and Trust Company
