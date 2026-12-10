---
document_id: g18-028
title: 'FSB — Format for Incident Reporting Exchange (FIRE): Final report (April 2025)'
group: G18
group_title: Operational Resilience, Technology & Third-Party Risk
also_in:
- G14
source: Financial Stability Board
regulator: FSB
jurisdiction: GLOBAL
doc_type: standard
tier: 1B
status: in-force
effective_date: '2025-04-15'
licence: public
source_url: https://www.fsb.org/uploads/P150425-1.pdf
format: pdf
page_count: 71
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 7c82d86c9ffd03162ce17854a7349661608400ee85bc0ad43db663602e816c92
converter: pymupdf4llm/2.0
tags:
- cyber
- fsb
- g18
- global
- standard
---

# FSB — Format for Incident Reporting Exchange (FIRE): Final report (April 2025)

> **Publisher:** Financial Stability Board · **Jurisdiction:** GLOBAL · **Type:** standard · **Tier:** 1B · **Status:** in-force · **Date:** 2025-04-15  
> **Source:** <https://www.fsb.org/uploads/P150425-1.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 71 · **Original:** [g18-028-fsb-format-for-incident-reporting-exchange-fire-final-report.pdf](../originals/g18-028-fsb-format-for-incident-reporting-exchange-fire-final-report.pdf)  
> Common data elements and phases for operational/cyber incident reports to authorities (XBRL taxonomy v1.0.1); basis for UK PS26/2 and other national regimes

---

<!-- page 1 -->

Format for Incident Reporting Exchange (FIRE) Final report

15 April 2025

<!-- page 2 -->

The Financial Stability Board (FSB) coordinates at the international level the work of national financial authorities and international standard-setting bodies in order to develop and promote the implementation of effective regulatory, supervisory and other financial sector policies. Its mandate is set out in the FSB Charter, which governs the policymaking and related activities of the FSB. These activities, including any decisions reached in their context, shall not be binding or give rise to any legal rights or obligations.

Contact the Financial Stability Board

Sign up for e-mail alerts:  www.fsb.org/emailalert Follow the FSB on X/Twitter:  @FinStbBoard E-mail the FSB at:  fsb@fsb.org

Copyright © 2025 Financial Stability Board. Please refer to the terms and conditions

<!-- page 3 -->

# Table of Contents

|Executive summary  … 1|
|---|
|Introduction  … 2|
|Scope of FIRE  … 3|
|Development of FIRE  … 4|
|Organisation of this document … 5|
|Guidance for implementation  … 5|
|Structured data model  … 6|
|Foundational elements for FIRE reports  … 8|
|Institution-initiated reporting  … 9|
|1. Reporting Details  … 11|
|1.1.<br>Reporting Entity  … 11|
|Entity Type  … 12|
|Country of Entity  … 13|
|1.2.<br>Receiving Entity  … 13|
|Example 14|
|1.3.<br>Contact Details  … 16|
|2. Incident Details  … 17|
|2.1.<br>References  … 17|
|2.2.<br>Incident  … 18|
|Report phase and incident status  … 19|
|Incident title and description  … 22|
|Incident type  … 22|
|Incident artefact(s)  … 24|
|Incident discovery method  … 24|
|Incident reporting trigger  … 24|
|Estimated resolution timeframe  … 26|
|2.3.<br>Change(s) since Previous Report  … 27|
|2.4.<br>Date / Time Markers  … 28|
|3. Impact Assessment  … 29|
|3.1.<br>Severity Rating  … 30|
|3.2.<br>Affected Parties  … 31|

<!-- page 4 -->

|3.3.<br>Services and Resources  … 33|
|---|
|Customer / Consumer Base  … 35|
|Affected Transactions  … 36|
|Resources … 37|
|3.4.<br>Impact  … 38|
|Geographic Spread  … 40|
|4. Incident Closure  … 41|
|4.1.<br>Cause  … 41|
|4.2.<br>Lessons  … 43|
|4.3.<br>Supplemental Documentation  … 44|
|Annex A: Standardised Field Types  … 47|
|Annex B: Reporting Phase Optionality for Institution-Initiated Reporting  … 48|
|Annex C: Incident Type … 52|
|Annex D: Incident Discovery Method  … 53|
|Annex E: Standardised Severity  … 54|
|Annex F: Service Disruption Type  … 55|
|Annex G: ISO 20022 Business Areas  … 56|
|Annex H: Resource Type  … 57|
|Annex I: Resource Properties  … 58|
|Annex J: Financial Impact Scale  … 59|
|Annex K: Operational Impact Scale  … 60|
|Annex L: Reputational Impact Scale  … 61|
|Annex M: External Impact Scale  … 63|
|Annex N: Cause Type  … 64|
|Annex O: Origin  … 67|

<!-- page 5 -->

# Executive summary

Since 2017, the Financial Stability Board (FSB) has underscored the threat of cyber incidents to the stability of the financial system. Effective incident response and recovery are crucial to mitigating financial stability risks. The FSB is working to identify and address weaknesses that could exacerbate such shocks.

Incident reporting is a key mechanism for financial authorities to monitor disruptions within regulated entities. Differences in reporting approaches across jurisdictions result in fragmented requirements and coordination challenges. Greater harmonisation of regulatory reporting supports firms’ efficient incident response and recovery, as well as effective supervision and cooperation among authorities. The Format for Incident Reporting Exchange (FIRE) aims to promote common information elements for incident reporting while allowing for flexible implementation practices. Authorities can choose the extent to which they adopt FIRE and leverage its features and definitions to promote convergence and facilitate translation between existing frameworks.

FIRE is designed to cover operational incidents, including cyber incidents, and extends beyond the FSB’s previous work on cyber resilience. It provides a set of common information items for reporting incidents but does not define common reporting triggers, deadlines, or mitigation approaches. The design focuses on financial sector participants’ reporting to authorities and is flexible to enable regulated entities to leverage FIRE in their relationships with service providers. FIRE’s features support flexibility for authorities that adopt the format in full or in part. Of the 87 information items defined, 39 are optional, allowing authorities to decide which to implement based on their needs. Authorities can customise the baseline view of reporting phases, while remaining mindful not to compound operational challenges. They can choose to provide additional specifications for unstructured fields. Moreover, field names and permissible input can be adjusted to support local language needs while maintaining conceptual equivalence. An entity that chooses to fully align with FIRE should include all essential information items, meet baseline optionality requirements, use compatible field types, and adhere to enumerated lists. Partial implementation may still offer some coherence and interoperability benefits.

To facilitate adoption of FIRE globally, the FSB is also publishing a data model using the Data Point Model (DPM) method, which allows for machine-readable versions of FIRE such as in eXtensible Business Reporting Language (XBRL). A machine-readable format enhances the efficiency, accuracy and transparency of incident reporting, enabling financial authorities to collect data that is consistently defined across entities and jurisdictions and to support the analysis and monitoring of risks. DPM also facilitates interoperability and flexibility between different systems and software, enabling seamless data exchange. The FSB will hold a workshop with industry and authorities two years after FIRE is finalised (e.g. in 2027) to take stock of their experiences with FIRE, including implementation challenges.

<!-- page 6 -->

# Introduction

Since 2017, the FSB has highlighted the threat of cyber incidents to the stability of the financial system and began identifying and addressing weaknesses and inefficiencies that could exacerbate such shocks. Efficient and effective response to and recovery from incidents is essential to limiting related financial stability risks. Greater harmonisation of regulatory reporting supports the effective supervision of financial institutions and facilitates cooperation and coordination amongst authorities in monitoring and addressing these risks.

Incident reporting is considered one of the primary mechanisms used by financial authorities to maintain visibility of disruptions occurring with their regulated entities, and in line with their individual mandates. However, approaches to incident reporting have developed independently over time, leading to fragmented reporting requirements and coordination challenges across authorities and across jurisdictions.

FIRE was developed in consultation with private sector participants. The process included a Discovery Phase to identify commonalities in incident reporting needs and a Design Phase to develop the components of FIRE. A Testing Phase was conducted to validate the design and robustness of FIRE using different incident types and scenarios. A workshop is planned for 2027 to review experiences and determine the need for revisions.

FIRE is an approach to promote common information elements and requirements for incident reporting, whilst remaining flexible to a range of implementation practices. It builds on the FSB report on a possible way forward for developing FIRE<sup>1</sup> and aims to address individual authorities’ information requirements and the most pronounced practical issues in firms’ reporting of incidents. FIRE does not set direct requirements on firms, and the FSB will not collect incident reports. Rather, in order for FIRE to be usable, it would require implementation by individual authorities, or for the authority to indicate it accepts FIRE-aligned reports. Authorities could decide the extent to which they wish to adopt FIRE, if at all, based on their individual circumstances. For instance, authorities could consider leveraging a subset of the features or definitions, which would promote a limited form of convergence. Even if not adopted by a single jurisdiction, FIRE could serve as a common format for financial institutions to map against a range of reporting requirements and assist in translating between existing frameworks.

During the FSB’s work on cyber incident reporting,<sup>2</sup> three distinct reporting types were identified, for which the respective information requirements have been reflected in this format:

- **institution-initiated reporting** , triggered when an incident meets the reporting criteria of one or more financial authorities or when reported voluntarily, and includes initial, intermediate, and final reporting associated with end-to-end incident lifecycle;

- **authority-initiated reporting** , where incident information is reported after a request from one or more authorities to better understand the effects of a sector-wide incident; and

> 1  FSB (2023a), _<u>Format for Incident Reporting Exchange (FIRE): A possible way forward</u>_ <u>, April.</u>

> 2  FSB (2023b), _<u>Recommendations to Achieve Greater Convergence in Cyber Incident Reporting</u>_ <u>, April</u>

<!-- page 7 -->

- **periodic reporting** of incident-related information gathered from regulated institutions on a regular basis (not event driven).

Given that institution-initiated reporting is the most prevalent type of reporting and poses the greatest operational challenges for financial institutions, the FIRE design has focused on defining common information items for institution-initiated reporting.

The FIRE design is limited to a set of common information items for reporting incidents. It does not define common reporting triggers, reporting deadlines, mitigation approaches or other aspects of cyber incident response and recovery.

In addition to designing a ‘human-readable’ format, a data model of FIRE has been developed to maximise flexibility and interoperability using the language-agnostic DPM<sup>3</sup> method. This data model enables creating machine-readable versions of FIRE by anyone, such as the one encoded using XBRL that forms part of this package. FIRE provides flexibility to authorities to either leverage the pre-developed XBRL taxonomy (e.g. by requiring xBRL-CSV submissions) or FIRE incident reports in a different reporting language.

## Scope of FIRE

The design of FIRE covers reporting of operational incidents (inclusive of cyber incidents), primarily from financial institutions to financial authorities.<sup>4</sup> Previous FSB stocktakes identified that many authorities do not have a different approach or reporting mechanism for cyber incidents specifically. Rather, many frameworks treat cyber incident reporting as part of broader operational incident reporting. For that reason, the scope of FIRE extends beyond the FSB’s previous work on cyber resilience.

To establish the boundary for incident types and underlying causes within the scope of FIRE, three additional terms and associated definitions are provided in **Table 1** to complement equivalent cyber terminology found in the FSB Cyber Lexicon.<sup>5</sup>

**Table 1: Additional terms and associated definitions**

|**Term**|**Definition**|
|---|---|
|**Operational**|Relating to people, processes, information,_information systems_, facilities,<br>or external dependencies used to deliver one or more activities, functions or<br>services.|
||Source: Adapted from BCBS and Joint Forum|
|**Operational event**|Any observable occurrence or change of a particular set of circumstances<br>within the_operational_domain. Operational events sometimes provide<br>indication that an_operational incident_is occurring.<br>Source: Adapted from ISO and NIST (definition of “Event”)|

> 3  ISO 5116. See for more information International Standards Organization (ISO), ISO/TC 68, “What is DPM”.

> For a more detailed description of the relationships between the core concepts outlined in this paragraph, see Annex B of FSB (2023c), _<u>Cyber Lexicon: Updated in 2023</u>_ <u>, April.</u>

> 5  FSB (2023c).

<!-- page 8 -->

**Operational incident** An _operational event_ that has been determined to have an adverse impact on an entity prompting the need for response and recovery. Source: Adapted from NIST CSF (definition of “Cybersecurity Incident”)

The relationship between these terms is illustrated in **Figure 1** . The figure interrelates these terms to the concept of a ‘reportable operational incident’, which represents a varying subset of operational incidents that trigger individual reporting obligations.

Detailed reporting by non-financial institutions is not within the primary scope of the FIRE design, but sufficient flexibility is present in the **Figure 1: Operational terminology** design for possible use by non-financial institutions and authorities in individual jurisdictions.

Financial institutions could also choose to leverage FIRE in their relations with thirdparty service providers independently from any authorities’ decision to implement. They may agree with their (chain of) service providers that the latter use FIRE for their reporting to the institution of any operational incidents that impact their ability to deliver agreed-upon services or other obligations.<sup>6</sup>

Source: ISO/TC 68

## Development of FIRE

The development of FIRE took place over several phases, spanning an 18-month period of collaborative effort between public and private sector participants.

Following its initial mobilisation to identify resources with representation from FSB member authorities and industry, the working group initiated a Discovery Phase to identify incident reporting needs based on stakeholder feedback and to determine the pre-requisites and feasibility of FIRE. An information-gathering exercise was conducted to determine the level of support for individual information items, so as to build consensus on those items and to gain a clearer view of estimated effort and complexity to carry out the project.

Having demonstrated sufficient consensus and feasibility to meet the working group objectives, the project entered its Design Phase to develop the components of the FIRE concept. The design effort was divided in two: over 80% of the information items were estimated to require little or intermediate design effort (collectively, ’low-effort’ information items), while the remaining information items were considered to require ’significant effort’. The former were taken to the design stage immediately, while the design of the significant-effort information items involved

> 6  FSB (2023d), _<u>Final Report on Enhancing Third-party Risk Management and Oversight – A Toolkit for Financial Institutions and Financial Authorities</u>_ <u>, December, section 3.3.</u>

<!-- page 9 -->

multiple rounds of virtual workshops between authority and industry participants to deepen mutual understanding of the design requirements.

In parallel with the design work, a comparative exercise was performed against several existing and prospective domestic or regional incident reporting frameworks to identify possible needs for adjustments or inclusion of further information items in the FIRE design.

## Organisation of this document

The FIRE format is described within this document using the following structure:

- A section detailing the format for institution-initiated reports, containing:

   - Multiple sub-sections grouped by information items with common purpose (as shown in **Figure 4** for institution-initiated reporting).

   - Tables with accompanying text describing each information item, their purpose, syntax, rules or constraints, and at least one example.

   - A colour code for each information item, identifying whether the item is **essential** (reddish orange) and therefore to be included within local implementations, or **optional** (light yellow) where there is optionality for inclusion.

- Supporting annexes contain details of optionality per reporting phase ( **Annex B** ) and reference tables for specific information items ( **Annexes C-O** ).

## Guidance for implementation

The design of FIRE includes several features to support flexibility for authorities whilst still achieving an aligned outcome:

- **Information items** : Of the 87 information items defined within FIRE, 39 items are not marked as ‘essential’ in any reporting phase and therefore authorities may decide which (if any) of these additional information items they wish to implement based on their particular circumstances.

- **Reporting phases** : FIRE defines a baseline view of the reporting of individual information items against each reporting phase. Where an information item is marked as ‘optional’ in a reporting phase, authorities can decide to make it ‘essential’ in line with their reporting needs. However, in line with the FSB’s Recommendations for Cyber Incident Reporting, care should be taken not to compound the operational challenges that reporting entities already face at the outset of incidents.<sup>7</sup>

- **Language customisation** : Authorities can adjust names and definitions of information items, as well as associated taxonomies, to support local language needs or pre-

