---
document_id: g10-013
title: Wolfsberg Group — Payment Transparency Standards (2023)
group: G10
group_title: Payment Risk, Fraud, Screening & Compliance
also_in:
- G05
- G09
source: The Wolfsberg Group
regulator: WOLFSBERG
jurisdiction: GLOBAL
doc_type: standard
tier: 1A
status: in-force
effective_date: '2023'
licence: public
source_url: https://db.wolfsberg-group.org/assets/13422898-fba1-44b3-9679-a8c7406e9e78/Wolfsberg%20Group%20Payment%20Transparency%20Standards%202023.pdf
format: pdf
page_count: 23
retrieved: '2026-12-10'
retrieval_status: MANUAL
sha256: 3c0e46ea53281a639bd55832c67611779007b998ca32778283faba502d845701
converter: pymupdf4llm/2.0
tags:
- g10
- global
- iso20022
- standard
- wolfsberg
---

# Wolfsberg Group — Payment Transparency Standards (2023)

> **Publisher:** The Wolfsberg Group · **Jurisdiction:** GLOBAL · **Type:** standard · **Tier:** 1A · **Status:** in-force · **Date:** 2023  
> **Source:** <https://db.wolfsberg-group.org/assets/13422898-fba1-44b3-9679-a8c7406e9e78/Wolfsberg%20Group%20Payment%20Transparency%20Standards%202023.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 23 · **Original:** [g10-013-wolfsberg-group-payment-transparency-standards-2023.pdf](../originals/g10-013-wolfsberg-group-payment-transparency-standards-2023.pdf)  
> Standards for complete originator/beneficiary data in payment messages, ISO 20022 usage and screening across the payment chain; robots.txt on db.wolfsberg-group.org disallows bots — PDF fetched on request via WebFetch and saved as knowledge-base/_manual/g10-013.pdf

---

<!-- page 1 -->

# **Wolfsberg Group Payment Transparency Standards**

# **Introduction**

The Wolfsberg Group (the Group) has always viewed payment transparency as a foundational element to an effective financial crime compliance programme. This began with the Group’s support for the Financial Action Task Force’s (FATF’s) Special Recommendations (specifically Special Recommendation VII on wire transfers), in its 2002 Statement on the Suppression of the Financing of Terrorism and developed further in the Group’s 2007 Statement on Payment Message Standards (made jointly with The Clearing House Association). The Group then provided significant institutional support to SWIFT (and partnering competent authorities) in embedding the MT202COV, and most recently published Payment Transparency Standards, which included strong advocacy for ISO 20022 in 2017.<sup>1</sup>

Since 2017, innovation has advanced in payment services and open banking, pushing the international financial system to be more efficient, competitive, and inclusive. However, the associated operational and financial crime risks have not necessarily always been quantified. These revised Standards highlight those risks in the context of payment transparency and – in the absence of globally uniform standards and guidelines, which continue to vary across jurisdictions – detail a responsible way forward for all stakeholders involved in payments.

Today, where one actor’s position in ensuring payment transparency starts and ends is no longer as clear-cut as when electronic payments were almost entirely initiated via a regulated bank and moved mainly through SWIFT messages. It is now necessary to address the roles and responsibilities of all actors in a payment chain, including nested parties, via various payment communication channels, irrespective of the nature of the stakeholders involved and whether or not they are banks. Legacy payment infrastructure handles increasing volumes of data, and understanding by all stakeholders (including supervisors) needs to improve on how new actors, pursuing unique payment models, challenge payment transparency requirements. Terminology

> 1 ISO 20022 is an ISO standard for electronic data interchange between FIs that includes payment transactions, securities trading and settlement information, credit and debit card transactions and other financial information. Throughout this document, ISO 20022 terminology is used to refer to payment parties. More information can be found here: https://www.iso20022.org/faq.page.

<!-- page 2 -->

is also changing as payment messages are increasingly formatted according to the more structured ISO 20022 framework.

As a result of these developments, and in alignment with the work done on effectiveness in recent years<sup>2</sup> , the Group has taken the decision to replace the 2017 Payment Transparency Standards to reflect the evolution in payment methods, infrastructure, and landscape. Specifically, while building on the 2017 document and maintaining the same basic criteria and definitions of formatting payment message information, these revised Standards:

- Employ terminology that can be applied broadly across the financial services industry, including new market entrants who may or may not be regulated to the same degree as traditional banks. As such, Financial Institutions (FIs) are referred to as “payment service providers” (PSPs)<sup>3</sup> . Moreover, in line with ISO 20022 lexicon, the ordering FI or payer PSP is defined as the “debtor agent PSP”, the intermediary FI as the “intermediary agent PSP”<sup>4</sup> , and the beneficiary FI or payee PSP as the “creditor agent PSP” – agnostic to whether the underlying entity or “agent” is a bank or non-bank FI (NBFI). The revised Standards also begin to identify how various capabilities within the ISO 20022 structure can be utilised to enhance payment transparency, though it is recognised that such advances will only become widespread as adoption of, and adherence to, ISO 20022 standards increases.

- Expand the list of key stakeholders previously addressed by the Standards to include payment market infrastructures (PMIs) and their competent authorities<sup>5</sup> , recommending specific areas where clearer guidance from these actors would result in better harmonisation in the application of payment transparency standards across PSPs;

- • Re-establish the core principle, despite various new and emerging payment methods, that a payment is a payment, and as such the debtor agent (the ordering FI) – bank or non-bank – maintains the obligation to ensure that a new payment is structured appropriately, identifying clearly the debtor and creditor in any transfer of funds;

- Clarify the roles and responsibilities of the intermediary agent (the intermediary FI) and the creditor agent (the beneficiary FI), including their limited ability to identify suspicious activity and/or conduct sanctions screening when the information accompanying a payment is limited; and