> 7  FSB (2023b), Recommendation 4.

<!-- page 10 -->

existing terminology within their jurisdiction. However, if authorities wish to maintain alignment with FIRE, adjusted content must retain conceptual equivalence with the content of this document.

- **Supplemental guidance for unstructured fields** : Several information items within the FIRE format make use of short or long text fields which do not have any constraints on usage, aside from field length. Authorities may include supplemental guidance on the nature of the descriptive information they wish to receive through these information items.

To achieve greater convergence yet flexible outcomes, the FIRE design provides flexibility within a lower and upper bound of available options. That said, an entity that chooses to fully align with FIRE should:

- include all essential information items;

- generate and/or collect incident reports that meet (or exceed) the baseline optionality requirements across all reporting phases;

- implement information items within FIRE using the same or compatible field types;

- use the enumerated lists as defined within FIRE (or subsets thereof); and

- not include additional information items not contained within the FIRE design, as these introduce local specificities and exacerbate the challenges faced by reporting entities.

Implementations that adhere to only a subset of these alignment pre-requisites may still achieve a degree of coherence and interoperability with other FIRE-aligned solutions but forego the full benefits of convergence.

Given the sensitive nature of the information that can be included in the FIRE reports (e.g. critical infrastructure details, IP addresses, critical vulnerabilities, etc.), authorities should ensure that reports are processed, stored and (if applicable) forwarded with the same level of protection as they do with other sensitive information they receive from financial institutions and other authorities. Ensuring institutions that authorities will protect the information they receive with adequate measures to protect its confidentiality would help to reduce concerns from financial institutions regarding this aspect.

## Structured data model

FIRE is a standardised reporting format designed to streamline incident reporting. To promote implementation, the FSB is providing a structured representation of the FIRE format in DPM 1.0. through a technical annex. This annex also contains a sample taxonomy in XBRL based on the DPM model, offering insights into developing machine-readable incident reporting solutions that align with FIRE.

DPM is a data centric method for organising business terms and concepts hierarchically (see **Figure 2** ). It presents data in various reporting scenarios derived from the underlying legal requirements in a business friendly and non-technical manner. DPM bridges the

<!-- page 11 -->

communications gap between business and IT by providing a necessary common understanding. Business concepts are specified in the DPM according to formal rules required by IT specialists, while remaining manageable by policy experts and other data users.

**Figure 2: Decomposition of a business term (data point) with DPM method**

Source: ISO/TC 68

The DPM method provides a precise, complete and unambiguous definition of terms and concepts. This enables building logical structures of information requirements (such as messages, tables, data sets or cubes) based on underlying business dictionaries that can be understood by both business and technical users. Developed through cooperation between European stakeholders, DPM is now contained in ISO 5116 and is used by various national and international regulators.<sup>8</sup>

XBRL is a standard for digital reporting of financial, performance, risk and compliance information. It is a freely licensed, open standard available to all.<sup>9</sup>

The provided XBRL taxonomy is an example. If implemented by a national authority, this taxonomy would facilitate reporting by entities in formats such as XBRL-XML or xBRL-CSV. Some jurisdictions already have existing XBRL-based reporting mechanisms, while others may choose to use different methods for implementation.

As part of the final publication, the following technical supporting standards will also be published along with the FIRE reporting requirements:

- **DPM Data Dictionary:** This is the data dictionary providing the structured representation of the data required for FIRE reporting.

> 8  Cf. Eurofiling (2021), DPM published as ISO 5116 standard, August. 9 <u>XBRL International website</u>

<!-- page 12 -->

- **Validation rules:** Validation rules are tests to be applied to reported data to check its consistency. If the result of a validation rule to a set of data is true, the data reported is consistent according to that rule. If the result is false, the reported information presents an inconsistency that should be checked or corrected.

- **XBRL taxonomy:** FIRE report with XBRL tagging to support the report submission.

There are a variety of XBRL tools – both open source and enterprise-wide – available for institutions to facilitate the validation and creation of XBRL reports.<sup>10</sup>

In its simplest form, an Excel plug-in could provide the FIRE template, and after updating, it could run the validation rule along with the generation of the submission-ready XBRL file. Institutions can explore various software solutions that meet their specific needs, including open-source options, to effectively manage their XBRL reporting requirements.

## Foundational elements for FIRE reports

Underpinning every information item defined within the FIRE format are 16 base field types (described in Annex A), which set out default syntax rules in line with relevant international conventions or standards.

To facilitate common interpretation between reporting and receiving entities, the format defines the following information items that do not relate directly to the incident being reported, but identify the nature of the information being exchanged:

- **Versioning** : describes the version of the FIRE format being used to describe the incident, such that sender and recipient(s) understand which version this report conforms to.

- **Report type** : describes the type of incident report being exchanged. Only institutioninitiated is implemented in Version 1.0.

- **Report language** : a combination of up to three information items is used to describe the language localisation for the information items and underlying definitions, by combining language codes (e.g. “en” for English) with country codes (e.g. “GB” for Great Britain). Further language customisation is optionally possible through use of custom tags, which allow local implementers to specify their own label variants from the language default.

- **Report currency** : describes the currency used for all monetary references within the report

> 10  The certified tools & software can be found on the XBRL International website.

<!-- page 13 -->

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**FIRE version**|Version of FIRE<br>format that<br>message is<br>conformant with|Decimal|**Syntax**<br>•<br>Represented by a decimal number, with at least<br>one decimal place<br>**Validation**<br>•<br>Must be greater than zero<br>**Example**(fictitious)<br>•<br>_1.0_|
|**FIRE report**<br>**type**|Type of FIRE<br>incident report,<br>which determines<br>the fields<br>contained within<br>the rest of the<br>message|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list with one of the<br>following values:<br>`o`<br>Institution-initiated<br>**Example**(fictitious)<br>•<br>_Institution-initiated_|
|**FIRE report**<br>**language**<br>**code**|Language used<br>by report to<br>support<br>localisation|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list from ISO 639 language<br>codes values<sup>11</sup><br>**Example**<br>•<br>_en_|
|**FIRE report**<br>**language**<br>**country**|Country variant of<br>language used to<br>report to support<br>localisation|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list from ISO 3166 alpha-2<br>encoding country codes<sup>12</sup><br>**Example**<br>•<br>_GB_|
|**FIRE report**<br>**language**<br>**customisation**|Identifier for<br>optional label<br>customisations<br>used in report (as<br>specified by local<br>implementer)|Text (short)|**Example**<br>•<br>_BoE (to indicate that this is a version of FIRE with_<br>_BoE custom labels)_|
|**FIRE report**<br>**currency**|Currency used<br>within report for all<br>monetary<br>references|Text (short)|**Syntax**<br>•<br>Selected single currency from enumerated list of<br>alphabetic codes as defined in ISO 4217<sup>13</sup><br>**Example**<br>•<br>USD|

## Institution-initiated reporting

Institution-initiated reporting represents the vast majority of incident reporting implementations. Although specifics vary, the underlying premise for institution-initiated reporting remains the

> 11  ISO (2002), _<u>ISO 639 Language code</u>_

> ISO (2020), _<u>ISO 3166 Country codes</u>_

> ISO (2015), _<u>ISO 4217 Currency codes</u>_

<!-- page 14 -->

same, i.e. an entity experiences an incident and elects to report it voluntarily or, depending on the circumstances, the incident triggers a reporting obligation to one or more receiving entities.

The nature of the information flows is **event-driven** , and **unidirectional** from reporting entity to receiving entities (as shown in **Figure 3** ). Depending on individual reporting requirements of each receiving entity, more than one incident report may need to be issued for the same incident. **Figure 3: Institution-initiated reporting**

**Figure 3: Institution-initiated reporting**

The information requirements for institution-initiated reporting are grouped into four distinct collections (as shown in **Figure 4** ), with the following characteristics:

- **Reporting Details** : _who issued the report, and to whom?_

- **Incident Details** : _what happened / is happening?_

- **Impact Assessment** : _what are the negative effects?_

- **Incident Closure** : _what caused the incident, and what remedial action(s) will be taken?_

Collectively, these information items provide receiving entities with the necessary information to understand incidents as they evolve and to act accordingly.

<!-- page 15 -->

**Figure 4: Breakdown of information item grouping for institution-initiated reporting**

|**1. Reporting Details**|**2. Incident Details**|**3. Impact Assessment**|**4. Incident Closure**|
|---|---|---|---|
|1.1 Reporting Entity|2.1 References|3.1 Severity Rating|4.1 Cause|
|1.2 Receiving Entity|2.2 Incident|3.2 Affected Parties|4.2 Lessons|
|1.3 Contact Details|2.3 Change(s) since|3.3 Services and|4.3 Supplemental|
||Previous Report|Resources|Documentation|
||2.4 Date / Time Markers|3.4 Impact||

# 1. Reporting Details

The information items associated with the reporting entity describe:

- (i) attributes related to the reporting entity;

- (ii) details of which receiving entities should be in receipt of this report instance; and

- (iii) contact information for individuals at the reporting entity whom receiving entities may contact regarding the incident, if required.

## 1.1. Reporting Entity

These information items contain basic referencing and classification fields for the reporting entity. Apart from the **entity name** and **ultimate parent name** , which reflect the entity’s legal or most commonly used designation (and that of its parent), the remaining items are structured to support analysis across the reporting entity data set by receiving entities.

Two information items are defined with respect to unique entity identifiers:

- **global identifier(s)** : where reporting information may be shared across recipients, global recognised identification schemes such as LEI codes (as defined in ISO 174421:2020<sup>14</sup> ) provide a mechanism to reconcile reports for the same entity irrespective of where FIRE is implemented. However, as use of any given global identification scheme may not be universal, flexibility needs to be provided both in terms of discretion to implement, and in how the information item may be populated by reporting entities.

- **local identifier(s)** : In some jurisdictions and supranational structures, pre-existing identification schemes are already in use to uniquely identify reporting entities. The reporting entity would include the name of the scheme(s) and corresponding identifier(s) as defined by the relevant receiving entities.

> 14  ISO (2020), _<u>ISO 17442-1:2020 Financial services – Legal entity identifier (LEI) Part 1: Assignment</u>_

<!-- page 16 -->

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**entity name**|Name of entity<br>that has submitted<br>the report (e.g.<br>formal legal name<br>or most commonly<br>used designation)|Text (short)|**Example**(fictitious)<br>•<br>_Megabank Inc._|
|**global**<br>**identifier(s)**|Unique and<br>globally consistent<br>identifier for each<br>entity|Array (key-<br>value)|**Syntax**<br>•<br>Array of (one or more) Text (short) pairs in the form<br>[name of identifier, value of identifier]<br>**Validation**<br>•<br>If "LEI" identifier is used, enforce validation rules for<br>unique 20 alphanumeric character code in line with<br>ISO 17442-1:2020<br>`o`<br>Numbers 1-4 always show the ID of the LOU<br>that issued the LEI.<br>`o`<br>Numbers 5-6 always have a value of 0.<br>`o`<br>Numbers/Letters 7-18 are unique to each<br>entity.<br>`o`<br>Numbers 19-20 are for verification purposes.<br>•<br>If "" (blank / no identifier), free text allowed<br>**Examples**(fictitious)<br>•<br>_LEI, 123400ABC123DEF45699_<br>•<br>_, <free text>_|
|**local**<br>**identifier(s)**|Unique<br>identifier(s) for the<br>reporting entity<br>used locally within<br>the jurisdiction of<br>the receiving<br>entity|Array (key-<br>value)|**Syntax**<br>•<br>Array of (one or more) Text (short) pairs in the form<br>[name of identifier, value of identifier]<br>**Validation**<br>•<br>If "" (blank / no identifier), free text allowed<br>**Example**(fictitious)<br>•<br>_FRN, 1234567_<br>•<br>_ABI, 11111_<br>•<br>_, <free text>_|
|**ultimate**<br>**parent name**|Name of the<br>ultimate parent<br>undertaking of the<br>group to which the<br>reporting entity<br>belongs, where<br>applicable|Text (short)|**Example**(fictitious)<br>•<br>_MegaGroup_|

### _Entity Type_

To support the ability to examine a subset of reporting data based on the nature of the reporting entity, an information item capturing **entity type** has been included with the format. In terms of design, although a variety of existing industry classification schemes were considered as potential reference points to support enumeration (e.g. ISIC, NAICS), none were judged to be

<!-- page 17 -->

suitable matches. In addition, many jurisdictions already have entity type definitions codified within local laws and regulations, with uses spanning well beyond incident reporting.

Therefore, the approach taken for entity type is similar to entity identifiers, with full discretion provided on the schema used, and the relevant enumeration(s) selected from that schema. This method supports the use of multiple schemas in line with individual implementer needs and offers both backwards and forwards compatibility with existing and future schemas.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**entity type(s)**|Specifies type of<br>entity in<br>accordance with<br>chosen schema(s)|Array (key-<br>value)|**Syntax**<br>•<br>Array of (one or more) Text (short) pairs in the form<br>[name of schema, selected enumeration]<br>**Validation**|
||||•<br>If "" (blank / no schema), free text allowed|
||||**Example**(fictitious)<br>•<br>_Schema1, EntityType1_|
||||•<br>_Schema2, EntityTypeA_|

### _Country of Entity_

To support incident reporting to receiving entities across jurisdictions, the domicile of the reporting entity is captured using the **entity country** information item (affected locations are captured separately under _impact geographic spread_ ). To underpin this item, the ISO 3166 Country Codes standard is leveraged, specifically the widely-used **alpha-2** two-letter country codes (e.g. internet country code top-level domains). This option has the benefit of brevity, and optimised encoding length, but may not be immediately discernible by a human reader.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**entity country**|Country in which<br>reporting entity is<br>domiciled|Enumerated|**Syntax**<br>•<br>Text (short) based enumerated list country codes<br>using on ISO 3166 alpha-2 encoding|
||||**Example**|
||||•<br>_ES_|

## 1.2. Receiving Entity

This section is designed to enable several scenarios related to the delivery and routing of incident reports:

- The **recipient identifier(s)** information item enables the reporting entity to send the same incident report to multiple receiving entities simultaneously, thereby driving oneto-many efficiencies. This item can also support cross-authority arrangements that centralise receipt of incident reports, for onward distribution. However, this process requires that all receiving authorities are at the same stage in the incident reporting

<!-- page 18 -->

lifecycle (see _incident status_ in Section 2.2). Upon receipt, the receiving entities would be aware of all other entities that had also received the same incident report from the reporting entity. Where FIRE-aligned solutions are being used to facilitate incident reporting within the supply chain to financial institutions, a third party may elect to send either (i) individual incident reports with custom content to specific external end users, or (ii) transmit a broad-based incident report to all or part of its user base, using the free-text option within this information item to identify a particular cohort.

- The **recipient history** information item is used to show the entities that have previously received reports regarding the same incident, but not the current incident report instance being issued. This item could be used to send an initial incident report to an additional receiving entity whose reporting trigger comes into effect later in the incident lifecycle.

- The **onward forwarding** information items are not exposed to reporting entities. Instead, the items provide a facility for a receiving entity to forward an incident report to other entities who have not been informed of the incident directly (assuming appropriate information sharing arrangements are in place).

### _Example_

||**Scenario steps**|**Receiving Entity information items**|
|---|---|---|
|**1**|An initial incident report is sent to authority AAA.|recipient identifier(s): AAA|
|**2**|The initial incident report is subsequently communicated to<br>authority BBB by the reporting entity.|recipient identifier(s): BBB<br>recipient history: AAA|
|**3**|Both authority AAA and BBB receive the same intermediate<br>report concurrently from the reporting entity.|recipient identifier(s): AAA, BBB<br>recipient history: AAA, BBB|
|**4**|Authority AAA has an information sharing arrangement with<br>authority CCC and forwards the intermediate report from Step<br>3. CCC knows that they are receiving this report from AAA and<br>not from the reporting entity, as they are not listed in recipient<br>identifier(s) information item.|recipient identifier(s): AAA, BBB<br>recipient history: AAA, BBB<br>forwarding sender: AAA<br>forwarding recipient(s): CCC|