- Assist the industry and associated stakeholders, through payment flow diagrams (see <u>Appendix A) identifying payment transparency challenges, including in payments with</u> high levels of intermediation. This includes, for example, instances where several individual payments are bundled into a single message instruction (especially in a cross-

> 2 See The Wolfsberg Group – <u>Statement on Effectiveness</u> (2019), <u>Developing an Effective AML/CTF Programme</u> (2020), <u>Demonstrating Effectiveness (2021), Effectiveness through Collaboration</u> (2022).

> 3 In this document, PSP is used to capture the full spectrum of payment service institutions that provide fund transfers, to include credit transfers, direct debit, money remittances whether domestic or cross-border, and transfers carried out using a payment card, an electronic money instrument, mobile phone, or any other digital or IT prepaid or postpaid device with similar characteristics. This includes traditional banks and money service businesses (MSBs) as well as entities commonly referred to as third party payment processors and electronic money institutions, among other PSP types.

> 4 For the purpose of this paper, we have defined intermediary agent PSPs as the intermediary FI(s) in a payment chain other than the debtor agent PSP and creditor agent PSP.

> 5 The term ‘competent authorities’ is used as defined in the glossary of the FATF Recommendations and refers to “all public authorities with designated responsibilities for combatting money laundering and/or terrorist financing”.

<!-- page 3 -->

border context),<sup>6</sup> payments associated with “goods and services”, and situations where a payment that may appear to be domestic in nature is actually a cross-border payment.

# **The Standards**

These Payment Standards should apply to:

- Cross-border payments<sup>7</sup>

- Domestic payments<sup>8</sup> , as applicable under local regulations, including domestic PMIs

- All fiat currencies, including digital representations of fiat currencies such as Central Bank Digital Currencies (CBDCs)<sup>9</sup>

- Payments regardless of value, including transactions carried out using a credit, debit or prepaid card where the underlying intent of the transaction is to effect a person-toperson transfer of funds

- Debtor, intermediary, and creditor agent PSPs.

While these Standards recognise instances where local regulation establishes practical exceptions or exemptions to traditional payment transparency requirements (e.g. transactions carried out using credit, debit, or prepaid cards for the purchase of goods or services), the Standards highlight the risk of misuse of these provisions and propose additional guidance on the roles and responsibilities for interpreting the correct application of such exclusions. The Standards also recognise that in some jurisdictions, collection agent models are permitted whereby the PSP may be considered the legal debtor or creditor of a payment, operating on its own behalf, and reflected as such in the payment message.

These Standards will be of use to parties working on the introduction of new payment methods and platforms, payments, and compliance specialists, and to parties drafting regulation and regulatory guidance to address information requirements on funds transfers. The Standards are not intended to apply directly to digital assets but should be of value for digital asset service providers committed to the basic principles of payment transparency, as well as those involved in the development of digital assets, including in the design of CBDCs. As the payments landscape and supporting technologies continue to develop, the capability to uphold these Standards will further support enhancements in payment transparency.

The sections that follow address the applicability, roles, and responsibilities of the Standards across key stakeholders within the payment chain: (1) the PMI(s) and the competent <u>authority(ies); (2) all PSPs, irrespective of their role in the payment chain; (3) debtor agent PSPs;</u> (4) intermediary agent PSPs; and (5) creditor agent PSPs.

## **_1. The PMI(s) and the competent authority(ies)_**

Clarity is required for PSPs on the permissible activity that may pass through a PMI, and the underlying roles and responsibilities of the debtor, intermediary, and creditor agent PSPs in

> 6 “Bundled” is used here generically to capture any form of aggregation of payments, sometimes referred to as “batch” or “bulk” payments. Specific bundling typologies and the associated risks are addressed over the course of these Standards. “Cross-border” describes transactions where the debtor agent PSP, intermediary agent PSP or creditor agent PSP are in different jurisdictions.

> 7 As may be defined under local regulations.

> 8 As may be defined under local regulations.

> 9 A CBDC is a digital asset for payments or a digital form of money issued by a central bank, denominated in the national unit of account, for wholesale or retail use, and representing a direct liability of a central bank in a single fiat sovereign currency. CBDCs are distinct from virtual currencies as they are legal tender and backed by a Central Bank/Government authority. CBDCs may or may not be on a distributed ledger technology.

<!-- page 4 -->

channelling and receiving funds through the PMI. Given that PMIs often use different payment message formats, the PMI rulebook should specifically address, in a consistent way, the degree to which the PMI permits intermediated payments and how such payments (including the payment parties) should be captured according to the PMI’s message format. The PMI rulebook should also clearly state the compliance obligations of the debtor, intermediary and creditor agent PSPs in their relationship with the PMI.

The rule-setting body of the PMI should consider:

- Ensuring that the specific financial crime compliance and payment transparency roles and responsibilities of all participants associated with the PMI (e.g. direct participants, indirect participants, agents, sponsored participants, “reachable BIC” participants and similar roles), as well as associated due diligence requirements, if any, are defined. This should include all PSPs that, while not registered formally with the PMI, leverage correspondent relationships with PMI participants to settle payments via the PMI.

- Establishing the levels of intermediation permitted by PMI participants and how various levels of intermediation are to be captured in the payment message format(s) supported by the PMI. Guidance should also explicitly address, if applicable, cases where permitted levels of intermediation in the PMI exceed available field or character space in a payment message format to capture all intermediary agent PSPs. Guidance on formatting should also include instances where the payment started in a different PMI, if permitted.

- Determining what types of payments are permitted to be cleared via the PMI and the corresponding formatting guidance/requirements. This may include, but not be limited to, a provision for PSPs to indicate if a payment is cross-border (including where PSPs use a combination of internal net settlement cross-border payments and domestic PMIs to facilitate payment offerings to customers), bundled payments (particularly those that are cross-border), use of structured data to improve data quality (thus also improving transparency objectives and transaction monitoring/screening outcomes), and payments associated with the purchase of “goods or services” where distinct approaches to payment transparency may be permitted, e.g. for goods and services purchased via credit cards.

- Identifying appropriate technological enhancements to facilitate evolving payments and settlements adequately. This may include enhancements to payments and/or messaging systems to add fields or character space to capture intermediary agent PSPs and additional message information related to cross-border payments, bundled payments, or payments associated with the purchase of goods or services via a credit, debit, or prepaid card, or to include indicators for domestic payments that originated cross-border. These technological enhancements are indispensable for PSPs to be able to uphold many of the Standards included in this document.

The competent authority should be responsible for:

- Providing guidance on the circumstances under which bundled payments are permitted (if allowed by host country regulation) and those in which a PSP is only processing final settlement/disbursement of transactions. Special attention should be placed in distinguishing among the various forms of bundling: from “one-to-many” (e.g. salary disbursements) or “many-to-one” (e.g. merchant servicing), where the risks are less significant, to “many-to-many” (e.g. remittances from various debtors/originators bundled into a single payment that is then unbundled at its destination to pay several

<!-- page 5 -->

creditors/beneficiaries). The latter leads to less transparency for intermediary agent PSPs and increased risk, particularly with cross-border payments.

- Clarifying applicable requirements for PSPs when using alternatives to payment account numbers (where permitted by the host country), for example virtual receivable account numbers or tokenised account numbers.

- Providing clarity on the criteria that a debtor agent PSP must apply in determining if a credit, debit, or prepaid card, digital wallet, electronic money instrument or similar payment device or instrument is used for effecting a purchase of goods or services as opposed to a person-to-person transfer of funds; and the distinction between a transaction aimed at “topping up” or increasing an available balance on a payment application or wallet (normally a domestic transaction) versus the instruction of those funds by the debtor to the creditor in a person-to-person transfer (especially when cross-border).

- Determining the circumstances under which a PSP is permitted to consider itself the debtor or creditor, e.g. when using a collection agent model and thus conducting activity on its own behalf.

- Clarifying the Anti-Money Laundering and Counter-Terrorist Financing (AML/CTF) and sanctions compliance expectations of an intermediary agent PSP in the PMI given, for example, “by, at, or through” reporting requirements in some jurisdictions, while recognising the challenges an intermediary agent PSP faces in monitoring the compliance of the debtor agent or other intermediary agent PSPs in their interpretation and application of payment transparency requirements.

It is critical that the competent authority recognises in guidance, in their supervisory activity, and in enforcement how methods that limit transparency in a payment – which are permitted by regulation – impact the effectiveness of intermediary and creditor agent PSP controls on monitoring for suspicious activity and enforcing sanctions compliance. Such an understanding should be reflected in rules promulgated by the authority (or appropriate body) and through the authority’s supervisory examinations. For example, intermediary agent PSPs can only be expected to conduct real time sanctions screening on the information that is included in the message. The intermediary agent PSPs should not be held responsible, for instance, in enforcing sanctions compliance for multiple underlying debtors or creditors in a “many-to-many” bundled payment scenario where debtor or creditor information is not provided (as illustrated in more detail in Section 3).

## **_2. All PSPs, irrespective of their role in the payment chain_**

The payment message standards to be observed by all PSPs are as follows:

- PSPs should not omit, delete, or alter debtor or creditor information in payment messages or orders for the purpose of avoiding detection of that information by any other PSPs in the payment process; changes should be based solely on correcting errors or enhancing message details to facilitate settlement and increase transparency.

- PSPs should accurately reflect the roles of all participating parties and agents in appropriate fields to the fullest extent permitted by the PMI, pending the technological enhancements to be implemented by PMIs as referenced above (e.g. in transitioning to ISO 20022). Payment information should be readily understandable by parties in the payment chain, in accordance with applicable laws and regulations, the PMI’s rulebook, and the associated message format, such that the next PSP in the payment chain can

<!-- page 6 -->

monitor and screen all parties effectively, even in circumstances of high payment intermediation.

- Subject to all applicable laws, PSPs should cooperate as fully as practicable with other PSPs in the payment process when requested to provide information about the parties involved and the nature of the transaction, including under legally permissible information sharing arrangements.

- For products which facilitate faster cross-border payments (e.g. through the combination of domestic PMIs and cross-border transfers), PSPs should select the domestic PMI(s) that maximise the transparency of the cross-border nature of the payment and the information about the parties to the payment transmitted to the next PSP in the payment chain, in a way that can be readily understood by all intermediary and/or creditor agent PSPs.

- PSPs should ensure that products and services provided to their FI and non-FI customers meet the PSP’s own payment transparency requirements.

- PSPs should adopt payment transparency requirements consistent with these Standards and strongly encourage compliance with these requirements through their relationships with other PSPs.

- PSPs should move to adopt and use more structured and detailed payment formats at the earliest opportunity (e.g. ISO 20022), to improve data quality and thus also improve transparency objectives and transaction monitoring/screening outcomes.

## **_3. Debtor agent PSPs – ordering institutions/payer PSPs_**

The debtor agent PSP is responsible for:

- Identifying, verifying, and conducting customer due diligence (CDD) on its customers (including any non-customer user of the PSP’s origination services, e.g. as an occasional transaction or walk-in customer), as well as related record keeping in line with all regulations applicable to the PSP.

- Ensuring that messages contain all required information in compliance with FATF Recommendation 16, or as stipulated by applicable local regulations and guidance.

- Determining, based on the information provided by the debtor in the payment message, if the payments represent potentially suspicious activity or violate applicable sanctions programmes.

- Maintaining adequate records that permit the reconstruction of messages as required by local regulations.

- Implementing reasonable controls to determine if the intent of the payment is domestic or cross-border, indicating that intent clearly in the message where appropriate message tags/fields are available and to the fullest extent permitted by the relevant PMI, and providing all required information in the message as required by applicable laws, regulations, and guidance.

- To the fullest extent permitted by the relevant PMI, using the fields available in the payment message according to their intended purpose, so as to facilitate identification and understanding of payment information by all PSPs in the payment process, including:

   - Where permitted by the PMI and when available, using Legal Entity Identifier (LEI) or Bank Identifier Code (BIC) or equivalent reference codes to enhance the accuracy of identification information on relevant parties.

<!-- page 7 -->

- Using the correct payment message for the type of payment and maximizing available capabilities (e.g. use of category purpose codes under ISO 20022), in line with relevant PMI guidance.

- Applying the appropriate criteria, as determined by the competent authority and associated PMI rulebook, on bundling (i.e. opting to bundle a series of payments into a single payment under a “one-to-many”, “many-to-one”, or “many-to-many” scenario), in accordance with the PSP’s business model.

- Adopting applicable regulatory exceptions or exemptions that permit distinct types of information in a payment due to the payment’s status as a purchase of a “good or service” (e.g. goods and services purchased via credit cards).

- When applying a collection agent model whereby the debtor or creditor agent PSP considers the funds “their own”, and thus plays the role of the actual debtor or creditor, respectively.