If a receiving entity receives a report where they are not referenced in either the recipient identifier(s) or forwarding recipient(s), then this report instance was not intended for them. In such circumstances, the receiving entity should delete the information received and notify the originator that this report has been sent wrongly addressed. However, the reporting entity and any forwarding sender should implement appropriate controls to prevent accidental data loss from incorrect recipient addressing. Where numerous reporting obligations exist that may trigger independently, the sequencing of incident reports throughout the incident lifecycle is determined by the relative date/time stamp of each report (see Section 2.4).

To uniquely reference receiving and forwarding entities within these information items, the use of LEI codes is supported, though other schemes and free text can also be used.

If implementing the discretionary incident forwarding feature, the receiving entity should first determine the circumstances under which use of the forwarding feature would be triggered in line with their own incident reporting objectives, as well as the extent to which information

<!-- page 19 -->

reported directly on incidents can be shared without conflicting with any other obligations. The receiving entity should also ensure that appropriate information sharing arrangements are in place to safeguard the transfer of incident reporting information between parties, and that forwarding recipient(s) have measures in place to handle such information on a ‘need to know’ basis (including, but not restricted to, MoU clauses, technical controls, access controls, personnel vetting, etc.) Finally, the receiving entity should put mechanisms in place to notify the originating reporting entity when forwarding takes place based on their regulatory and supervisory practice.

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**recipient**<br>**identifier(s)**|Specifies the<br>identifier(s) for the<br>receiving<br>entity(ies) to<br>which this report<br>is addressed as<br>selected by the<br>reporting entity|Array (key-<br>value)|**Syntax**<br>•<br>Array of (one or more) Text (short) pairs in the form<br>[name of identifier, value of identifier]<br>**Validation**<br>•<br>If "LEI" identifier is used, enforce validation rules in<br>line with ISO 17442-1:2020<br>•<br>If "" (blank / no identifier), free text allowed<br>**Example**(fictitious)<br>•<br>_LEI, 123400ABC123DEF45699_<br>•<br>_, Authority X_|
|**recipient**<br>**history**|Specifies the<br>identifier(s) for the<br>receiving<br>entity(ies) to<br>which previous<br>reports for the<br>same incident<br>have been sent by<br>the reporting<br>entity|Array (key-<br>value)|**Syntax**<br>•<br>Array of (one or more) Text (short) pairs in the form<br>[name of identifier, value of identifier]<br>**Validation**<br>•<br>If "LEI" identifier is used, enforce validation rules in<br>line with ISO 17442-1:2020<br>•<br>If "" (blank / no identifier), free text allowed<br>**Example**(fictitious)<br>•<br>_LEI, 123400ABC123DEF45699_<br>•<br>_, Authority X_|
|**forwarding**<br>**sender**<br>_(not collected)_|Specifies the<br>identifier for the<br>report recipient<br>that is performing<br>the onward<br>sharing of an<br>incident report|Array (key-<br>value)|**Syntax**<br>•<br>Array of (one or more) Text (short) pairs in the form<br>[name of identifier, value of identifier]<br>**Validation**<br>•<br>If "LEI" identifier is used, enforce validation rules in<br>line with ISO 17442-1:2020<br>•<br>If "" (blank / no identifier), free text allowed<br>**Example**(fictitious)<br>•<br>_LEI, 123400ABC123DEF45699_<br>•<br>_, Authority X_|

<!-- page 20 -->

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**forwarding**<br>**recipient(s)**<br>_(not collected)_|Specifies the<br>identifier for the<br>receiving<br>entity(ies) to<br>which this report<br>is forwarded by a<br>report recipient|Array (key-<br>value)|**Syntax**<br>•<br>Array of (one or more) Text (short) pairs in the form<br>[name of identifier, value of identifier]<br>**Validation**<br>•<br>If "LEI" identifier is used, enforce validation rules in<br>line with ISO 17442-1:2020|
||||•<br>If "" (blank / no identifier), free text allowed<br>**Example**(fictitious)<br>•<br>_LEI, 123400ABC123DEF45699_|
||||•<br>_, Authority X_|

## 1.3. Contact Details

In case the receiving entity requires further information from the reporting entity following the submission of an incident report, the reporting entity is requested to designate at least one primary representative to act as a point of contact. As the use of single or multiple contacts varies across existing incident reporting arrangements, the **entity contact** information item has been designed to support one or more contacts, with the ability for the receiving entity to implement in line with their local needs. Contact email and phone numbers are both deemed required information items, so as to have two forms of communication channels to reach the entity representative.

|**Information Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**entity contact(s)**|Name and contact<br>information for<br>one or more entity<br>representatives in<br>relation to the<br>incident being<br>reported|Container|**Syntax**<br>•<br>Wrapper for each entity contact instance<br>**Validation**<br>•<br>Must have at least one contact entry where<br>contact type = "Primary"|
|**_contact type_**|Denotes primary<br>versus alternate<br>contact<br>preference for<br>each contact|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list with the following<br>values:<br>`o`<br>Primary<br>`o`<br>Alternate<br>**Example**<br>•<br>_Primary_|
|**_contact name_**|Name and<br>surname of the<br>contact person of<br>the reporting<br>entity|Text (short)|**Example**(fictitious)<br>•<br>_John Smith_|

<!-- page 21 -->

|**Information Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**_contact email_**|Email address of<br>the contact person<br>of the reporting<br>entity|Text (email)|**Example**(fictitious)<br>•<br>_john.smith@email.com_|
|**_contact phone_**|Telephone<br>number (including<br>country code) of<br>the contact person<br>of the reporting<br>entity|Text<br>(telephone)|**Example**(fictitious)<br>•<br>_+11234567890_|
|**_contact role_**|Job role of the<br>contact person of<br>the reporting<br>entity|Text (short)|**Example**(fictitious)<br>•<br>_Senior Officer, e.g. CISO_|
|**_contact_**<br>**_department_**|Department title of<br>the contact person<br>of the reporting<br>entity|Text (short)|**Example**(fictitious)<br>•<br>_Regulatory Liaison Team_|
|**_contact_**<br>**_recipient_**|Recipient(s) for<br>which entity<br>contact is<br>appropriate|Array (list)|**Syntax**<br>•<br>Populated dynamically using populated list of<br>**recipient identifier(s)**<br>**Validation**<br>•<br>Must be one or more entries on recipient<br>identifier list, if selected. If blank, contact is<br>valid for all recipients.<br>**Example**(fictitious)<br>•<br>_Authority X_|

# 2. Incident Details

The information items associated with the incident being reported describe:

- (i) reporting entity generated unique identifiers for the incident or others that may be related;

- (ii) the nature and circumstances of the incident, which are augmented and refined as the incident evolves;

- (iii) actions taken or reactions to the incident that have transpired since the previous incident report; and

- (iv) timing information for key incident milestones.

## 2.1. References

To support the tracking of individual incidents, and possible relationships between them, the format uses two identifying reference fields which serve different purposes:

<!-- page 22 -->

- The **entity internal incident ID** information item captures the unique identifier that the reporting entity uses internally within its organisation to refer to the incident. Receiving entities would use this item to identify and collate all reports associated with the same incident.

- The **entity related incident ID(s)** information item provides the reporting entity with the ability to associate this incident to previous incidents that the entity has experienced (whether previously reported or not) using their internal referencing scheme. Receiving entities would thereby have access to the same relational information as the reporting entities.

When combined with onward forwarding between receiving entities, the entity provided IDs act as the unique key across recipients when engaging with the reporting entity on an individual or collective basis.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**entity internal**<br>**incident ID**|Unique reference<br>code issued by<br>the reporting<br>entity<br>unequivocally<br>identifying the<br>incident|Text (short)|**Example**(fictitious)<br>•<br>_INC123456789_|
|**entity related**<br>**incident ID(s)**|Reporting entity<br>can create a<br>relationship to<br>other current or<br>previously<br>resolved<br>incident(s) that<br>may be relevant|Array (list)|**Syntax**<br>•<br>Array of Text (Short)<br>**Validation**<br>•<br>Can have zero, one or more entries<br>**Example**(fictitious)<br>•<br>_INC1111111111_<br>•<br>_INC2222222222_<br>•<br>_INC3333333333_|

## 2.2. Incident

This section describes the base attributes of the incident and captures what occurred. As with other elements of incident information, there are competing requirements that need to be addressed:

- driving **greater consistency** through maximal use of pre-defined structured information items, such as to promote common interpretation, expression, processing and analysis of incident reporting information; whilst

- **maintaining flexibility** and the ability to record qualitative details of incidents that cannot be easily reflected through pre-canned options, especially when it is not possible to account for all possible permutations or situations.

<!-- page 23 -->

### _Report phase and incident status_

Before describing the incident, the phase for which the report is being generated needs to be determined based on the receiving entity’s incident reporting trigger criteria, as well as the status of the incident, and whether previous reports have been issued.

The format adopts a three-stage workflow reflected in the **report phase** information item, which reflects the most common approach in current use by authorities (albeit using different terminology), as reflected in the FSB’s work on Cyber Incident Reporting.<sup>15</sup>

- **initial** : the first incident report issued to one or more receiving entities, based on the recipients’ reporting trigger criteria.

- **intermediate** : additional reports that may be issued by the reporting entity in regard to the same incident based on further recipient reporting trigger criteria until and including when the incident is resolved.

- **final** : concluding report(s) supplied in line with receiving entity expectations, which contains relevant post-incident findings and remedial actions.

**Figure 5** illustrates the transition between states and the interplay with the **incident status** information item. The FIRE format supports the most prevalent use case of three-phase reporting but is also able to support two- and single-phase reporting if this is the preferred local approach.

**Figure 5: Report phase workflow and valid states**

15  FSB (2023b)

<!-- page 24 -->

In most cases, when triggered, the incident reporting workflow will pass through these three stages in sequence, with the potential for multiple intermediate or final reports to be issued. However, there are permitted edge case combinations:

- **initial / resolved** : where the criteria for an Initial report are met but the incident has already been resolved (compressed 2-phase reporting). Given the _resolved_ state, the data requirements as set out under the Intermediate phase would apply.

- **initial / closed** : where the criteria for an Initial report are met but the incident has already been closed (compressed 1-phase reporting). Given the _closed_ state, the data requirements as set out under the Final phase would apply.

- **final / resolved** : where the trigger for final reporting occurs prior to the conclusion of the post-incident review, and where an initial position on information items associated with incident closure is required. This use case also implies that multiple final reports may be submitted to augment or adjust previously issued reports.

The status of an incident has been simplified down to three possible states, which are defined relative to key incident time markers (as shown in **Figure 6** ):

- **open** : the period between the time of detection (TD) and time of resolution (TR), when the reporting entity is focused on responding to the incident, bringing impacts under control, and returning to a steady, though possibly not normal, state.

- **resolved** : the period between the time of resolution (TR) and time of closure (TC), when the immediate negative effects of the incident have been addressed, though longerterm impacts may take longer to recover from. A formal post-incident review is typically undertaken during this period.

- **closed** : the state assumed when the post-incident review has been concluded (TC), with findings and any remedial activities identified.

**Figure 6: Incident status relative to lifecycle state transitions**

It is important to note that the transition between incident states is intended to be unidirectional in nature in most circumstances, i.e. _open_ to _resolved_ , or _resolved_ to _closed_ . However, there may be rare occasions where an incident initially deemed as resolved is determined to still be

<!-- page 25 -->

on-going, and therefore may require the ability to revert to an _open_ state to avoid the additional burden of initiating a new incident reporting workflow. A separate but repeat occurrence of an incident is expected to be treated as a new incident and initiate a new workflow, with the previous occurrence of the incident referenced using the related incident ID.

In institution-initiated reporting, the status of the incident also drives another significant feature of the format referred to as **reporting phase optionality** . At the outset of an incident, there are two key early assessment challenges that need to be considered:

- **information confidence** : in early stages, it may not be possible to determine the underlying nature of an incident when situational awareness is low.

- **undue initial burden** : the priority for the reporting entity is to respond to the incident and bring its effects under control. Excessive reporting requirements during this period may distract or impede the reporting entity from achieving this outcome.

Therefore, the scale of required reporting information at the outset needs to be as minimal as possible, but sufficient to meet the requirements of the receiving entity to execute its mandate. As the incident progresses through to closure, the format adjusts the reporting phase optionality to reflect information that would be expected at each transition point (see Annex B for breakdown of all institution-initiated reporting information items and their optionality). Note that the format reflects a minimum set of information for reporting phase optionality, and that receiving entities may additionally require the collection of any optional information item to reflect their local needs.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**report phase**|Describes the<br>phase of the<br>incident for which<br>the report has<br>been issued|Enumerated|**Syntax**<br>•<br>Text (short) list with one of the following values:<br>`o`<br>Initial<br>`o`<br>Intermediate<br>`o`<br>Final<br>**Example**|
||||•<br>_Initial_|
|**incident**<br>**status**|Represents the<br>incident lifecycle<br>in three stages|Enumerated|**Syntax**<br>•<br>Text (short) list with one of the following values:<br>`o`<br>Open<br>`o`<br>Resolved<br>`o`<br>Closed<br>**Validation**<br>•<br>Reject incompatible combinations with report phase:<br>`o`<br>Intermediate + Closed<br>`o`<br>Final + Open<br>**Example**<br>•<br>_Open_|

<!-- page 26 -->

### _Incident title and description_

Two important qualitative information items that provide an overall reflection of the incident at different levels of granularity are incident title and incident description. They serve different purposes:

- the **incident title** information item is intended to be a concise reflection of the incident, accessible and interpretable by a broad (and possibly non-technical) audience. A useful analogy for these information items is that _incident title_ represents the mainstream media headline while _incident description_ contains the underlying story, with the aim to be sufficiently distinctive to differentiate between incidents. The incident title may vary across reports for the same incident to more accurately reflect the nature of the incident as it evolves (as the reference identifiers maintain tracking through incident lifecycle), as it may not be possible to provide such specificity at the outset of the incident.

- the **incident description** information item enables the reporting entity to provide a more extensive qualitative description of the incident, without imposing additional constraints. As with the title, the description content can evolve over time to reflect the current understanding of the incident. The item can also be used as a catch-all for idiosyncratic receiving authority reporting requirements that are not reflected in other incident-related information items within the format. It should be noted that actions taken or planned by the reporting entity are captured separately.

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**incident title**|Incident name or<br>headline<br>described by<br>reporting entity|Text (short)|**Example**(fictitious)<br>•<br>_Intermittent Access to Online Banking Platform_|
|**incident**<br>**description**|Summary<br>description of the<br>most relevant<br>aspects of the<br>incident to<br>supplement<br>structured<br>information items|Text (long)|**Example**(fictitious)<br>•<br>_Extended description of reported incident_|

### _Incident type_

One of the most common methods used by receiving authorities to categorise incidents is based on type. However, although the use of this data field is near-universal, its implementation across authorities is typically bespoke. With an objective of greater convergence, this specification seeks to address this source of fragmentation by proposing a consistent approach to **incident type** classification.

When comparing existing incident reporting practices, the assignment of incident type often resulted in a **conflation between the event and its causation** . For example, an existing categorisation of incident type might include “social engineering” or “phishing”, but these types

<!-- page 27 -->

describe the method or vector rather than the operational event that took place (e.g. a data breach). It would be more accurate to capture those elements when describing the underlying cause(s) of the incident.

To account for this issue, the design within FIRE delineates between _causation_ (in Incident Closure pillar), _incident type_ , and the resultant _impacts_ (within Impact Assessment pillar), based on the Bow-Tie Method<sup>16</sup> ( **Figure 7** ). The incident type enumerations found in Annex C are **cause-agnostic** and can arise from a range of possible threats or hazards. This approach<sup>17</sup> allows for a more concise and consistent categorisation of incidents, whereas the possible causes can be more extensive and elaborate in nature.

**Figure 7: Application of Bow-Tie Method within specification**

In some cases, the underlying cause(s) of an incident **may not be fully understood** until the later stages of an incident or possibly not until a post-incident review is performed. It is therefore beneficial to have cause/event separation in the early stages of reporting. It is also possible for more than one incident type to be applicable depending on the circumstance, e.g. the deployment of malware coupled with data exfiltration.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**incident type**|Provides<br>categorisation of<br>incident based on<br>event type (not<br>causation)|Array (list)|**Syntax**<br>•<br>Array of enumerated Text (short) types<br>•<br>Multiple selection from list set out in Annex C<br>**Validation**|
||||•<br>Can have more than one incident type|
||||•<br>Incident type may not be fully known at the outset,<br>but becomes ‘essential’ when incident is resolved<br>**Example**|
||||•<br>_Data Breach_|

> 16  The Bow-Tie Method is a risk assessment method that can be used to analyse and communicate risk scenarios, taking its name from the shape of the diagram which resembles a bowtie, and whose conception is generally attributed to David Gill, engineer at ICI in the 1970s.

> This approach mirrors and adapts a similar method proposed for event types found in:

> Federal Reserve Bank of Richmond (2020), Curti et al., _<u>Cyber Risk Definition and Classification for Financial Risk Management</u>_

<!-- page 28 -->

### _Incident artefact(s)_

While responding to an incident, a reporting entity may uncover information that could inform causation and/or incident origin and may be of relevance to receiving entities. The incident artefact information item provides a flexible mechanism to optionally report such information through use an unstructured long text data type. The type of artefacts for which this information item could be used include, but are not limited to: IP addresses, URL addresses, domains, file hashes, malware data, network activity data, e-mail message data, DNS requests and registry configurations, user account activities, or database traffic.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**incident**<br>**artefact(s)**|Facility to include<br>specific details<br>that may inform<br>incident causation|Text (long)|**Example**<br>•<br>_IP addresses, 1.1.1.1_<br>•<br>_Domains, example.com_|

### _Incident discovery method_

The **discovery method** associated with each incident represents a useful attribute, both for the reporting and receiving entities. This data point can provide insight into the different routes through which entities become aware of incidents, which can inform future incident detection capability development. List options have been based on an adjusted version of a similar list provided in VERIS<sup>18</sup> , with some additional and consolidated entries. As it may not be possible to account for every possible discovery method, an ‘ _other_ ’ option is included to allow for supplemental method detail to be reflected using the incident description information item.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**incident**|Indication of how|Enumerated|**Syntax**|
|**discovery**<br>**method**|the incident has<br>been discovered<br>by the reporting||•<br>Text (short) list with single selection from Annex D<br>**Example**|
||entity||•<br>_External – Law Enforcement_|

### _Incident reporting trigger_

As **reporting trigger** criteria are uniquely defined by each receiving entity, the underlying reasons why a reporting entity would issue an incident report will vary greatly. Therefore, this information item has been generalised to reflect the impact types (as per Section 3.4) or actions taken that may trigger a reporting obligation.

To account for all possible scenarios, the reporting entity can either indicate which trigger criteria applied (for each receiving entity using previously identified recipient identifiers) or note that

> 18  Verizon (2019), _<u>Vocabulary for Event Recording and Incident Sharing (VERIS)</u>_ (Discovery_method enumeration)

<!-- page 29 -->

reporting is not trigger-related. An additional option is provided to support the use of occurrence or detection-driven reporting criteria.

- **operational**

- **financial**

- **reputational**

- **legal/regulatory** (e.g. a breach of regulatory reporting requirements)

- **external**

- **geographic spread**

- **incident type** (e.g. data loss)

- **level of internal escalation** (which may be reflected in the severity of the incident)

- **bodies notified** (other authorities/agencies notified)

- **time-based requirement** (i.e. reporting obligation within defined time period from specific time marker)

- **risk to objective(s)** (where the impact stemming from the incident may put at risk one or more receiving entity objectives)

- **not triggered** (proactively or retrospectively reported)

- **other**

To support concurrent triggers across multiple receiving authorities, recipient identifiers are reflected against each of the relevant triggers.

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Add**|**itional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|---|
|**incident**<br>**reporting**<br>**trigger(s)**|Provides ability for<br>reporting entity to<br>declare which<br>aspect(s) of the<br>reporting criteria<br>have been<br>triggered, and for<br>which report<br>recipient.|Array (list)|**Syntax**<br>•<br>Arr<br>[Te<br>(lon<br>•<br>Enu<br>`o`<br>`o`<br>`o`<br>`o`<br>`o`<br>`o`<br>`o`<br>`o`|ay of one or more triplets in the form:<br>xt (short) enumerated list, Text (short), Text<br>g)]<br>merated list selection from following values:<br>operational<br>financial<br>reputational<br>legal/regulatory<br>external<br>geographic spread<br>incident type<br>level of internal escalation|

<!-- page 30 -->

- bodies notified

   - time-based requirement

   - risk to objective(s)

- not triggered

- `o` other

- • Text (short) with value of _recipient identifier_

- Optional Text (long) to provide further context

- **Validation**

- Receiving entities selected from entries previously provided

- **Example**

- _financial, Authority X, estimated financial loss exceeding $1m_

### _Estimated resolution timeframe_

An information item for providing an **estimated timeframe for incident resolution** is included within the format such that the reporting entity can provide an indicative view to receiving entities of when they might expect the incident to be **Figure 8: ISO 8601 standard** brought under control. The ISO 8601 standard<sup>19</sup> is used to record time periods in a consistent fashion. Each time element can be optionally expressed, allowing reporting entities to provide estimates in minutes, hours, days, months or even years. See **Figure 8** .

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**estimated**|Provides ability for|Duration|**Syntax**|
|**timeframe for**<br>**resolution**|entities to give<br>indicative<br>timeframe for<br>incident resolution||•<br>As per ISO 8601 standard, subset of syntax can be<br>provided<br>**Examples**<br>•<br>_3 hours and 30 minutes would be expressed as_<br>_PT3H30M_|

> 19  ISO (2019), _<u>ISO 8601-1:2019 Date and time – Representations for information interchange – Part 1: Basic rules</u>_

<!-- page 31 -->

## 2.3. Change(s) since Previous Report

Whereas the previous section on incident details seeks to capture the evolving nature of the incident, information items within this section have been grouped together to reflect new incident developments that have arisen in between reports (or as part of the initial report if applicable). The six information items in this section are a mix of structured and unstructured formats, based on where content can be standardised versus providing maximum flexibility. Receiving entities implementing the format may choose to provide additional guidance for specific content they wish to receive within free text fields.

- **actions taken** : steps that the reporting entity has taken to bring the incident under control. Rather than pre-empt every conceivable form of action that could be taken, this information item is deliberately left as free text. The actions recorded are intended to be report-specific. However, a complete timeline of actions over the course of the incident can be reconstituted in the final report, by consolidating this information item’s entries across all reports related to the same incident (alongside report timing information).

- **actions planned** : steps that the reporting entity plans to take to bring the incident under control (reporting entity can also indicate where no planned actions have been identified or are necessary).

- **public reaction** : summary of reporting, statements or sentiment arising from mainstream or social media channels.

- **communications issued** : indicating whether the reporting entity has issued or updated any broad-based external communications in response to the incident, either publicly or privately, such as press releases, social media postings, and emails sent to all affected parties. Therefore, this information item is not intended to include bespoke bilateral interactions with individual affected parties to authorities.

- **bodies notified** : aside from financial authorities that may be direct recipients on these incident reports, this information item captures the names of other authorities or agencies that have also been notified of the incident. These bodies could include relevant national competent authorities (e.g. cyber security agencies), law enforcement, or any interested stakeholder group (domestic or international) with an interest in the incident.

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**actions taken**|Description of<br>actions taken by<br>reporting entity to<br>bring incident<br>under control|Text (long)|**Example**(fictitious)<br>•<br>_Entity took this step to resolve incident_|
|**actions**<br>**planned**|Description of<br>actions planned<br>by reporting entity<br>to bring incident<br>under control|Text (long)|**Example**(fictitious)<br>•<br>_Entity plans to take the following actions to resolve_<br>_incident_|

<!-- page 32 -->

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**public**<br>**reaction**|Description of the<br>current level of<br>media or public<br>discourse<br>resulting from the<br>incident|Text (long)|**Example**(fictitious)<br>•<br>_Incident has received the following level of media_<br>_attention, and presence on social media_|
|**comms**<br>**issued**|Description of the<br>communication<br>about the incident<br>to external<br>stakeholders|Text (long)|**Example**(fictitious)<br>•<br>_Entity has issued the following formal_<br>_communications regarding this incident_|
|**bodies**<br>**notified**|List of all non-<br>financial<br>authorities or<br>relevant agencies<br>(domestic and<br>international) that<br>have been notified<br>of incident|Array (list)|**Syntax**<br>•<br>Array of Text (short)<br>**Validation**<br>•<br>Can have zero, one, or more entries<br>**Example**(fictitious)<br>•<br>_National cyber agency_<br>•<br>_Law enforcement_|

## 2.4. Date / Time Markers

Incident information often contains date / time markers that reflect the specific timing of milestones within an incident. Four of these markers have already been referenced in **Figure 8** , and are supplemented by two further markers:

- **report time** : records when a specific report was issued. The receiving entity needs this information to determine the sequencing of reports related to the same incident.

- **time of next report** : an estimate provided by the reporting entity to manage expectations for when the next report is expected to be issued. This will to some extent depend on the reporting triggers for intermediate reports defined by the receiving entity, e.g. a fixed time period between reports, intermediate reporting based on a change in circumstances, or intermediate reporting that is only required upon incident resolution.

As with the handling of time periods in Section 2.2, the syntax for date / time markers also uses the ISO 8601:2019 standard, with two notes in relation to time as shown **Figure 9** :

**Figure 9: ISO 8601 standard**

- the inclusion of **seconds** , in case precision is required;

- **Time Zone Designator (TZD)** allows for encoding of timing information to be captured using local time zone and subsequently shifted relative to UTC (Universal Time Coordinated).

<!-- page 33 -->

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**time of report**|Date and time at<br>which the report is<br>issued|Datetime|**Validation**<br>•<br>Date/time must be in the past.<br>**Example**|
||||•<br>_2024-06-15T12:32:20+00:00_|
|**time of**<br>**occurrence**|Date and time at<br>which the incident<br>has occurred (if<br>known)|Datetime|**Validation**<br>•<br>Date/time must be in the past.<br>•<br>Must be earlier than, or equal to, time of detection,<br>and earlier than resolution and closure<br>**Example**<br>•<br>_2024-06-15T12:32:20+00:00_|
|**time of**<br>**detection**|Date and time at<br>which the incident<br>was detected|Datetime|**Validation**<br>•<br>Date/time must be in the past.<br>•<br>Must be later than, or equal to, time of occurrence (if<br>provided)<br>•<br>Must be earlier than time of closure<br>**Example**<br>•<br>_2024-06-15T12:32:20+00:00_|
|**time of**<br>**resolution**|Date and time<br>when services,<br>activities and/or<br>operations have<br>been restored<br>from the incident|Datetime|**Validation**<br>•<br>Date/time must be in the past.<br>•<br>Must be later than time of occurrence (if provided)<br>•<br>Must be earlier than time of closure<br>**Example**<br>•<br>_2024-06-15T12:32:20+00:00_|
|**time of**<br>**closure**|Date and time<br>when the incident<br>was closed and<br>cause(s) identified|Datetime|**Validation**<br>•<br>Date/time must be in the past.<br>•<br>Must be later than time of detection and resolution<br>**Example**<br>•<br>_2024-06-15T12:32:20+00:00_|
|**time of next**<br>**update**|Date and time<br>when the<br>reporting entity<br>expects to issue<br>the next report|Datetime|**Validation**<br>•<br>Date/time must be in the future.<br>**Example**<br>•<br>_2024-06-15T12:32:20+00:00_|

# 3. Impact Assessment

Consequences arising from incidents are typically expressed in the form of impact, which is defined by ISO<sup>20</sup> as the “ _outcome of a disruption affecting objectives_ ”. However, the

> 20  ISO (2021), _<u>ISO 22300:2021 – Security and resilience – Vocabulary</u>_

<!-- page 34 -->

measurement of impact involves the study of lagging indicators that can only be collected after an incident occurs and that may not be immediately discernible.

Therefore, the evaluation and articulation of impact for incident reporting purposes, especially in the early stages, must be grounded in what is known or readily observable. For reporting entities, awareness of impacts is typically limited to first-order effects either experienced within the reporting entity or emanating to its immediate community of stakeholders. Consequently, the scope of impact information from individual reporting entities is constrained by the entity’s knowledge of downstream impacts and by possible contagion ramifications for the rest of the financial system and the wider economy. In the case of sector-wide or cross-border incidents affecting many regulated institutions, financial authorities may wish to instigate authority-initiated reporting to perform impact assessment over a targeted subset of market sector participants and/or carry out jurisdiction-level evaluations.

Hence, the information items related to impact are grouped and ordered to reflect the sequence by which reporting entities might assess them:

- the categorisation of **severity** by the reporting entity;

- the **parties affected** by the incident;

- the entity **services and resources** affected by the incident; and

- a qualitative expression of **impact** using normalised scales.

## 3.1. Severity Rating

Whereas impact assessment seeks to evaluate the consequences of an incident with an outward focus, the notion of **severity** provides an indication of the significance and urgency that the reporting entity places on addressing the incident. The approaches to severity used by institutions and authorities are typically tailored and therefore idiosyncratic to each organisation.

This presents a dilemma with two opposing drivers:

- achieving greater convergence to enable cross-entity comparability; whilst

- respecting individual institutional choices and diversity across the ecosystem.

To strike an appropriate balance, the two information items within this format related to severity are implemented as follows:

- the **entity severity** information item captures how the reporting entity internally references the severity of the incident in its own terms. The severity level can vary throughout the course of an incident. The level recorded in the final report is expected to represent _the most severe rating_ assigned by the reporting entity over the course of the lifecycle of the incident.

- the **standardised severity** information item reflects a normalised interpretation of the reporting entity’s severity as assessed against a common reference scale. By implementing a consistent scalar, it is possible to perform relative severity comparisons

<!-- page 35 -->

across the reported incident data set. As per the previous information item, the standardised severity reported in the final report reflects _the most severe rating_ assigned by the receiving entity throughout the incident.

This approach seeks to promote a degree of normalisation, without forcing homogeneity across reporting entities. As the assignment of severity is performed by reporting entities from the point of incident detection and initiation of incident management procedures, standardised severity is an essential item across all institution-initiated incident reports. The standardised severity also incorporates the concepts associated with internal escalation depending upon the severity of the incident.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**entity**<br>**severity**|Describes the<br>reporting entity's<br>severity rating, as<br>per their internal<br>incident<br>categorisation|Text (short)|**Example**(fictitious)<br>•<br>_Severity 2_|
|**standardised**<br>**severity**|A standardised<br>view of severity<br>linked to observed<br>impacts, to<br>promote a<br>consistent<br>categorisation of<br>severity across<br>reported incidents|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list with the following<br>values (see Annex E for details):<br>`o`<br>Nil<br>`o`<br>Negligible<br>`o`<br>Low<br>`o`<br>Medium<br>`o`<br>High<br>`o`<br>Extreme<br>**Example**<br>•<br>_Medium_|