- When initiating what will ultimately be a cross-border payment using domestic PMIs.

To ensure technical formatting requirements are met, the debtor agent PSP should, as the ordering institution:

- A. Include **Name, Address** and **Account number** of the debtor, who is the originator of the payment, as the preferred approach to comply with local laws and regulations, which generally align to FATF Recommendation 16 guidance **.** In the absence of an account number, a unique transaction reference (UTR) number or similar code must be included. UTR numbers should only be used **in the case of a transfer not made from or to a payment account** – account numbers (or a similar static number associated with the debtor) are expected for all payments where there is a payment account established by the debtor agent PSP for its customer, the debtor.

**‘Name’** refers to the name of the customer ordering the payment (the debtor) as verified by the debtor agent PSP. The PSP should set out in its relevant policies and procedures which names are to be recorded in its systems and which of those names should be used for payments. These policies must be in line with all the regulations applicable to the PSP. For natural person customers, the name recorded in the PSP’s systems should be the full name of the customer that was verified as part of CDD. For accounts held in joint names, the PSP should set out in its policy which names are to be recorded on its systems and which of those names should be used for payments. For legal entity customers (e.g. companies, partnerships), multiple names may exist such as registered legal name, trading name, “doing business as” name or commonly abbreviated name. The PSP should place preference on the registered legal entity name verified as part of CDD. For example:

||**Registered Legal Name**|**Trade Name/Doing Business As(DBA)**|
|---|---|---|
|Name|Eastern Finmark Corporation|Finmark or EFC|
|Purpose|The name given in the partnership agreement,<br>articles of incorporation or other documents. It<br>is used<br>when<br>communicating<br>with<br>the<br>government or other businesses, e.g. when<br>filingtax returns or buying property.|The name a business uses for advertising<br>and sales purposes that is different from<br>its legal name. A trade name can also be<br>referred to as a DBA.|

**‘Address’** refers to an address of the customer (the debtor) as verified or identified during CDD in accordance with the applicable laws and regulations by the debtor agent

<!-- page 8 -->

PSP. Address information should be sufficient to identify clearly the location of the party/parties for sanctions screening and AML/CTF monitoring. It should include country and other aspects of address in accordance with the resident country conventions such as city, state/province/municipality, street name, building number and building name, and postal code. Having only a post office (P.O.) box as an address should be avoided except where no alternative exists due to market practices/limitations and is supported by local regulations. Address should be fully structured, when possible, and at a minimum employ a hybrid structure (structured town and country name, but potentially unstructured for street name, building number, etc. due to local naming conventions).

When not governed via structured formatting in the payment message, using full country names as recognised by the United Nations<sup>10</sup> will improve clarity. ISO 3166 2- character country codes<sup>11</sup> may be used as a preferred approach for PACS008, PACS009 and PACS009COV, Swift MT103, MT202 and MT202COV and related structured messages for debtor/originator and creditor/beneficiary fields as an alternative to full country name. Multiple addresses may exist, e.g. registered address, place of business address, mailing address. For example:

||**Registered Address**|**Place of Business Address**|
|---|---|---|
|**Name**|Eastern Finmark Corporation|Eastern Finmark Angola Branch|
|**Address**|17 Lords Avenue, London, United Kingdom,<br>AC2V 5DV|Rua Cirilo da Conceo silva No.5, andar.<br>Postal 1111. Luanda Angola|
|**Purpose**|A registered office is the official address of an<br>incorporated company, association, or any<br>other legal entity. Generally, it will form part of<br>the public record and is required in most<br>countries where the registered organisation or<br>legal entityis incorporated.|A business address is the place where the<br>real activity of the company is carried<br>out, i.e. where the operations of the<br>company are planned, controlled,<br>managed, and executed.|

The PSP should use the address verified as part of CDD. It is recognised that value may be found in utilising the “most relevant” address. The PSP should set out in its policies and procedures which addresses are to be recorded in its systems, and which are to be verified and used for payments (recognising that if an address is deemed to be “more relevant” than another, that address should be verified given its heightened relevance). This includes managing situations where multiple account holders with different addresses may exist, in which case the address of the primary or first named account holder is likely to be sufficient.

These policies must be in line with all the regulations applicable to the debtor agent PSP, as well as, when applicable under a correspondent relationship, the requirements established by the intermediary agent PSP that will facilitate the settlement of the payment for the debtor agent PSP’s benefit.

Policies may also set out where a unique identifier code such as a BIC<sup>12</sup> or LEI is sufficient to identify the debtor where the debtor is an entity that can be identified appropriately without full name and address information.<sup>13</sup>

> 10 See <u>UN Member States list.</u>

> 11 <u>ISO 3166 Country Codes.</u>

> 12 In certain instances, the same BIC may be shared among multiple entities.

> 13 In developing their policies on usage of identifiers rather than names, FIs should consider industry publications such as the Payment Market Practices Group Global adoption of the LEI in ISO 20022 Payment Messages 2021.

<!-- page 9 -->

- B. Include **Name, Address,** and **Account number** of the creditor (the beneficiary or the payee), and ultimate creditor if applicable, to the fullest extent permitted by the relevant PMI. In the absence of an account number, a unique transaction reference number or similar code must be included. The inclusion of the address is strongly encouraged, represents best practice, and will facilitate faster processing, improve transaction monitoring quality, and reduce unnecessary requests for information (RFIs).

**‘Name’** refers to the name of the creditor (the beneficiary) as provided by the originator of the transaction (the debtor). The name will not be subject to verification and the PSP should pass on the name as supplied by its customer.

**‘Address’** refers to the address of the creditor as provided by the debtor (originator) of the payment transaction. Where possible, it should include country, state/province/municipality, city, street name, building number or building name and postal code in accordance with the resident country conventions. Having only a P.O. box as an address should be avoided except where no alternative exists. Creditor address should be passed on to the next PSP in the payment chain as supplied by the debtor and will not be subject to verification by the debtor agent PSP.

The debtor agent PSP should set out in its policy which creditor name(s) and address(es) should be requested from its customers (the debtor) for use in payment messages. These policies must be in line with the regulation of the applicable jurisdiction(s) of the PSP as well as the requirements established by the correspondent intermediary agent PSP, when applicable, that will facilitate the settlement of the payment for the debtor agent PSP’s benefit.