## 3.2. Affected Parties

To convey the extent to which other parties either within or beyond the finance sector may be affected by a reported incident, an information item describing the types of **affected parties** is included within the format, with the following options:

- **reporting entity** : the entity that has issued the report is directly affected by the incident (note that it is possible for the reporting entity to fulfil the reporting obligation on behalf of another entity in the same organisation, but not be affected).

- **other related entities** : other affected entities within the same organisation

- **business counterparties** : separate financial institutions where a pre-existing relationship is in place

- **other financial market participants** : other financial institutions affected by the incident not accounted for in the previous options

<!-- page 36 -->

- **third-party vendors or service providers** : non-financial entities that support the financial sector

- **non-financial sectors** : affected entities outside of the financial sector

- **customers/consumers** : affected individuals or corporate clients who consume financial services from the reporting entity (or any affiliated entities)

- **vulnerable customers/consumers** : a subset of the previous option, describing individuals who, due to their personal circumstances, are especially susceptible to harm

- **general public** : people in society with no relationship to the reporting entity or its affiliates

Other parties may be affected by the same incident in two ways:

- (i) as a direct or indirect consequence of the services affected at the reporting entity; or

- (ii) because the same incident is affecting other entities in addition to the reporting entity.

The ‘related affected entities’ information item provides a mechanism for reporting entities to identify entities within their organisation affected by the incident.

The ‘affected notes’ information item is included to provide supplemental context on which parties have been affected.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**affected party**<br>**type(s)**|Describes the<br>types of parties<br>that have either<br>been directly<br>affected by the|Array (list)|**Syntax**<br>•<br>Array of Text (short) enumerated types, selected<br>from:<br>`o`<br>Reporting entity|
||service disruption||`o`<br>Other related entities|
||from the reporting||`o`<br>Business counterparties|
||entity, or as a<br>result of the same<br>incident but not<br>via the reporting<br>entity||`o`<br>Other financial market participants<br>`o`<br>Third-party vendors or service providers<br>`o`<br>Non-financial sectors<br>`o`<br>Customers/consumers|
||||`o`<br>Vulnerable customers/consumers|
||||`o`<br>General public|
||||**Validation**|
||||•<br>Can have multiple types of parties affected by the<br>same incident<br>**Example**|
||||•<br>_Reporting entity_|
||||•<br>_Other related entities_|
||||•<br>_Other financial market participants_|
||||•<br>_Customers/consumers_|

<!-- page 37 -->

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**related**<br>**affected**<br>**entities**|List of all entities<br>affected by the<br>incident within the<br>same<br>organisation.|Array (key-<br>value)|**Syntax**<br>•<br>Array of (one or more) Text (short) pairs in the form<br>[name of identifier, value of identifier]<br>**Validation**<br>•<br>If "LEI" identifier is used, enforce validation rules in<br>line with ISO 17442-1:2020<br>•<br>If "" (blank / no identifier), free text allowed<br>**Example**(fictitious)<br>•<br>_LEI, 123400ABC123DEF45699_<br>•<br>_, <free text>_|
|**affected**<br>**notes**|Provides more<br>extensive<br>description of<br>parties affected|Text (long)|**Example**(fictitious)<br>•<br>_Market-wide incident affecting multiple retail banks_<br>_and their customer base_|

## 3.3. Services and Resources

Although the circumstances may not be fully understood at the outset of an incident, the reporting entity will likely be able to rapidly develop a reasonable understanding of the technical impacts to its services and underlying resources. This information forms the next grouping of information items that can build towards an overarching impact assessment.

#### _Services_

The use of the term “service” in this format is intended to be synonymous with “operation”, in line with the definition in the Joint Forum’s 2006 high-level principles for business continuity<sup>21</sup> . However, as the focus of assessment is predominantly on externalised impacts, the preference for “service” is based on how external parties interact with the reporting entity, rather than affected operations within the reporting entity. The concept of service materiality is also decoupled and evaluated separately. This delineation allows for incidents involving internal services with no external impacts to be reported, if receiving entities opt to include such incidents within their reporting trigger criteria.

As multiple services may be disrupted during the same incident, the format is designed to capture nine attributes for each affected service, with the first four describing the nature of each affected service and disruption type:

- **service name** : the descriptive term used by the firm to identify the service.

> 21  Basel Committee on Banking Supervision (2006), The Joint Forum, _<u>High-level principles for business continuity</u>_ The term “critical operation or service” is defined as _“any activity, function, process, or service, the loss of which would be material to the continued operation of the financial industry participant, financial authority, and/or financial system concerned. Whether a particular operation or service is “critical” depends on the nature of the relevant organisation or financial system.”_

<!-- page 38 -->

- **service type** : in order to support the use of consistent classification of services affected, this information item provides a mechanism to map services against any chosen schemas (using the same method as entity type)

- **service critical** : as with severity, each reporting entity will have its own approach to defining levels of criticality for their services. Rather than implement a scalar, this information item contains a list of those receiving entities where the criteria for a critical or important service are met, as judged by the reporting entity.

- **service disruption type** : as services may be disrupted in a variety of ways, the format caters for a range of different disruption types as described in Annex F, which leverage the properties listed in the FSB Cyber Lexicon definition of “cyber security”<sup>22</sup> (also found in Annex I). The disruption types are firstly grouped in line with loss of these properties i.e. loss of availability, integrity, confidentiality, and also trust as an amalgam of the remaining properties. A second level of granularity is provided in the format to further differentiate between disruption types.

- **service downtime** : the duration of full or partial service unavailability is recorded in this information item.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**service(s)**<br>**affected**|Describes<br>services provided<br>by the reporting<br>entity affected by<br>the incident|Container|**Validation**<br>•<br>Possible to have incident with no services<br>affected|
|**_service name_**|Descriptive term<br>used by the<br>reporting entity to<br>identify the<br>service|Text (short)|**Example**(fictitious)<br>•<br>_Push (Credit) Payments_|
|**_service type_**|Provides a<br>method for the<br>service to be<br>categorised using<br>one or more<br>relevant schemas|Array (key-<br>vale)|**Syntax**<br>•<br>Array of (one or more) Text (short) pairs in the<br>form [name of schema, selected enumeration]<br>**Validation**<br>•<br>If "" (blank / no schema), free text allowed<br>**Example**(fictitious)<br>•<br>_Schema1, ServiceType1_<br>•<br>_Schema2, ServiceTypeA_|

> 22  FSB (2018), _<u>Cyber Lexicon</u>_ <u>, November.</u>

> The term “cyber security” is defined as the _“preservation of confidentiality, integrity and availability of information and/or information systems through the cyber medium. In addition, other properties, such as authenticity, accountability, nonrepudiation and reliability can also be involved.”_

<!-- page 39 -->

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**_service_**<br>**_critical_**|Captures a list of<br>receiving entities<br>where the service<br>may be deemed<br>as critical or<br>important (in line<br>with each<br>recipient’s<br>definitions), as<br>judged by the<br>reporting entity|Array (list)|**Syntax**<br>•<br>Populated dynamically using populated list of<br>**recipient identifier(s)**<br>•<br>If left blank, service is deemed to be non-critical<br>with respect to all receiving entity regimes.<br>**Example**(fictitious)<br>•<br>_Authority X_|
|**_service_**<br>**_disruption_**<br>**_type_**|Provides a<br>method for<br>consistent<br>classification of<br>different types of<br>the service<br>disruption|Array (list)|**Syntax**<br>•<br>Array of Text (short) enumerated types,<br>selected from list set out in Annex F.<br>**Validation**<br>•<br>Must have at least one type selected<br>**Example**(fictitious)<br>•<br>_Availability Loss: Intermittent_|
|**_service_**<br>**_downtime_**|Time period from<br>service being fully<br>or partially<br>unavailable to<br>external end-<br>users until regular<br>activities or<br>operations have<br>been restored. (if<br>applicable)|Duration|**Syntax**<br>•<br>Null values represent zero downtime or not<br>applicable.<br>**Examples**<br>•<br>_4 hours would be expressed as PT4H_|

The subsequent information items, contained within each affected service, are used to provide a consistent expression of the scale of an incident, focusing on the affected customer or consumer base and the transaction volume (where appropriate). This information can be qualitatively augmented using the supplemental **service/ resource notes** information item at the end of this section, for which receiving entities may issue guidance as part of local implementations.

### _Customer / Consumer Base_

The majority of financial sector participant business models involve either B2B (business-tobusiness) or B2C (business-to-consumer) relationships. Although these relationships differentiate between customers (as purchasers of goods or services) and consumers (as end users of goods or services), this format combines these external parties as “external end users” of the reporting entity’s services. The notion of “external end users” includes also other counterparties, as relevant, such as participants in a financial market infrastructure. Rather than describe the scale of user base affected per service involved, the format takes a simplified approach:

<!-- page 40 -->

- **number of external end users affected** : reflects the total of direct customers or consumers affected by the incident.

- **percentage of external end users affected** : a percentage figure is also included so that the affected user base is considered in context of the typical total user base, as a pure number alone does not immediately convey a sense of scale.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**_affected_**<br>**_end user_**<br>**_number_**|Number of<br>external end<br>users affected for<br>specific service|Integer|**Validation**<br>•<br>Value must be non-negative number.<br>**Example**<br>•<br>_50000_|
|**_affected_**<br>**_end user_**<br>**_percentage_**|Percentage of<br>specific service’s<br>user base<br>affected relative to<br>total|Percentage|**Example**<br>•<br>_0.25 (equal to 25%)_|

### _Affected Transactions_

To report on impacts to affected transaction flows associated with specific services, the reporting entity can indicate the number, percentage and/or value of transactions affected, depending on which information items have been implemented locally. In some cases, a sense of scale may be best conveyed using **transaction percentage** rather than through user counts. For example, a highly critical service may only have one downstream user (e.g. another regulated counterparty), but the user base metric would only reveal that 1 external end user was affected, which is not particularly informative in isolation. In different circumstances, knowledge of the **transaction number** or **transaction value** affected may also be critical to size the problem.

In addition, the **type of affected transaction** is optionally recorded using the Business Area groupings defined in Annex G, based on the ISO 20022 universal financial industry messaging scheme<sup>23</sup> .

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**_affected_**|Types of|Array (list)|**Syntax**|
|**_transaction_**<br>**_type_**|transactions<br>affected for a<br>specific service,<br>aligned to<br>ISO20022<br>Business Areas||•<br>Array of enumerated text (short) types, selected<br>from list in Annex G<br>**Example**<br>•<br>_Payments & Cash Management_|

> 23  ISO (2013), _<u>ISO 20022 Universal Financial Industry Messaging Standard</u>_

<!-- page 41 -->

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional S**|**yntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|---|
|**_affected_**<br>**_transaction_**<br>**_number_**|Number of<br>transactions<br>affected for a<br>specific service|Integer|**Example**<br>•<br>_50000_||
|**_affected_**<br>**_transaction_**<br>**_percentage_**|Percentage of<br>transactions<br>affected relative<br>to typical total<br>volumes for a<br>specific service|Percentage|**Example**<br>•<br>_0.6 (equal t_|_o 60%)_|
|**_affected_**<br>**_transaction_**<br>**_value_**|Value of<br>transactions<br>affected for a<br>specific service|Decimal|**Example**<br>•<br>_1000000_||

### _Resources_

The use of the term “resource” is intended to be a subset of the “asset” types defined in the FSB Cyber Lexicon<sup>24</sup> , to better match the concept of “supporting assets” defined in BCBS principles for operational resilience.<sup>25</sup>

Incidents occur when the properties of resources are negatively affected, which can lead to disruption of the services they support. For the purpose of incident reporting, the format takes a proportionate approach by defining the data structures, to capture the **type(s) of resources** affected (Annex H), and their associated **properties** (Annex I).

However, capturing the scale or relative proportion of individual resources affected would be impractical to implement in a structured manner, and may only be fully understood and relevant following a post-incident review, which reveals the true extent of an incident. Instead, a **notes** information item for supplemental information associated with affected services or resources is included within the format. Receiving entities may issue guidance on content requirements for this item as part of local implementations.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**resource(s)**<br>**affected**|Describes the<br>underlying<br>resources affected<br>in aggregate by<br>the incident|Container||

> 24  FSB (2018).

> The term “asset” is defined as _“something of either tangible or intangible value that is worth protecting, including people, information, infrastructure, finances and reputation.”_

> Basel Committee on Banking Supervision (2021), _<u>Principles for operational resilience</u>_ , March

> The term “supporting assets” is defined as _“people, technology, information and facilities necessary for the delivery of critical operations.”_