- C. **Implement controls to address “on behalf of” (OBO) payments.** An OBO payment is when the debtor agent’s customer is making payments on behalf of an “ultimate originator” or “ultimate debtor”. There are primarily two types of OBO payments: those made for the underlying customers of traditional corporate entities, e.g. multinationals with various subsidiaries with a centralised treasury department employing a payment factory function, and those made for businesses representing third parties, e.g. law firms. Such situations should be managed by the debtor agent PSP with regards to the CDD requirements as stated below, and identified by using the ultimate debtor and/or ultimate creditor fields of a payment message. Importantly, the concept of OBO payments should not be applied when the payment is “on behalf of” another PSP – this is a correspondent relationship and should be treated as such, as illustrated below.

Under the OBO scenario related to a payment factory function, the factory within the corporate entity pays or collects on behalf of other entities within the group. Prior to allowing corporate entities to make payments on behalf of other parties, these arrangements must be understood by the debtor agent PSP to ensure the OBO relationship is permissible under local regulation, e.g. regarding custodial or fiduciary relationships. In the scenario of a law firm or similar legal entity that often represents third parties, the transaction initiated by the legal entity (who is the customer of the law firm or similar legal entity) is on behalf of its customer, who is the ultimate debtor. The legal entity is not itself a PSP, but it is using its account with the debtor agent PSP to conduct a transaction on behalf of a third party who is not a customer of the debtor agent PSP.

<!-- page 10 -->

These scenarios are distinct to a situation where a PSP maintains another PSP as a customer, and processes transactions received from the customer PSP on behalf of its underlying customers. In this case, there is a clear “debtor agent PSP” who initiates the payment, which is then processed by the “intermediary agent PSP” who maintains the PSP as a customer (the relationship-owning PSP), and all roles and responsibilities as identified in these revised Standards should apply. This type of flow is not the same as an OBO scenario, and rather is akin to a correspondent relationship. Further, under such correspondent relationships, it is important to distinguish PSPs that are appropriately licensed and registered with the local regulatory authority to conduct payment services, versus legal entities that may be acting as a PSP without required licenses/registrations in the local market. For instance, a PSP with global operations may be licensed/registered in their home jurisdiction (among others), but may not have the required licenses in the local jurisdiction in which the payment account is held.

- D. In order to support payment transparency for the OBO scenarios identified above (e.g. in the case of the payment factory or the law firm), when the debtor agent PSP’s customer is making payments on behalf of an “ultimate debtor”, the debtor agent PSP should:

   - Undertake sufficient CDD on its customer to confirm to a reasonable degree that payments for OBO parties are consistent with the line of business/expected activity of the customer.

   - Set out in its policy what ultimate debtor/originator information should be provided by its customers, and clearly communicate those expectations to its customers.

   - To the extent identifiable from the customer instructions, and practically achievable given the message format used by the PMI, include the full name and address of the ultimate debtor in addition to that of the debtor agent PSP’s customer in the payment message. Information about the ultimate debtor may be more relevant for financial crime compliance purposes than customer information in this scenario. The name and address will not be subject to verification and the PSP should pass on the name and address as supplied by its customer.

   - Where neither ultimate debtor nor customer (i.e. debtor) information can be provided (due to limitations in the number of fields and/or their length) in the same payment message, the PSP should set out in its policy whether to provide information on the debtor, as detailed in sub-section (A.) above, instead of providing information on the ultimate debtor. These policies must be in line with the regulations of the applicable jurisdictions for the PSP as well as the requirements established by the correspondent intermediary agent PSP (when applicable) that will facilitate the settlement of the payment for the debtor agent PSP’s benefit (i.e. the relationship-owning PSP).

   - Be prepared to source and share additional information on the debtor or ultimate debtor to other PSPs in the payment chain when requested.

The debtor agent PSP should maintain a clear position in policy where they permit OBO transactions based on customer type and underlying business models. This will enable the PSP to embed appropriate controls for the oversight and monitoring of such OBO transactions, including whether the business model fits within expected OBO type payments and whether ultimate debtor information is provided to the PSP on a regular basis.

<!-- page 11 -->

## **_4. Intermediary agent PSPs_**

The intermediary agent PSP is responsible for:

- Ensuring compliance with its own local laws and regulations, including (if applicable) the rulebook for the PMI through which the intermediary agent PSP intends to facilitate settlement of the payment, as well as FATF Recommendation 16 to the degree permissible if there is a difference in requirements and recommendations.

- Maintaining risk-based policies and procedures to determine when to execute, reject or suspend a payment in line with the PSP’s applicable AML/CTF and sanctions compliance obligations.

- When applicable under a correspondent relationship, conducting full CDD on the PSP customer whose payments it processes, in line with correspondent banking due diligence principles<sup>14</sup> , and other PSP customer-related requirements as the relationshipowning PSP. This should include, on a risk-based approach:

   - confirming that the payment model as proposed by the PSP customer is executed correctly in practice; and

   - confirming that the use of distinct payment approaches or permitted exceptions (e.g. in pursuing bundled payments, collection agent models, or “goods or services” provisions) are in line with the policies established by the intermediary agent PSP as agreed at onboarding.

- Passing on complete information that is received within payment messages, to the fullest extent permitted by the relevant PMI, to the next PSP in the payment chain.

- • Monitoring, based on information provided in the payment message, its PSP customer’s payment activity to identify potentially suspicious activity or to enforce sanctions compliance, unless monitoring is not required by applicable regulations.

- Retaining a record of all the information received from the debtor agent PSP or, if applicable, the previous intermediary agent PSP now instructing the payment through the intermediary agent PSP.

Importantly, although the intermediary agent PSP may be responsible under applicable law for ensuring that the required fields have been completed for both the debtor and the creditor, the intermediary agent PSP is **<u>not</u>** responsible for:

- Conducting CDD on debtor or intermediary agent PSPs with whom the intermediary agent PSP does not hold a correspondent or similar relationship.

- Conducting CDD on any creditor agent PSP with whom the intermediary agent PSP does not hold a business relationship.

- Identifying, or otherwise conducting CDD on, the underlying customers of the debtor agent PSP, any other intermediary agent PSP or the creditor agent PSP.

- Identifying whether payments that it processes are bundled or to seek to unbundle such payments that it may learn are bundled.

- Determining if the debtor agent PSP or any intermediary agent PSPs not immediately previous in the payment chain have correctly applied the permissible criteria established by the relevant competent authority for bundled payments (e.g. “many-to-many” scenarios), for payments operating via a collection agent model, for payments considered as “goods or services”, or for any other payment types outside of the scope of payment transparency regulation.

> 14 See <u>Wolfsberg Financial Crime Principles for Correspondent Banking</u>

<!-- page 12 -->

## **_5. Creditor agent PSPs – beneficiary institutions/payee PSPs_**

The creditor agent PSP is responsible for:

- Ensuring compliance with its own local laws and regulations, including (if applicable) as a participant in the PMI through which the creditor agent PSP intends to facilitate settlement of the payment for its customer, the creditor.

- Maintaining risk-based policies and procedures to determine when to execute, reject or suspend a payment in line with the PSP’s AML/CTF and sanctions compliance obligations.

- Identifying, verifying, and conducting full CDD on its customer (the creditor), as well as related record keeping.

- Instructing the creditor on the appropriate usage of virtual reference number<sup>15</sup> compound naming when giving settlement instructions to counterparties, e.g. to ensure that when virtual reference numbers are allocated to specific parties, those counterparties do not replace the true account creditor (e.g. in merchant acquiring or collection on behalf of scenarios).

- Determining, based on the information available in the payment message, if the payments received by its customers represent potentially suspicious activity or violate applicable sanctions programmes.

The creditor agent PSP is **<u>not</u>** responsible for:

- Conducting CDD on the debtor, debtor PSP, or any intermediary PSPs, given that the creditor agent PSP is acting on behalf of the creditor.

- Determining if the debtor agent PSP or any intermediary agent PSPs in the payment chain have correctly applied the permissible criteria established by the relevant competent authority for bundled payments, for payments operating via a collection agent model, for payments considered as “goods or services”, or for any other payment types outside of the scope of standard payment transparency regulation.

## **Going forward**

In December 2019, the Group published a Statement on Effectiveness<sup>16</sup> that outlined what it believes are the key elements of an effective AML/CTF programme (The Wolfsberg Factors):

1. Complying with AML/CTF laws and regulations.

2. Providing highly useful information to relevant government agencies in defined priority areas.

3. Establishing a reasonable and risk-based set of controls to mitigate the risks of an FI<sup>17</sup> being used to facilitate illicit activity.

Complying with AML/CTF laws and regulation is a commitment that must apply to any provider of payment services. Today, payments can be originated by entities that are not banks, expanding the set of “gate-keepers” to the financial system. It is the debtor agent PSP originating the payment – bank or non-bank – that is uniquely positioned to ensure that the payment provides the maximum required level of transparency at its outset. Thus, the principal responsibility for ensuring payment transparency compliance begins with the debtor agent PSP.

> 15 A virtual reference number – also at times referred to as “virtual account number”, “virtual International Banking Account Number (vIBAN)”, “virtual identification number”, “virtual receivables number” or “virtual bank account” – is a reference number issued by a PSP to allow the tracking of incoming payments. A unique bank account may have multiple virtual reference numbers linked to it. A virtual reference number is typically linked to a unique bank account.

> 16 <u>The Wolfsberg Group – Statement on Effectiveness</u>

> 17 While “FI” is used in the original, PSP is appropriate in the context of this paper.

<!-- page 13 -->

Providing highly useful information to relevant government agencies is not possible if the payment message does not include basic data on debtor and creditor parties (and any intermediaries). Required information must be structured appropriately and verified when required by regulation. When lower levels of transparency are permitted under existing regulation, competent authority expectations on identifying suspicious activity or enforcing sanctions compliance must adjust. Intermediary agent PSPs, and to some extent creditor agent PSPs (the beneficiary institution), are often unable to meet monitoring and sanctions compliance expectations when legally permitted bundling, or collection agency models, or the application of “goods or services” provisions, can be initiated and settled with limited underlying information on the debtor and/or creditor as the necessary information is not present in the payment.

The challenges associated with payment transparency cannot be resolved solely by payment and compliance specialists within banks, but rather require agreement among all payments stakeholders – including competent authorities, the PMIs within their countries, and non-bank entities that provide payments – to understand how the increase in payment actors and associated payment methods redistributes accountability across the financial system in addressing financial crime risk.

The revised Wolfsberg Payment Transparency Standards, supplemented with the visual aid of payment diagrams (see <u>Appendix A) illustrating the complexity and associated transparency</u> challenges experienced by PSPs in today’s world, aim to build this consensus in line with an effective financial crime compliance programme.

<!-- page 14 -->

# **APPENDIX A: Payment Flow Diagrams**

As highlighted throughout these Payment Transparency Standards, the Group notes the fast-moving pace of payment innovation, with often blurring lines between when a payment starts and ends, and the multitude of actors that may be involved in moving funds. Payment chains are often highly intermediated, with cross-border payments broken down into a series of distinct domestic and cross-border transfers. For illustrative purposes, the Group has provided several non-exhaustive examples of how a payment, or a series of payments, may cross borders. The payment diagrams serve to highlight the challenges that confront PSPs and cover a range of scenarios, with varying levels of payment intermediation and payment actors involved in the movement of funds, as follows:

**Diagram 1 Person-to-person payment flow** : Cross-border payment between two individuals using two PSPs with no intermediaries.

**Diagram 2 Correspondent banking:** Cross-border payment via an intermediary agent PSP.

**Diagram 3 Payment processor** : A PSP processing card payments on behalf of its customers (merchants).

**Diagram 4 Money remittance** : Cross-border money remittances effected using an intermediary agent PSP, to be disbursed via local bank transfers to creditors.

**Diagram 5 Money remittance with cash pay-outs** <u>: Cross-border money remittances effected using a network of intermediary agent PSPs, to be disbursed to</u> creditors via cash pay-outs or local bank transfers.

This section will conclude with a summary of the payment transparency challenges (and limitations) that a PSP will face in such situations.

<!-- page 15 -->