<!-- page 42 -->

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**_resource_**<br>**_type_**|Describes the<br>types of<br>underlying<br>resources affected<br>by the incident|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list, with a single selection<br>from Annex H<br>**Example**<br>•<br>_Technology: ICT Hardware_|
|**_resource_**<br>**_affected_**<br>**_properties_**|Describes how the<br>associated<br>properties of each<br>affected resource<br>have been<br>affected|Array (list)|**Syntax**<br>•<br>Array of Text (short) type entries, selected from<br>enumeration from Annex I<br>**Example**<br>•<br>_Availability_|
|**service /**<br>**resource**<br>**notes**|Provides more<br>extensive<br>description of<br>services and/or<br>resources affected|Text (long)|**Example**(fictitious)<br>•<br>_Irreparable network card hardware failure_<br>_associated with payment processing system,_<br>_causing intermittent re-routing of network traffic,_<br>_and downstream impact to customer-facing_<br>_transaction authorisation services_|

## 3.4. Impact

The assessment of impact is a non-trivial task, requiring an evaluation of the consequences of an incident over multiple time horizons, ranging from short-term (intra-day) to long-term (months, even years). Quantitative approaches are generally more challenging for individual institutions to initially define and source accurate and timely data for use as part of incident response. Therefore, the format adopts a qualitative approach to evaluating impact, which can more easily be applied across all types of reporting entities.

This judgement-based method uses descriptive statements to define levels of increasing severity across a range of impact categories. Over the course of an incident, a reporting entity regularly performs appraisals against these qualitative scales to approximate impact and to drive appropriate organisational responses. However, this approach relies on consistent interpretation and judgement of individuals, who may introduce bias or subjectivity.

It is therefore necessary to use a normalised set of impact scales, although the intent is not to supplant existing levels defined by either reporting or receiving entities. Instead, the scales provide a common form of intermediation to enable comparability of impact across incidents. Three of the impact categories assessed are in the context of the effects experienced by the reporting entity, with a fourth category (external) seeking to reflect impacts to the financial system or broader economy. External impacts may be more challenging for reporting entities to accurately assess based on their ability to form judgement on the downstream effects of an incident, though the normalised scales provide a means to approximate its magnitude. Additional descriptive details can also be provided through the **impact notes** information item at the end of the section.

<!-- page 43 -->

All four impact categories are assessed by the reporting entity against a 5-point Likert scale (with an additional ‘None’ option to reflect absence of impact) to record the currently observed level of impact:

- **Financial** : financial losses due to fines, penalties, lost profits or diminished market share

- **Operational** : discontinued or reduced service levels, workflow disruptions, or supply chain disruptions

- **Reputational** : negative opinion or brand damage

- **External** : whereas the previous four scales describe internal facing impacts, impact external reflects the effects of the incident on the rest of the ecosystem

In addition, as supplemental information to express the magnitude of financial impact, **impact financial loss** provides the option to include an estimated quantification of total losses or costs associated with the incident in monetary terms.

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**impact**<br>**financial loss**|Total amount of<br>gross direct and<br>indirect costs and<br>losses stemming<br>from incident|Decimal|**Syntax**<br>•<br>Used to express financial loss, in denomination set<br>by FIRE report currency.<br>**Example**<br>•<br>_250000_|
|**impact**<br>**financial**|Describes current<br>financial impacts<br>experienced by<br>the reporting<br>entity|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list, selected from values<br>described in Annex J|
|**impact**<br>**operational**|Describes<br>operational<br>impacts<br>experienced by<br>the reporting<br>entity|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list, selected from values<br>described in Annex K|
|**impact**<br>**reputational**|Describes<br>reputational<br>impacts<br>experienced by<br>the reporting<br>entity|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list, selected from values<br>described in Annex L|
|**impact**<br>**external**|Describes<br>perceived<br>externalised<br>effects of an<br>incident on the<br>rest of the<br>ecosystem|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list, selected from values<br>described in Annex M|

<!-- page 44 -->

### _Geographic Spread_

The fifth impact indicator included within the format is based on **geographic spread** , encompassing all affected parties by the incident. The degree of spread in the format has been normalised across five increasing geographic scales:

- **local** : affected parties are based within the same urban centre

- **regional** : affected parties are limited to a subset of territorial divisions within a jurisdiction e.g. counties

- **national** : affected parties have been identified throughout a single jurisdiction

- **multi-jurisdictional** : affected parties span more than one jurisdiction

- **global** : affected parties found in the majority of jurisdictions across multiple continents

When national or multi-jurisdictional options are selected, the jurisdictions where the incident effects occur, can be reported in the “impact geographic countries” field using the ISO country code standard.

For each selection, additional detail can be provided to describe a particular locale or region.

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**impact**<br>**geographic**<br>**spread**|Describes the<br>extent to which<br>the effects of the<br>incident are being<br>experienced,<br>through increasing<br>geographic scales|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list, selected from the<br>values below:<br>`o`<br>local<br>`o`<br>regional<br>`o`<br>national<br>`o`<br>multi-jurisdictional<br>`o`<br>global<br>**Example**<br>•<br>_regional_|
|**impact**<br>**geographic**<br>**countries**|Describes one or<br>more jurisdictions<br>where the effects<br>of the incident are<br>being experienced<br>(only applicable<br>where spread is<br>national or multi-<br>jurisdictional)|Array (list)|**Syntax**<br>•<br>Array of Text (short) enumerated list, populated<br>from ISO country codes.<br>**Validation**<br>•<br>The values conform to list of country codes using<br>ISO 3166 alpha-2 encoding.<br>•<br>Only one value expected when ‘ “national” spread<br>is selected, and more than one value when ‘“multi-<br>”jurisdictional” is selected (can only be enforced by<br>reporting and/or receiving entity where information<br>item is implemented).)<br>**Example**<br>•<br>_[GB]_<br>•<br>_[ES, DE, FR, IT]_|

<!-- page 45 -->

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**impact notes**|Provides more|Text (long)|**Example**|
||extensive<br>description of<br>impacts||•<br>_The incident has received considerable media_<br>_attention, and negative customer sentiment via_<br>_social media channels._|

# 4. Incident Closure

The fourth and final set of information items related to institution-initiated reporting are confirmed once the incident has been closed and a post-incident review performed. Therefore, these information requirements are primarily for the content of the final report, though certain elements may be suspected or known even in the early stages of an incident. There are three key elements:

- **cause** , which explains why the incident took place and who or what may have caused it;

- **lessons identified and remedial activity** , which detail any vulnerabilities, and actions to be taken to address them; and

- **supplemental documentation** , to enable inclusion of file-based supporting materials.

## 4.1. Cause

During the incident response phase, the primary focus is on bringing the situation under control and restoring service provision to acceptable levels. Therefore, an in-depth analysis of causation will typically not occur until a post-incident review. However, the reporting entity may have developed a good understanding of the incident’s cause(s) as part of its response and therefore may be able to provide receiving entities with early insight whilst the incident is still in progress.

To facilitate the enumeration of possible causes within the operational domain, a two-tier structure is adopted that seeks to align with the BCBS definition<sup>26</sup> of ‘operational risk’ as shown in **Figure 10** . At Level 2, a further 27 underlying causes are described in Annex N, offering a reasonable level of granularity both for the reporting entity to select from and to support subsequent causal analysis. The Level 2 cause entries draw from a number of reputable sources (e.g. UNDRR, SEI, US Navy<sup>27</sup> ) but have been significantly consolidated to simplify cause selection. Where the reporting entity is unable to identify an appropriate Level 2 cause to reflect the incident origin, the reporting entity can use a Level 1 cause family without further specificity (to avoid the use of ‘other’).

> 26  Basel Committee on Banking Supervision (2004), _<u>Basel II: International Convergence of Capital Measurement and Capital Standards: a Revised Framework</u>_ <u>, June.</u>

> Adaptations from sources including: UN Office for Disaster Risk Reduction (UNDRR), _<u>Sendai Framework for Disaster Risk Reduction;</u>_ Software Engineering Institute (SEI) (2014), _<u>A Taxonomy of Operational Cyber Security Risks Version 2</u>_ ; US Navy _<u>HFACS (Human Factors Analysis and Classification System) Framework</u>_ ;

<!-- page 46 -->

**Figure 10: Level 1 cause type alignment to ‘operational risk’ definition**

Against each possible cause, the reporting entity can indicate the causal strength associated with each cause identified:

- **root** : must have led to the incident

- **contributory** : could only lead to incident if combined with other failings

Alongside capturing the causation, the format also contains elements dedicated to recording the identity of the parties or forces (referred to as origin herein), whose actions led to the incident. The use of the term ‘origin’ is broader in scope than the concept of a threat actor<sup>28</sup> , which represents “ _an individual, a group or an organisation believed to be operating with malicious intent_ ”, so as to include parties which do not have intent, e.g. force majeure.

- **origin:** a two-tier categorisation scheme to support subsequent analysis on the kinds of origins that lead to incidents at the reporting entity. At the category level, origin has been split into three groups, with type further elaborated in Annex O:

   - **internal** : organisational resource(s) or related entity (typically an individual) who is employed or contracted by the reporting entity and represents threat sources from within that entity

   - **third party** : entity with a pre-existing relationship with the reporting entity

   - **external:**<sup>**29**</sup> entity has no pre-existing relationship with reporting entity

- **origin identity** : an optional attribute to name the origin, provided as free-text field. Where appropriate, a reporting entity may leverage recognised threat actor profile repositories to maintain consistent references to known entities.

An additional information item for **cause notes** is included to support more extensive description of either causes or the nature of the origins involved.

> 28  FSB (2018), definition of _threat actor_ ).

> Verizon (2019), external actors variety.

<!-- page 47 -->

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**cause(s)**<br>**identified**|Captures all<br>causes that led or<br>contributed to the<br>incident|Container|**Validation**<br>•<br>At least one cause must have causal strength =<br>‘root’|
|**_cause_**<br>**_type_**|Categorisation of<br>causes, spanning<br>hazards, human<br>causal factors,<br>information<br>system and<br>process failures,<br>external<br>dependency<br>failures, and<br>malicious acts|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list, selected from values<br>in Annex N<br>**Example**<br>•<br>_Malicious Acts - Ransomware_|
|**_causal_**<br>**_strength_**|Describes the<br>degree to which<br>an identified<br>cause contributed<br>to the incident|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list, selected from the<br>following values:<br>`o`<br>Root<br>`o`<br>Contributory<br>**Example**<br>•<br>_Root_|
|**_origin_**|High level<br>categorisation of<br>whose or what’s<br>actions caused or<br>contributed to the<br>incident|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list, selected from values<br>in Annex O.<br>**Example**<br>•<br>_Outsourced service provider_|
|**_origin_**<br>**_identity_**|Name or identifier<br>of each suspected<br>origin (where<br>known), intended<br>primarily to<br>describe third<br>party or external<br>origins|Array (key-<br>value)|**Syntax**<br>•<br>Array of (one or more) Text (short) pairs in the form<br>[name of identifier, value of identifier]<br>**Validation**<br>•<br>If "LEI" identifier is used, enforce validation rules in<br>line with ISO 17442-1:2020<br>•<br>If "" (blank / no identifier), free text allowed<br>**Example**(fictitious)<br>•<br>_, HAL Corporation_|
|**cause notes**|Provides more<br>extensive<br>description of<br>causes and/or<br>origins|Text (long)|**Example**(fictitious)<br>•<br>_Extended description of cause(s)_|

## 4.2. Lessons

Following root cause analysis, a post-incident review is expected to identify one or more lessons for the reporting entity to take actions against. Note the use of “lessons identified” as the product

<!-- page 48 -->

of a post-incident review, rather than the more commonly used “lessons learned”. Identified lessons subsequently need to be implemented or applied and then engrained within an institution before they can be considered learned. Although the granularity of lessons identified is left for local implementers to determine, these should be comparable to the level of detail used to track remedial activity, with a focus on improvement and prevention of recurrence.

In the format, lessons identified consist of two parts:

- **lesson description** : describes the individual finding from the post-incident review

- **remedial action(s)** : captures every action being undertaken by the reporting entity to address each finding, alongside an estimated remediation completion date associated with each action, using the ISO 8601:2019 format to represent dates (YYYY-MM-DD)

The combination of these information items provides both the reporting and receiving entity with the necessary remediation planning information to monitor progress and to subsequently evaluate whether causes have been adequately addressed.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**lesson(s)**<br>**identified**|Captures each<br>lesson identified<br>(not ‘learned’)<br>from the reporting<br>entity’s post-<br>incident review|Container||
|**_lesson_**<br>**_description_**|Describes an<br>individual finding<br>from the post-<br>incident review|Text (long)|**Example**<br>•<br>_Lesson 1 identified from incident_|
|**_remedial_**<br>**_action(s)_**|Describes one or<br>more actions<br>being undertaken<br>by the reporting<br>entity to address<br>the finding, and<br>an estimated<br>remediation<br>completion date<br>for each action|Array (key-<br>value)|**Syntax**<br>•<br>Array of (one or more) pairs in the form [Date, Text<br>(Long)]<br>•<br>Date uses ISO 8601 format: YYYY-MM-DD<br>**Validation**<br>•<br>Date stamp can be omitted, in the future or the<br>past (e.g. may have been completed by time final<br>report issued)<br>**Example**<br>•<br>_2024-09-13, Description of Action 1 linked to_<br>_Lesson 1_<br>•<br>_2025-03-22, Description of Action 2 linked to_<br>_Lesson 1_|

## 4.3. Supplemental Documentation

As not all information can be captured through structured text-based information items, the format includes a mechanism for incorporating file-based materials as part of any incident report. Although primarily to support detailed information related to post-incident reviews, it is

<!-- page 49 -->

conceivable that receiving entities may wish to have additional content submitted at other points in the incident lifecycle.

To enable this process, the format supports various methods for the exchange of supplemental information, either within the FIRE message itself or as a complementary process, using the following information items:

- **attachment method** : the method selected by the reporting entity to exchange supplemental information, chosen from:

   - **embedded** : attachment(s) contained within the message using the attachment embedded information item;

   - **email** : attachment(s) communicated to receiving entities by email separately from the FIRE message, with attachment reference(s) used to convey email title, sender and/or recipient details;

   - **file transfer** : attachment(s) communicated to receiving entities by file transfer (e.g. FTP/SFTP) separately from the FIRE message, with attachment reference(s) used to specify file name(s) and where transmitted file(s) can be located; and

   - **externally hosted** : attachment(s) made available to receiving entities for separate download from a specified location, with attachment reference(s) used to specify hosting location (e.g. URL), where to find relevant access credentials, and file name(s) references.

- **attachment instructions** : an unstructured long text field to describe each attachment and how non-embedded files can be retrieved / accessed using the selected method.

- **attachment embedded** : an array of Base64 binary-encoded files used to support the upload and inclusion of attachments within the FIRE message being exchanged with receiving entities.

|**Information**|**Purpose /**|**Field**|**Additional Syntax & Validation Rules, and**|
|---|---|---|---|
|**Item**|**Description**|**Type**|**Example Data**|
|**attachment**<br>**method**|Describes the<br>method employed<br>to provide<br>supplemental<br>information<br>regarding the<br>incident|Enumerated|**Syntax**<br>•<br>Text (short) enumerated list, selected from the<br>following values:<br>`o`<br>embedded<br>`o`<br>email<br>`o`<br>file transfer<br>`o`<br>externally hosted<br>**Example**<br>•<br>_Embedded_|

<!-- page 50 -->

|**Information**<br>**Item**|**Purpose /**<br>**Description**|**Field**<br>**Type**|**Additional Syntax & Validation Rules, and**<br>**Example Data**|
|---|---|---|---|
|**attachment**<br>**instructions**|Describes the file<br>name(s) and<br>additional retrieval<br>instructions for<br>non-embedded<br>exchange of<br>attachments|Text (long)|**Example**<br>•<br>_Attachments will be communicated to all report_<br>_recipients with the following email details:_<br>**_From_**_:_ _contact@reporting-entity.com_<br>**_Title_**_:_ _FIRE Incident Report ID123456789_<br>**_Attachment(s)_**_: File1.pdf, File2.pdf, File3.pdf_|
|**attachment**<br>**embedded**|Provides option<br>for additional<br>details via upload<br>of bespoke<br>documentation|Array (list)|**Syntax**<br>•<br>Array of one or more files of type Attachment,<br>stored using Base64 encoding<br>**Validation**<br>•<br>There may be some maximum file size<br>considerations, but this constraint would be linked<br>to individual local implementations<br>**Example**<br>•<br>_Encoded representation of commonly used file_<br>_formats (e.g. DOC, PDF, PPT, etc…)_|

<!-- page 51 -->

# Annex A: Standardised Field Types

|**Field Name**|**Type**|**Description**|**Limits / Format**|**Example**|
|---|---|---|---|---|
|**Array (key-value)**|List|List of key/value pairs||[("Integer","Text(Short)")]|
|**Array (list)**|List|List with a number of<br>elements in a specific<br>order—typically of the<br>same type||["Enum1","Enum2","Enum3"]|
|**Attachment**|Binary|Binary encoded file<br>converted to Base64 (or<br>equivalent)|||
|**Boolean**|Boolean|True or false values|0 (false), 1 (true)|1|
|**Container**|Container|Collection of one or more<br>fields with related<br>purpose|||
|**Date**|Date/Time|Date using the ISO 8601<br>format|YYYY-MM-DD|2023-12-12|
|**Datetime**|Date/Time|Date and time together<br>using the ISO 8601<br>format|YYYY-MM-<br>DDTHH:mm:ssTZD|2024-01-25T14:17+00:00|
|**Decimal**|Numeric|Numeric data type for<br>numbers with fractions,<br>conformant ISO/IEC<br>60559:2020|binary32 format|7.04|
|**Duration**|Date/Time|Time interval using the<br>ISO 8601 format|P[n]Y[n]M[n]DT[n]H[n]M|PT3H15M|
|**Enumerated**|String|Single value selected<br>from small set of<br>predefined unique values<br>(elements or<br>enumerators) which are<br>string-based|Single selection from the<br>list|Enum 1|
|**Integer**|Numeric|Numeric data type for<br>numbers without fractions|Long signed (32-bit) format|13|
|**Percentage**|Numeric|Decimal with limited<br>values (between 0 and 1<br>inclusive)|>=0 and <=1|0.46|
|**Text (Email)**|String|String conformant with<br>RFC5322 format|localpart "@" domain|john.smith@email.com|
|**Text (Long)**|String|A long text field for<br>paragraphs of text, with<br>UTF-8 encoding|65,535 characters|Multiple paragraphs…|
|**Text (Short)**|String|A short text field for titles<br>and names, with UTF-8<br>encoding|255 characters, no newline|A short sentence / statement|
|**Text (Telephone)**|String|String conformant with<br>E.164 standard: +[country<br>code][subscriber number]<br>with maximum 15<br>numbers|Regex: /^\+[1-9]\d14$/|+14151234567|

<!-- page 52 -->

# Annex B: Reporting Phase Optionality for Institution-Initiated Reporting

|**Information Item Name**|**Initial**_(open)_|**Initial**_(resolved)_<br>**Intermediate**_(open)_<br>**Intermediate**_(resolved)_|**Initial**_(closed)_<br>**Final**_(resolved)_<br>**Final**_(closed)_|
|---|---|---|---|
|**MESSAGE HEADER**||||
|FIRE version|Essential|Essential|Essential|
|FIRE report type|Essential|Essential|Essential|
|FIRE report language code|Essential|Essential|Essential|
|FIRE report language<br>country|Essential|Essential|Essential|
|FIRE report language<br>customisation|Optional|Optional|Optional|
|FIRE report currency|Essential|Essential|Essential|
|**REPORTING DETAILS**||||
|**REPORTING ENTITY**||||
|entity name|Essential|Essential|Essential|
|global identifier(s)|Optional|Optional|Optional|
|local identifier(s)|Optional|Optional|Optional|
|ultimate parent name|Optional|Optional|Optional|
|entity type(s)|Essential|Essential|Essential|
|entity country|Optional|Optional|Optional|
|**RECEIVING ENTITY**||||
|recipient identifier(s)|Essential|Essential|Essential|
|recipient history|Optional|Optional|Optional|
|forwarding sender|Not collected|Not collected|Not collected|
|forwarding recipient(s)|Not collected|Not collected|Not collected|
|**CONTACT DETAILS**||||
|entity contact(s)|Essential (1 or more)|Essential (1 or more)|Essential (1 or more)|
|contact type|Essential|Essential|Essential|
|contact name|Essential|Essential|Essential|
|contact email|Essential|Essential|Essential|
|contact phone|Essential|Essential|Essential|
|contact role|Optional|Optional|Optional|
|contact department|Optional|Optional|Optional|
|contact recipient|Optional|Optional|Optional|

<!-- page 53 -->

|**Information Item Name**|**Initial**_(open)_|**Initial**_(resolved)_<br>**Intermediate**_(open)_<br>**Intermediate**_(resolved)_|**Initial**_(closed)_<br>**Final**_(resolved)_<br>**Final**_(closed)_|
|---|---|---|---|
|**INCIDENT DETAILS**||||
|**REFERENCES**||||
|entity internal incident ID|Optional|Optional|Optional|
|entity related incident ID(s)|Optional|Optional|Optional|
|**INCIDENT**||||
|report phase|Essential|Essential|Essential|
|incident status|Essential|Essential|Essential|
|incident title|Essential|Essential|Essential|
|incident description|Essential|Essential|Essential|
|incident type|Optional|Essential|Essential|
|incident artefact(s)|Optional|Optional|Optional|
|incident discovery method|Optional|Essential|Essential|
|incident reporting trigger(s)|Optional|Essential|Essential|
|incident estimated<br>resolution timeframe|Optional|Optional|Not applicable|
|**CHANGE(S) SINCE PREVIOU**|**S REPORT**|||
|actions taken|Optional|Essential|Essential|
|actions planned|Optional|Essential|Not applicable|
|public reaction|Optional|Optional|Essential|
|comms issued|Optional|Optional|Essential|
|bodies notified|Optional|Optional|Essential|
|**DATE / TIME MARKERS**||||
|time of report|Essential|Essential|Essential|
|time of occurrence|Optional|Optional|Optional|
|time of detection|Optional|Optional|Essential|
|time of resolution|Not applicable|Essential|Essential|
|time of closure|Not applicable|Not applicable|Essential|
|time of next update|Optional|Optional|Not applicable|

<!-- page 54 -->

||**Initial**_(open)_|**Initial**_(resolved)_<br>**Intermediate**_(open)_|**Initial**_(closed)_<br>**Final**_(resolved)_|
|---|---|---|---|
|**Information Item Name**||<br>**Intermediate**_(resolved)_|<br>**Final**_(closed)_|
|**IMPACT ASSESSMENT**||||
|**SEVERITY RATING**||||
|entity severity|Optional|Optional|Optional|
|standardised severity|Essential|Essential|Essential|
|**AFFECTED PARTIES**||||
|affected party type(s)|Optional|Optional|Essential|
|related affected entities|Optional|Optional|Essential|
|affected notes|Optional|Optional|Optional|
|**SERVICES AND RESOURCES**||||
|service(s) affected|Optional|Essential|Essential|
|service name|Optional|Essential|Essential|
|service type|Optional|Essential|Essential|
|service critical|Optional|Optional|Optional|
|service disruption type|Optional|Essential|Essential|
|service downtime|Optional|Essential|Essential|
|affected end user<br>number|Optional|Essential|Essential|
|affected end user<br>percentage|Optional|Essential|Essential|
|affected transaction<br>type|Optional|Optional|Optional|
|affected transaction<br>number|Optional|Optional|Optional|
|affected transaction<br>percentage|Optional|Optional|Optional|
|affected transaction<br>value|Optional|Optional|Optional|
|resource(s) affected|Optional|Optional|Essential|
|resource type|Optional|Optional|Essential|
|resource affected<br>properties|Optional|Optional|Essential|
|service / resource notes|Optional|Optional|Optional|
|**IMPACT**||||
|impact financial loss|Optional|Optional|Optional|
|impact financial|Optional|Optional|Optional|
|impact operational|Optional|Optional|Optional|
|impact reputational|Optional|Optional|Optional|

<!-- page 55 -->

|**Information Item Name**|**Initial**_(open)_|**Initial**_(resolved)_<br>**Intermediate**_(open)_<br>**Intermediate**_(resolved)_|**Initial**_(closed)_<br>**Final**_(resolved)_<br>**Final**_(closed)_|
|---|---|---|---|
|impact external|Optional|Optional|Optional|
|impact geographic spread|Optional|Essential|Essential|
|impact geographic<br>countries|Optional|Optional|Optional|
|impact notes|Optional|Optional|Optional|
|**INCIDENT CLOSURE**||||
|**CAUSE**||||
|cause(s) identified|Optional|Optional|Essential|
|cause type|Optional|Optional|Essential|
|causal strength|Optional|Optional|Optional|
|origin|Optional|Optional|Essential|
|origin identity|Optional|Optional|Optional|
|cause notes|Optional|Optional|Optional|
|**LESSONS**||||
|lesson(s) identified|Not applicable|Not applicable|Essential|
|lesson description|Not applicable|Not applicable|Essential|
|remedial action(s)|Not applicable|Not applicable|Essential|
|**SUPPLEMENTAL DOCUMEN**|**TATION**|||
|attachment method|Optional|Optional|Optional|
|attachment instructions|Optional|Optional|Optional|
|attachment embedded|Optional|Optional|Optional|

<!-- page 56 -->

# Annex C: Incident Type

|**Incident Type**|**Definition**|**Example(s)**|
|---|---|---|
|**Business Disruption,**<br>**System or Execution**<br>**Failure**|Any type of operational incident that<br>disrupts the provision of an entity’s<br>activities, functions or services|Technology failure, loss of third-<br>party service, Denial of Service<br>(DoS), malware, natural disaster|
|**Compromise***<br>_(non-disruptive)_|(Non-disruptive) Violation of the security<br>of an information system|Account compromise, intrusion,<br>defacement, resource hijacking|
|**Data Breach***|Compromise of security that leads to the<br>accidental or unlawful destruction, loss,<br>alteration, unauthorised disclosure of, or<br>access to data transmitted, stored or<br>otherwise processed|Data leakage, data loss, data<br>manipulation|
|**Financial Theft / Fraud**|A deliberate act to obtain unauthorised<br>financial benefit|Theft of funds via digital channel|
|**Information Disorder**|The spread of false or reality-based<br>information, whether malicious or not|Misinformation, disinformation,<br>malinformation|

_*FSB Cyber Lexicon definitions_

<!-- page 57 -->

# Annex D: Incident Discovery Method

||**Discovery Method**<br>Actor Disclosure|**Description**<br>Announced / informed by threat actor|
|---|---|---|
||Authority / Agency|Reported by (national) competent authority e.g. financial<br>authority, cyber security agency|
||Law Enforcement|Reported by domestic or international law enforcement<br>agency (LEA) e.g. police, national crime agency, Interpol|
||Third Party|Reported by one of the reporting entity’s external<br>dependencies e.g. managed service provider, vendor|
|**External**|Customer / Client|Reported by consumer(s) of the reporting entity’s<br>services e.g. counterparty|
||Peer / Competitor|Reported by another regulated entity e.g. via<br>collaborative information sharing platform|
||External Audit|Discovered following a review performed by external<br>auditors e.g. perimeter scanning service provider|
||Monitoring service|Reported by external monitoring provider e.g. security<br>event monitoring service|
||Unrelated party|Reported by party with no relationship to the reporting<br>entity e.g. bug bounty hunter|
||Unknown|Reported by anonymous or unidentified external entity|
||Incident Response|Discovered while responding to another incident|
||Security Operations Centre|Discovered by dedicated security function as part of<br>business-as-usual activities|
|**Internal**|Existing Detection Technique|Discovered using existing monitoring tools e.g. intrusion<br>detection, log monitoring|
||Internal Audit|Discovered following a review performed by internal<br>auditors|
||Staff|Reported by contracted staff at reporting entity|
||Unknown|Reported by anonymous or unidentified internal entity|
|**Unknown**||Reported from unknown source|
|**Other**||_(include within incident description)_|

<!-- page 58 -->

# Annex E: Standardised Severity

|**Severity L**<br>_chan_|**evel**_(incl. description and step_<br>_ge transition statements)_|**Additional context**_(may be observed)_|
|---|---|---|
|**Nil**|Not requiring any form of<br>incident response||
|▼_Incident r_|_esponse managed as part of bus_|_iness-as-usual activities_|
|**Negligible**<br>▼_Specific a_|Localised incident being<br>handled in line with**standard**<br>**operating procedures**<br>without need for bespoke<br>intervention<br>_nd coordinated response require_|• Incident handled using established procedures<br>without the need for tailored response or<br>supplemental resources<br>_d to manage incident_|
|**Low**<br>▼_Invocatio_|**Escalated**incident response<br>mode within relevant<br>functional units<br>_n_ _of crisis management arrangem_<br>|• Escalation within affected functional unit (e.g.<br>operations / technology / SOC) is sufficient for<br>response<br>• May designate a named incident coordinator or<br>incident response team (IRT)<br>• Crisis escalation procedures have not been<br>activated<br>_ents_|
|**Medium**<br>▼_Crisis esc_|**Crisis management**<br>arrangements are invoked<br>_alation to most senior level_<br>|• Need for coordinated organisational response<br>• Constant internal communication flows<br>• Activation of crisis communication strategies|
|**High**|Escalated to the**most**<br>**senior crisis command**<br>**structure**that holds ultimate<br>responsibility for the handling<br>and outcome of the incident|• Strategic crisis response led from most senior<br>command structure within affected entity<br>• Significant threat(s) to the safety and soundness of<br>the affected entity|
|▼_Crisis ma_|<br>_nagement becomes a collective r_|_esponsibility_|
|**Extreme**|Incident is treated with the<br>utmost severity, where the<br>affected entity’s**survival or**<br>**orderly functioning**of the<br>sector is at stake|• Sectoral crisis response arrangements have been<br>invoked<br>• Real and imminent risk to the safety and soundness<br>of the affected entity|

<!-- page 59 -->

# Annex F: Service Disruption Type

|**Service dis**|**ruption type**|**Description**|
|---|---|---|
|**Availability**<br>|Total|Service is completely unavailable to its external end users|
|**Loss**|Partial|A subset of the service’s features/components is unavailable to<br>its external end users|
||Intermittent|Service is occasionally unavailable (total or partial) at either<br>regular or irregular intervals|
||Degradation|Service is operating below predefined acceptable service levels|
|**Integrity Loss**|Manipulation|Creation, addition, duplication, modification, re-sequencing or<br>deletion of information related to service|
||Corruption|Information related to service in unreadable, but recoverable or<br>can be reconstituted|
||Destruction|Information related to service has been irrevocably lost|
|**Confidentiality**<br>**Loss**|Unintended /<br>Unauthorised<br>disclosure|The exposure of information to entities not authorised access to<br>the information (e.g. data leakage)|
||Unauthorised<br>acquisition|Gaining access to and/or retrieving information without valid<br>authorisation (e.g. data exfiltration, interception)|
|**Loss of Trust**|Impersonation|Service identity is assumed or mimicked by an unauthorised<br>entity (e.g. cloned identity, man-in-the-middle)|
||Disinformation|Intentional dissemination of false information, with an end goal<br>of misleading, confusing or manipulating an audience|
||Rumour /<br>Speculation|Spread of information without confirmation of its veracity|
|**Unknown**||Nature of the service disruption yet to be confirmed|
|**Other**||Service disruption type does not match pre-defined categories|

<!-- page 60 -->

# Annex G: ISO 20022 Business Areas<sup>30</sup>

|**Business Area (BA) Grouping**|**Business Areas within ISO 20022**|
|---|---|
|**Card Payments & Related**<br>**Transactions**|Acceptor to Acquirer Card Transactions, Acquirer to Issuer Card<br>Transactions, Sale to POI Card Transactions, ATM Card<br>Transactions, Card Administration, POI Management, ATM<br>Management, Fee collection, Payment Token Management,<br>Network Management, File Management, Settlement Reporting,<br>Fraud Reporting and Disposition|
|**Payments & Cash Management**|Payments Initiation, Payments Clearing and Settlement, Cash<br>Management, Payments Remittance Advice|
|**Trade Services**|Trade Services Initiation, Trade Services, Trade Services<br>Management|
|**Securities**|Securities Issuance, Securities Trade Initiation, Securities Trade,<br>Securities Clearing, Securities Settlement, Securities<br>Management, Securities Events|
|**Foreign Exchange**|Foreign Exchange Trade Initiation, Foreign Exchange Trade,<br>Foreign Exchange Management|
|**Bank Loan/Deposit**|Bank Loan Trade Initiation, Bank Loan Trade, Bank Loan<br>Management|
|**Derivatives**|Derivatives Trade Initiation, Derivatives Trade, Derivatives<br>Management|
|**Commodities**|Commodities Trade Initiation, Commodities Trade, Commodities<br>Management|
|**Syndicated Loans**|Syndicated Loan Initiation, Syndicated Loan, Syndicated Loan<br>Management|
|**Miscellaneous/Generic**|Account Management, Administration, Authorities, Collateral,<br>Reference Data|
|**Not Applicable**|No transaction type associated with affected service|
|**Other**|Other type of transaction not covered by ISO 20022|

> 30   ISO (2017), _<u>ISO 20022 Business Areas</u>_ (augmented with not applicable and other types).

<!-- page 61 -->

# Annex H: Resource Type

|**Res**|**ource type**|**Description / Examples**(non-exhaustive)|
|---|---|---|
|**People**||Employees (and their associated skill, talents or abilities)|
|**Property**||Buildings, equipment, machinery, vehicles, land, office space,<br>office equipment, furnishings|
|**Technology**|ICT (Information &<br>Communication<br>Technology)<br>hardware|Storage equipment, servers, mainframes, back-up facilities,<br>desktop equipment, network equipment, communications,<br>voice services|
||OT (Operational<br>Technology)<br>hardware|Building management control systems, SCADA systems,<br>Industrial Controls Systems (ICS), Distributed Controls<br>Systems, Intrusion Detection Systems, Physical Access<br>Control Systems, Emergency Management Systems|
||Software|Operating systems (incl. virtual), applications (internal or<br>third-party developed), middleware components, web<br>components|
|**Information**|Datastore|Persistent and structured repositories of information (e.g.<br>RDBMS, key/value stores, document stores)|
||File-based data|Electronic or physical store of information|
||Code|In-house developed|
||Third party library|Purchased or open-source library used by reporting entity|
||Archived<br>information|Collection of data held within a repository for long-term<br>retention|

<!-- page 62 -->

# Annex I: Resource Properties<sup>31</sup>

|**Property**|**Description**|
|---|---|
|**Availability**|property of being accessible and usable on demand by an authorised entity|
|**Integrity**|property of accuracy and completeness|
|**Confidentiality**|property that information is neither made available nor disclosed to unauthorised<br>individuals, entities, processes or systems|
|**Authenticity**|property that an entity is what it claims to be|
|**Accountability**|property that ensures that the actions of an entity may be traced uniquely to that<br>entity|
|**Non-repudiation**|ability to prove the occurrence of a claimed event or action and its originating<br>entities|
|**Reliability**|property of consistent intended behaviour and results|

> 31  FSB (2018). from definition of _cyber security_

<!-- page 63 -->

# Annex J: Financial Impact Scale

|**Impact Lev**<br>_chang_|**el**_(incl. description and step_<br>_e transition statements)_|**Additional context**_(may be observed)_|
|---|---|---|
|**None**|No financial impact observed||
|▼_Financial im_|_pact observed or expected_<br>||
|**Insignificant**|**Inconsequential**financial<br>loss recorded|• May involve minimal expense that is absorbed<br>within existing budgets|
|▼_Losses ext_|_end beyond typical operating par_<br>|<br>_ameters for affected business line(s)_|
|**Minor**<br>▼_Losses bec_|**Limited**financial losses<br>arising from direct or indirect<br>costs associated with the<br>incident<br>_ome an organisational concern_<br>|• Financial impact can be absorbed using entity-wide<br>provisions for operational risk loss events<br>• Not yet detrimental to overall entity profitability<br>_and draw on available sources of funding_|
|**Moderate**|Considerable financial losses<br>occurring,**but can be**<br>**absorbed**|• Negatively impacting on entity profitability<br>• Losses can be contained through cost-cutting<br>measures|
|▼_Entity is no_|_longer able to absorb mounting_<br>|• Liquidity adequacy and/or capital position is<br>deteriorating<br>_losses_|
|**Substantial**<br>▼_Entity is no_|Entity in**financial difficulty**,<br>with increased exposure to<br>liquidity risk or losses that<br>can no longer be absorbed<br>_longer able to adequately functi_|• Increasing risk that the entity will make use of<br>external (e.g. central bank) funding or perform<br>material adjustments to business model to satisfy<br>liquidity requirements<br>• Capital requirements may be breached if recovery<br>plan is unsuccessful<br>_on without external intervention_|
|**Severe**|Entity in**financial distress**<br>**or insolvent**, and unable to<br>meet or pay its financial<br>obligations|• Entity on verge of no longer being viable (gone<br>concern)<br>• Imminent possibility of one or more authorities<br>withdrawing authorisation and/or resolution,<br>winding-up or insolvent run-off being triggered|

<!-- page 64 -->

# Annex K: Operational Impact Scale

|**Impact Lev**<br>_chang_|**el**_(incl. description and step_<br>_e transition statements)_|**Additional context**_(may be observed)_|
|---|---|---|
|**None**|No operational impact<br>observed||
|▼_Operationa_|_l impact observed or expected_||
|**Insignificant**|Degradation in provision or<br>safeguarding of non-critical<br>services or resources|• Disruption to underlying resources managed using<br>entity’s existing recovery arrangements<br>• Compromise of information that has no lasting<br>effect|
|▼_Non-critical_|_failure_||
|**Minor**|**Failure or consequential**<br>**compromise**of non-critical<br>services or resourcesOR<br>**limited degradation**in<br>provision of critical services<br>or resources|• Non-critical services or resources affected<br>• Limited deterioration in provision of critical services<br>and / or availability of resources<br>• Compromise of information has limited implications|
|▼_Disruption t_|_o critical services or resources_<br>||
|**Moderate**<br>▼_Substantive_|Provision or safeguarding of<br>one or more**critical**services<br>or resources is adversely<br>affected<br>_intolerable dysfunction_|• Deterioration in provision of critical services and/or<br>availability of resources<br>• No large-scale impact in terms of proportion of<br>resources affected<br>• Compromise of information has noticeable<br>implications in terms of sensitivity or volume|
|**Substantial**<br>▼_No longer a_|Critical services or resources<br>affected such that**key**<br>**business objectives are**<br>**not met**<br>_ble to operate core business fun_|• Tolerable levels of disruption for critical service(s)<br>breached<br>• Recovery is possible but has a degree of<br>uncertainty, complexity and effort<br>• Large scale impact in terms of proportion of<br>resources affected<br>• Compromise of information is extensive in terms of<br>sensitivity or volume<br>_ction(s)_|
|**Severe**|Sustained operational impact<br>preventing the entity**from**<br>**achieving its mission**|• Irrevocable loss of critical services or resources<br>which prevents the entity from operating (e.g.<br>operational paralysis)<br>• All recovery options are exhausted|

<!-- page 65 -->

# Annex L: Reputational Impact Scale

|**Impact Lev**<br>_chang_|**el**_(incl. description and step_<br>_e transition statements)_|**Additional context**_(may be observed)_|
|---|---|---|
|**None**|No reputational impact<br>observed||
|▼_Adverse re_|_action associated with incident is_|_identified_|
|**Insignificant**|**Isolated**instance(s) of<br>criticism / negative reaction<br>from a small number of<br>external parties|• Limited or localised negative coverage or customer<br>frustration / complaint<br>• No press exposure<br>• No notable effect on reputation / image<br>• Can be handled by the entity’s standard<br>communication protocols or complaint handling<br>processes|
|▼_Gathering n_|_egative momentum broadening_|_into local mainstream coverage_|
|**Minor**<br>▼_Escalating_|Multiple**regional**instances<br>of criticism / negative<br>reaction by external parties<br>_concern which triggers national i_|• Temporary coverage by local media<br>• Local public opinion aware<br>• Social media trending<br>• Minor short-term, but recoverable, effect on<br>reputation<br>• Specific communications issued by affected entity<br>in response to incident<br>• Few complaints received from customers<br>_nterest or official critique_|
|**Moderate**<br>▼_Loss in bra_|Mounting public, institutional<br>or market concern reflecting<br>a deterioration in<br>**stakeholder confidence**<br>_nd value, prospects, or market s_|• Extended local or one-time national media<br>coverage within the entity’s primary region of<br>operation<br>• Social media trending with moderate levels of<br>engagement and visibility<br>• Negative commentary and interest from officials<br>(e.g. political or authority) representatives<br>• No loss of core customer trust but repetitive<br>complaints received from customers<br>_hare_|
|**Substantial**|Potential for reputational<br>damage driven by<br>**widespread**social, national,<br>and mainstream media<br>coverage or public scrutiny|• Persistent and intense negative media coverage,<br>expanding to front page articles or international<br>media interest<br>• Loss of confidence amongst customers, peer group<br>or investors<br>• Public censure from official representatives<br>• Large numbers of repetitive complaints received<br>from different customer segments|

<!-- page 66 -->

|**Impact Lev**<br>_change_|**el**_(incl. description and step_<br>_transition statements)_|**Additional context**_(may be observed)_|
|---|---|---|
|▼_Extensive lo_<br>_expectations_|_ss of trust or confidence in ent_|_ity’s ability to meet external end user or market_|
|**Severe**|**Reputational damage**as a<br>result of prolonged social,<br>national and mainstream<br>media coverage or public<br>scrutiny|• Long-term or severe repercussions for brand or<br>market value, potentially beyond repair<br>• Large-scale loss of customer trust, potential<br>shareholder and regulatory actions<br>• Reputational impacts extending to affiliated entities,<br>markets or locale|

<!-- page 67 -->

# Annex M: External Impact Scale

|**Impact Lev**<br>_chang_|**el**_(incl. description and step_<br>_e transition statements)_|**Additional context**_(may be observed)_|
|---|---|---|
|**None**|No externalised impact<br>observed||
|▼_External pa_|_rties temporarily inconvenience_<br>|_d by incident_|
|**Insignificant**|Momentary expressions of<br>**dissatisfaction**with the<br>obligation of affected entity|• Short-term consumer inconvenience<br>• Alternate channels or mechanisms available to<br>achieve external end user outcomes|
|▼_External pa_|_rties directly or indirectly affecte_<br>|_d such that desired activities are impaired_|
|**Minor**<br>▼_Failure to m_|Incident leads to a<br>**disproportionate level**of<br>disruption or difficulty for<br>external parties<br>_eet stakeholder needs or safeg_<br>|• Continued provision of critical services within<br>tolerable levels despite observable disruption<br>_uard their interests_<br>|
|**Moderate**<br>▼_Impacts lea_|Affected entity**no longer**<br>**meeting expectations**of<br>one or more stakeholder<br>groups<br>_ding to second-order (or greate_|• Failure to meet service level obligations<br>• Mounting consumer detriment (disadvantaged<br>and/or dissatisfied)<br>• Results in restricted access to financial services<br>_r) contagious effects for other entities_|
|**Substantial**<br>▼_Incident is_|Incident leads to resultant<br>failures at, impairment of, or<br>**damaging outcomes**for,<br>dependent stakeholders<br>_beyond the control of affected e_|• Potential for wider ecosystem consequences<br>• Actual harm to consumers, clients, or market<br>integrity or competitiveness<br>• Poses a risk to policyholder protection<br>• Risks stability, integrity and/or confidence in the<br>financial system<br>_ntities_|
|**Severe**|**Impending risk**to orderly<br>running of affected entities,<br>their counterparties, or<br>financial system as a whole|• Serious harm to consumer or client interests<br>• Serious financial consequences for the financial<br>system, other market participants or broader<br>economy|

<!-- page 68 -->

# Annex N: Cause Type

|**Cause T**|**ype**(Level 1 and 2)|**Description**|
|---|---|---|
||Process design and<br>maintenance|Failure to adequately design, document, or implement end-to-end<br>processes (including inputs, outputs, flow, measurements) and<br>subsequently review and maintain on a periodic basis, in line with<br>stakeholder expectations|
|**Internal**<br>**Process**|Roles, responsibilities,<br>and process ownership|Insufficient definition and understanding of process stakeholder roles<br>and responsibilities as well as poor definition of process ownership or<br>poor governance practices|
|<br>**Failures**|Process monitoring and<br>issue escalation|Failure to adequately notify, review, respond to, or escalate abnormal<br>or unexpected conditions about the operation of processes for action<br>by the appropriate personnel.|
||Service level<br>agreements|The lack of agreement among process stakeholders on service<br>expectations that causes a failure to complete expected actions|
|||Unspecified internal process failure|
||Human error|Failure in execution through:<br>• incorrect action (mistake),|
|||• lack of proper knowledge (uninformed),<br>• improper choices (misjudgement),<br>• hasty performance (omission),<br>• failure to act (inaction),|
|**Human**<br>**Causal**<br>**Factors**||• adverse personal conditions (fitness for duty), or<br>• intentional deviation from expected behaviours<br>(contravention)|
||Adverse work<br>environment|Deficiencies in operating environment or organisational culture which<br>adversely affect human performance|
||Management failure|Failure to provide adequate oversight, correct known problems, or<br>supply appropriate human, monetary, or equipment resources<br>necessary to support operations|
|||Unspecified human causal factor|
||Design, development,<br>and testing|Failures resulting from improper or inadequate definition of<br>requirements, failure to adhere to requirements during development,<br>implementation / configuration errors, and ineffective or atypical<br>testing|
||Change control|Changes made to information systems or their configuration by a<br>process lacking appropriate authorisation, review, and rigour|
|**Information**<br>**System**<br>**Failures**|Capacity and<br>performance|Inability to handle a given load or volume of information or inability to<br>complete instructions or process information within acceptable<br>parameters (speed, power consumption, heat load, etc.)|
||Maintenance and<br>obsolescence|Failure resulting from inadequate or insufficient maintenance of<br>information system components, or its operation beyond supported<br>service life|
||Systems complexity or<br>integration|System intricacy or a large number or interrelationships between<br>components or failure of various components of the system to function<br>together or interface correctly|

<!-- page 69 -->

|**Cause T**|**ype**(Level 1 and 2)|**Description**<br>Unspecified information system failure|
|---|---|---|
||Operational failure<br>(excl. security)|Failure to meet expectations or contractual obligations for provision of<br>services or goods, due to ineffective or failed internal processes,<br>people, controls or systems|
|**External**<br>|<br>Security failure|Compromise or data breach at third party or within supply chain which<br>adversely affect assets that have value to the institution|
|**Dependency**<br>**Failures**|<br>Business-driven failure|External dependency failure resulting from provider’s financial<br>inadequacy, legal or regulatory non-compliance, detrimental action(s)<br>leading to reputational damage, or taking incompatible strategic<br>decisions on service provision|
|||Unspecified external dependency failure|
||Natural hazard|Natural process or phenomenon that may cause loss of life, injury or<br>other health impacts, property damage, loss of livelihoods and<br>services, social and economic disruption, or environmental damage<br>(including meteorological, hydrological, geological, and naturally<br>occurring biological and chemical hazards, as well as space weather)|
|**Hazards**|Human-induced hazard|Hazard brought about entirely or predominantly by human activities<br>and choices, and have the potential to endanger exposed populations<br>and environment (including environmental, technological, and societal<br>hazards)|
|||Unspecified hazard|
||DoS / DDoS|**Denial of Service (DoS)**: Prevention of authorised access to<br>information or information systems; or the delaying of information<br>system operations and functions, with resultant loss of availability to<br>authorised users.<br>**Distributed Denial of Service (DDoS)**: A denial of service that is<br>carried out using numerous sources simultaneously.|
||Identity theft|Wrongfully obtaining and using another person’s personal data in<br>some way that involves fraud or deception, typically for economic gain|
||Insider threat|A deliberate act from an insider threat to damage, disrupt or gain<br>unauthorised access to assets|
|**Malicious**|Malware|Software designed with malicious intent containing features or<br>capabilities that can potentially cause harm directly or indirectly to<br>entities or their information systems.|
|**Acts**|Physical manipulation,<br>damage, theft and loss|Actions which adversely affect an entity’s assets in the physical (i.e.<br>tangible, real-world) environment|
||Ransomware|Malware that is used to commit extortion by impairing the use of an<br>information system or its information until a ransom demand is<br>satisfied.|
||Resource hijacking|Leveraging the resources of co-opted information systems to complete<br>resource-intensive tasks, which may impact system and/or hosted<br>service availability.|
||Social engineering<br>(including phishing)|**Social engineering**: A general term for trying to deceive people into<br>revealing information or performing certain actions.<br>**Phishing**: A digital form of social engineering that attempts to acquire<br>private or confidential information by pretending to be a trustworthy<br>entity in an electronic communication.|

<!-- page 70 -->

|**Cause Type**(Level 1 and 2)|**Description**|
|---|---|
|Spam|Abuse of electronic messaging systems to indiscriminately send<br>unsolicited bulk messages|
|Web application<br>targeting|Actions which compromise the cyber security of a web-based<br>application or service (e.g. watering hole attack, exploitation of<br>websites, Internet-accessible applications or remote access services<br>violations)|
||Unspecified malicious act|

<!-- page 71 -->

# Annex O: Origin

||**Origin**(with sub-type where appropriate)|
|---|---|
|**Internal**||
|**Third Party**|Intragroup entity|
||Outsourced service provider|
||Non-outsourced third party|
||Supply chain - Fourth (or greater) party|
||Critical infrastructure / Utility provider|
|**External**|Force majeure (nature and chance)|
||Threat actor (malicious intent)|
||Financial market participant|
||Customer / consumer|
|**Unknown**||
|**Other**||