# **Diagram 1 Person to person payment flow: Cross-border payment between two individuals using two PSPs with no intermediaries**

## **Summary of payment flow & payment transparency challenges:**

- **1** 1. An individual (debtor) in Country A needs to make a payment to an individual (creditor) in Country B.

**1** 1.

2. The debtor agent PSP (2) takes the funds from the debtor’s account and transfers them directly to the creditor agent PSP (3). The creditor agent PSP **2** (3) receives the transfer from the debtor agent PSP (2). To effect the cross-border payment, the debtor agent PSP and creditor agent PSP will either have a direct account relationship with each other or be connected as common members of a cross-border PMI.

**3**

3. **3** The creditor agent PSP credits the creditor’s account.

The transaction poses few payment transparency challenges, provided full details are submitted by the debtor and passed from debtor agent PSP to the creditor agent PSP.

<!-- page 16 -->

# **Diagram 2 Correspondent banking: Cross-border payment via an intermediary agent PSP**

## **Summary of payment flow & payment transparency challenges:**

1. A furniture shop (debtor) in Country A needs to make a single payment to its furniture supplier (creditor) in Country B. The debtor instructs its bank **1** (debtor agent PSP) to send money to the creditor in Country B. As the Debtor Agent and Creditor Agent do not share a direct relationsip, the debtor agent PSP (1), a local bank in Country A, takes the funds from the debtor’s account and instructs its intermediary agent PSP (2), or “IPSP” (2), in Country B to send the money to the creditor agent PSP (3).

- **2** 2. The single payment is made from intermediary agent PSP (2) to the creditor agent PSP (3). The creditor agent PSP (3) receives the single payment with full debtor information.

The transaction poses few payment transparency challenges, provided full details are submitted by the debtor and passed from the debtor agent PSP to the creditor agent PSP, via the intermediary agent PSP.

<!-- page 17 -->

# **Diagram 3 Payment Processor: A PSP processing card payments on behalf of their customers (merchants)**

## **Summary of payment flow & payment transparency limitations (permissible under FATF 16):**

Within this model, the transaction data resides within the card scheme. The two bundled transfers do not contain card scheme data and the PSPs in this scenario do not see the underlying customer details/transactions. Lower levels of payment transparency may be permitted under local regulations, as such transactions using a payment card will be viewed as transactions between a merchant and its end customers for the purchase of goods or services.

1. Card Issuers use their National Net Settlement Scheme to transfer in a bundle of all their customers’ transactions to the Card Scheme’s bank account, 1 IPSP (1). Card Issuers are repaid by the Card Holder’s bank account.

- 2.2 The Card Scheme transfers from their bank account at IPSP (1) the settlement of all funds from the Card Issuers to the Payment Processor’s disbursement bank, IPSP (2).

- 3 3. IPSP (2) disburses the required amounts to the individual merchant’s bank account with the creditor agent PSP. There is limited transparency in payment leg 3 in so far as the merchants receiving the payments, though not the debtors making the payments, are visible to the Intermediary Agent PSP.

Note: This illustrates a basic payment flow, it does not represent the end-to-end card scheme payment cycle.

<!-- page 18 -->

# **Diagram 4** **<u>Money remittance: Cross-border money remittances effected using an intermediary agent PSP to be disbursed via local bank</u> transfers to creditors**

**Summary of payment flow:**

**1** 1. Individuals (debtors) in Country A log onto their MSB account and enter their respective payment instructions to send money to named parties (creditors) in Country B. Each debtor funds the transaction with a bank transfer from their own bank (debtor agent PSP 1) via a single, domestic payment made from the debtor agent PSP (1) to the MSB who maintains an account with intermediary agent PSP (2), or “IPSP” (2). For the debtor agent PSP (1) and IPSP (2), the domestic payment may be subject to sanctions screening, depending on local regulations. The MSB has the underlying details received from its debtor/customer and will be aware that it is facilitating a cross-border remittance; thus, it needs to conduct sanctions screening and adhere to applicable regulatory requirements for a cross-border payment.

2. IPSP (2) makes a bundled payment to  IPSP (3), which is the MSB’s local disbursement bank in Country B. The bundled payment may be _a)_ an **2** aggregation of payments received from multiple debtors to be disbursed in Country B to the respective creditors, _b)_ treasury settlement effected by the MSB between the two countries, or _c)_ combination of _(a)_ and _(b)_ . Simultaneously, the MSB sends a payment data file with the names, bank and account numbers of the creditors and details of payment to IPSP (3) in Country B.

**Payment transparency challenge** : IPSP (2) and (3) do not know if the funds being transferred and received by them respectively are for _(a)_ , _(b)_ or _(c)_ . However, irrespective of the purpose of the funds transfer, the MSB in Country A is the customer of IPSP (2), and the underlying debtors of the MSB do not become the customers of IPSP (2) for the purpose of applicable laws and regulations. The same applies to IPSP (3), i.e. that the MSB in Country B is the customer of IPSP (3) and the underlying debtors of the MSB do not become the customers of IPSP (3). There is no requirement or expectation on IPSP (2) and (3) to unbundle the payment.

3. IPSP (3) receives the payment data file from the MSB to make individual payments to the respective creditor agent PSPs. The creditor agent PSP (4) **3** receives the single payment from IPSP (3) and credits the payment into the creditor’s bank account. While the final disbursement will be an individual ©The Wolfsberg Group 2023 18 Payment Transparency Standards

<!-- page 19 -->

payment to the creditor, the payment may be seen as domestic and not cross-border by creditor agent PSP (4), unless the final payment message clearly indicates that the debtor agent and/or IPSP (2) original account location was in Country A not Country B.

<!-- page 20 -->

**Diagram 5 Money remittance with cash pay-outs: Cross-border money remittances effected using a network of intermediary agent PSPs, to be disbursed to creditors via cash pay-outs or local bank transfers**

## **Summary of Payment Flows**

1. Individuals (debtors) in Country A log onto their MSB platform and enter their respective payment instructions to send money to named parties **1** (creditors) in Country B. Each debtor funds the transaction with a bank transfer from their own bank (debtor agent PSP). This is a single, domestic payment made from the Debtor Agent PSP to the MSB who maintains an account with the intermediary agent PSP “IPSP” 2. Similar to Diagram 4, for the debtor agent PSP and Intermediary Agent PSP (2), the domestic payment may be subject to sanctions screening depending on local regulations. The MSB who has the underlying details received from its debtor/customer and is aware that it is a cross-border remittance, it will need to conduct sanctions screening and adhere to applicable regulatory requirements for a cross-border payment.

2. The MSB receives the payment information from the respective debtors via its online platform, aggregates the payments with other funds going to **2** Country B and instructs its Bank (IPSP (2)) to send a bundled payment to its local disbursement bank, IPSP (4), in Country B. The bundled payment may be _a)_ an aggregation of payments received from multiple debtors to be disbursed in Country B to the respective creditors, _b)_ treasury settlement effected by the MSB between the two countries, or _c)_ combination of _(a)_ and _(b)_ . To make the cross-border payment, IPSP (2) sends a bundled payment via its correspondent bank, IPSP (3) in Country B. Note that the bundled payment sent by IPSP (2) may not be the same value as the bundled payment sent by the MSB to IPSP (4) – the bundled payment sent by IPSP (2) may be a separate value determined by IPSP (2) to best suit its operational, treasury forecasting, and/or foreign exchange needs.

The same payment transparency challenges presented in Diagram 4 apply to Diagram 5; compounded by the presence of an additional intermediary agent (IPSP (3)). Similar to Diagram 4, there is no expectation for the IPSPs to unbundle the payment, or regard the underlying debtors/customers of the MSB as customers of IPSP (2) and (4).

<!-- page 21 -->

3. IPSP (3) receives the bundled payment and makes a separate bundled payment to the MSB’s local disbursement bank, IPSP (4), in Country B. The **3** payment data is sent by MSB to IPSP (4) in Country B to facilitate the local disbursement of funds.

4. IPSP (4) reconciles the bundled payment received to the data received from the MSB and credits the respective creditors’ accounts held with the **4** creditor agent PSPs (5) and to the MSB agent’s bank, i.e. creditor agent PSP (6). With the funds credited into creditor agent PSP (6), the creditor will be able to go to MSB agent PSP (7) to pick up cash with the details received via their mobile phone. As the customer relationship is held with the MSB and not with the MSB agent (who is acting as the disbursement agent), the applicable laws and regulations and enforcing sanctions compliance will apply to the MSB. While the final disbursement will be an individual payment to the creditor, the payment may be seen as domestic rather than crossborder by creditor agents PSP (5) and (6), unless the final payment message clearly indicates that the debtor agent and/or IPSP (2) original account location was in Country A not Country B.

<!-- page 22 -->

# **Payment Transparency Challenges (and Limitations)**

As set out in the payment diagrams and described in the Standards, payments can be highly intermediated and involve different types of payment actors in the pursuit of faster and cheaper payments. These payment flows can pose varied payment transparency challenges to PSPs not least because of limitations in the information that each may receive. Those challenges (and limitations) impact how PSPs are able to fulfil their monitoring and sanctions compliance obligations, in accordance with the role(s) they play in the payment chain. Key payment transparency challenges and limitations include but are not limited to:

**_1._** Limited Payment Transparency: payment diagrams 4 and 5 highlight that only the debtor agent PSP, in that case the MSB, will have the full visibility of the underlying debtors/creditors, their respective addresses, and purpose of payment. For varying reasons (e.g. bundling of remittances, limitations in the local payment scheme to carry all the information received with a transfer), that underlying information is not made available to all the downstream PSPs for them to perform (or know they need to perform) sanctions screening on the transactions and conduct effective transaction monitoring. Furthermore, while the MSB can monitor and file Suspicious Activity/Transaction Reports (SARs/STRs) in its own jurisdiction, the crossborder risks may not be shared with the other parties in other jurisdictions involved in the payment chain, thereby impacting their ability to take appropriate risk mitigation measures. The competent authorities and law enforcement agencies in intermediary and receiving jurisdictions may also be unaware of the cross-border nature of the transaction.

**_2._** Bundled Payments: closely linked to Point 1, bundled payments (which occur for a number of reasons, e.g. treasury settlement, foreign exchange conversion, and operational and cost efficiency purposes) result in reduced payment transparency to the downstream PSPs. Intermediary PSPs may not know that they are processing a bundled payment and not all PSPs who do know will, or will choose to<sup>18</sup> , request and obtain the full underlying debtor/creditor information for them to monitor and sanction screen the transactions. Notwithstanding this and subject to applicable laws, PSPs should cooperate as fully as practicable with other PSPs in the payment process when requested to provide information about the parties involved.

**_3._** Ambiguity as to when a payment starts and ends: this is increasingly blurred as a single payment may be initiated in one jurisdiction by an individual to be sent cross-border, then bundled with other payments also to be sent cross-border via a series of domestic and correspondent type funds transfers. This is typically to achieve faster and cheaper payment settlement and is made possible by the breaking down of cross-border payments into domestic payments and disbursements processed using domestic PMIs, and a separate bundled cross-border payment **_._** As such, it is challenging for IPSPs to determine if the intent of the payment they are processing is domestic or cross-border, bundled or treasury (or both) when the IPSPs do not have full visibility of the underlying creditor/debtors. This limitation should be reflected, and calibrated, into supervisory expectations and subsequent examinations.

4. Multiple PSPs/types of PSPs involved in the movement of funds: the multiple PSPs and the different business models may present heightened financial crime risks if payment transparency obligations, and associated compliance requirements, are not well understood and undertaken by each PSP. Each PSP in the payment chain will need to meet, and be held accountable for, their regulatory obligations depending on the role that they play in the payment chain. Note that PSPs are **<u>not</u>** responsible for conducting CDD on debtors/creditors with whom they do not have a customer relationship e.g.

> 18 The decision to screen the underlying debtors/creditors should be determined by the PSPs, on a risk-based approach, based on the role that they play in the payment chain. ©The Wolfsberg Group 2023 22 Payment Transparency Standards

<!-- page 23 -->

intermediary agent PSPs are not responsible for performing CDD on the debtors/creditors (who are customers of the debtor agent PSP and creditor agent PSP respectively). This distribution of accountability across all PSPs in the payment chain will need to be reflected, and calibrated, into supervisory expectations and subsequent examinations.
