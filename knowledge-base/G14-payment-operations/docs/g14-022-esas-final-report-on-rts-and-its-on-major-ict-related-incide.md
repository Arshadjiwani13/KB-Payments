---
document_id: g14-022
title: ESAs — Final report on RTS and ITS on major ICT-related incident reporting under DORA (JC 2024 33)
group: G14
group_title: Payment Operations
also_in:
- G13
source: European Supervisory Authorities (EBA, EIOPA, ESMA) — Joint Committee
regulator: ESAs
jurisdiction: EU
doc_type: standard
tier: 1C
status: in-force
effective_date: '2024-07-17'
licence: public
source_url: https://www.esma.europa.eu/sites/default/files/2024-07/JC_2024-33_-_Final_report_on_the_draft_RTS_and_ITS_on_incident_reporting.pdf
format: pdf
page_count: 128
retrieved: '2026-12-10'
retrieval_status: OK
sha256: d39d2fa1b96e0b4d0d3bfaa862e82995eefb96a0d2d9ed06cff3109991282fb4
converter: pymupdf4llm/2.0
tags:
- esas
- eu
- g14
- psd2
- standard
---

# ESAs — Final report on RTS and ITS on major ICT-related incident reporting under DORA (JC 2024 33)

> **Publisher:** European Supervisory Authorities (EBA, EIOPA, ESMA) — Joint Committee · **Jurisdiction:** EU · **Type:** standard · **Tier:** 1C · **Status:** in-force · **Date:** 2024-07-17  
> **Source:** <https://www.esma.europa.eu/sites/default/files/2024-07/JC_2024-33_-_Final_report_on_the_draft_RTS_and_ITS_on_incident_reporting.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 128 · **Original:** [g14-022-esas-final-report-on-rts-and-its-on-major-ict-related-incide.pdf](../originals/g14-022-esas-final-report-on-rts-and-its-on-major-ict-related-incide.pdf)  
> DORA incident reporting content, templates and timelines (initial 4h/24h, intermediate 72h, final 1 month); replaced PSD2 major incident GL

---

<!-- page 1 -->

JC 2024 33

17 July 2024

# Final Report

Draft Regulatory Technical Standards

on the content of the notification and reports for major incidents and significant cyber threats and determining the time limits for reporting major incidents

and

Draft Implementing Technical Standards

On the standard forms, templates and procedures for financial entities to report a major incident and to notify a significant cyber threat

<!-- page 2 -->

# Contents

|1.|Executive Summary|3|
|---|---|---|
|2.|List of abbreviations|4|
|3.|Background and rationale|5|
|4.|Draft regulatory technical standards|15|
|5.|Draft implementing technical standards|21|
|6.|Accompanying documents|84|

<!-- page 3 -->

FINAL REPORT ON RTS AND ITS ON CONTENT, FORMAT, TIMELINES AND PROCEDURES FOR REPORTING OF MAJOR INCIDENTS AND SIGNIFICANT CYBER THREATS UNDER DORA

# 1. Executive Summary

One of the objectives of Regulation (EU) 2022/2554 on digital operational resilience for the financial sector (DORA) is to harmonise and streamline the ICT-related incident reporting regime for financial entities (FEs) in the European Union (EU).

Article 20 of DORA mandates the European Supervisory Authorities (ESAs) to develop through the Joint Committee and in consultation with the European Central Bank and European Union Agency for Cybersecurity:

- Draft Regulatory Technical Standards (RTS) establishing the content of the reports for ICTrelated incidents and the notification for significant cyber threats, and the time limits for FEs to report these incidents to competent authorities.

- Draft Implementing Technical Standards (ITS) establishing the standard forms, templates and procedures for FEs to report a major ICT-related incident or to notify a significant cyber threat.

Article 20 of DORA further requires the ESAs to ensure that the requirements of the draft RTS and ITS are proportionate and consistent with the approach for incident reporting under Directive (EU) 2022/2555 (NIS2).

The ESAs ran a public consultation between 8 December 2023 June and 4 March 2024. The ESAs received 109 responses to the Consultation paper. The ESAs assessed the concerns raised to decide what, if any, changes should be made to the draft RTS and ITS. In the light of the comments received, the ESAs agreed with some of the proposals and their underlying arguments and have introduced changes to the draft RTS and ITS. These changes are related to the time limits for reporting initial notification, intermediate report and final report, reporting over weekend and bank holidays, aggregated reporting and streamlining the content of the reporting template.

On the reporting time limits, the ESAs have extended the time limit for reporting the intermediate report with up to 24 hours and the final report with at least 72 hours by starting the calculation of the timelines from the submission of the previous notification/report, instead of the moment of classification of the incident as consulted.

On weekend and bank holiday reporting, the ESAs have reduced the scope of incidents that need to be reported, removed the obligation for smaller financial entities to report the initial notification, and have extended the time limit for submission of the notifications and reports by noon at the first working day, instead of within 1-hour as consulted.

In relation to the content of the incident template, the ESAs have streamlined it significantly, by reducing the number of reporting fields from 84 to 59. The ESAs have also simplified the initial notification 7 mandatory fields, so that FEs are able to focus their resources on handling the incident and report essential elements at this early stage of the incident.

Finally, ESAs have introduced aggregated reporting at national level for FEs supervised by a single competent authority, if certain conditions are met.

## Next steps

The final draft RTS will be submitted to the Commission for adoption. Following the adoption, the RTS will be subject to scrutiny by the European Parliament and the Council and then will be published in the Official Journal of the European Union.

<!-- page 4 -->

# 2. List of abbreviations

BRRD - Directive 2014/59/EU

CA – Competent authority

CSIRT – Computer Security Incident Response Team

DORA – Regulation EU 2022/2554 on digital operational resilience for the financial sector ECB – European Central Bank

ENISA – European Union Agency for Cybersecurity

ESAs – European Supervisory Authorities

EU – European Union

FE – financial entity

FR – Final report

GDPR - Regulation (EU) 2016/679

IA – Impact assessment

ICT – Information and communication technology

IORP – Institutions for occupational retirement provision

ITS – Implementing Technical Standards

LEI – Legal Entity Identifier

NIS2 – Directive (EU) 2022/2555 PSD2 – Directive (EU) 2015/2366

RTS – Regulatory Technical Standards

TS – Technical Standards

TPP – third-party provider

<!-- page 5 -->

# 3. Background and rationale

## 3.1 Background

1. One of the objectives of Regulation (EU) 2022/2554 on digital operational resilience for the financial sector (DORA) is to harmonise and streamline the ICT-related incident reporting regime for financial entities (FEs) in the EU. To that end, DORA introduces consistent requirements for FEs on management, classification and reporting of ICT-related incidents.

2. Article 19(1) of DORA prescribes that FEs ‘shall report major ICT-related incidents to the relevant competent authority’. Article 19(4) of DORA, in turn, specifies that FEs ‘may, on voluntary basis, notify significant cyber threats to the relevant competent authorities when they deem the threat to be of relevance to the financial system, service users or clients’.

3. In that regard, Article 20 of DORA mandates the European Supervisory Authorities (ESAs) to develop through the Joint Committee and in consultation with ENISA and the ECB:

   - a) common draft regulatory technical standards (RTS) in order to:

      - (i) establish the content of the reports for major ICT-related incidents in order to reflect the criteria laid down in Article 18(1) and incorporate further elements, such as details for establishing the relevance of the reporting for other Member States and whether it constitutes a major operational or security payment-related incident or not;

      - (ii) determine the time limits for the initial notification and for each report referred to in Article 19(4);

      - (iii) establish the content of the notification for significant cyber threats.

   - b) common draft implementing technical standards (ITS) in order to establish the standard forms, templates and procedures for FEs to report a major ICT-related incident and to notify a significant cyber threat.

4. Article 20 of DORA also specifies that when developing the draft regulatory technical standards, the ESAs shall take into account the size and the overall risk profile of the FE, and the nature, scale and complexity of its services, activities and operations, and in particular, with a view to ensuring that, for the purposes of the reporting time limits, different time limits may reflect, as appropriate, specificities of financial sectors, without prejudice to maintaining a consistent approach to ICT-related incident reporting pursuant to DORA and to Directive (EU) 2022/2555 (NIS2).

5. These RTS and ITS are closely linked to the draft RTS on specifying the criteria for the classification of ICT related incidents, materiality thresholds for major incidents and significant

<!-- page 6 -->

cyber threats under Regulation (EU) 2022/2554, which was published by the ESAs on by 16 January 2024.

6. A Consultation paper (CP) on the draft RTS and ITS was published on 8 December for a threemonth consultation period, which closed on 4 March 2024. The ESAs received 109 responses from a variety of market participants across the financial sector.

7. The ESAs have assessed the responses from the public consultation and have made changes to the draft RTS where relevant. The main issues raised by the stakeholders are presented in Section 7 of this report ‘Accompanying documents’ in the sub-section on feedback from the public consultation. The Rationale section provides an overview of the most prominent aspects raised during the consultation and/or those that resulted in more substantive changes to the draft RTS and ITS.

## 3.2 Rationale

8. The respondents to the public consultation commented on all aspects of the proposed draft RTS. The key points raised that led to changes to the draft RTS are reflected in this section, which focuses on:

   - Proportionality and entity specificities

   - Reporting timelines

   - Reporting over the weekend

   - Interplay between DORA and NIS2

   - Content of the reporting template

   - Aggregated reporting

9. The parts related to the body of the ITS, the significant cyber threats and the general information to be provided in the major incident initial notification, intermediate and final reports remain largely unchanged.

- **_(i) Proportionality and entity specificities_**

- 10.Several respondents were of the view that the RTS and ITS do not fully incorporate the proportionality principle and suggested introducing different timelines reflecting the size and the overall risk profile of the FE, and the nature, scale and complexity of its services, activities and operations. Some of these respondents also highlighted that specificities and time-criticality of the services provided by FEs need to be taken into account in relation to the reporting timelines.

<!-- page 7 -->

- 11.In particular, some of these respondents indicated that the timelines for the initial notification are too short for FEs in the insurance and pension sub-sectors, as well as savings banks, asset managers, investment firms and trade repositories. They indicated that the reporting timelines for the intermediate report should also be extended.

- 12.With regard to proportionality and entity-specificities, the ESAs would like to highlight that:

   - In line with the objectives of DORA to introduce a harmonised and streamlined incident reporting framework and taking into account that often incidents within a group or originating from a TPP may affect different types of FEs, the ESAs have arrived at the view that retaining a harmonised timelines for reporting major incidents is preferrable and did not find compelling reasons why different timelines should apply to different FEs;

   - Proportionality is embedded in the timelines set, which were designed to address to a great extent the specificities of different types of FEs and strike a good balance between the need to allow sufficient time for FEs to handle the incident, while at the same time providing CAs with relevant information about the major incident early enough; and

   - Proportionality is embedded in the approach for classification of major ICT-related incidents set out in the RTS on criteria for classification of major incidents under DORA.

- 13.Nevertheless, the ESAs agree with some of the points raised on proportionality and, to ensure that the draft RTS and ITS are proportionate, introduced the following amendments:

   - The ESAs have reduced the number of reporting fields in the reporting template, including by significantly streamlining the requested information in the initial notification to not put burden on entities while they will be handling the major incident.

   - The ESAs have provided additional time for the reporting of the intermediate report and the final report due to the change in the start of calculating the time from the previous submitted notification/report, instead of the moment of classification of the incident. This means that FEs will have up to one additional day for reporting the intermediate report and up to 3 days (72 hours) more for reporting the final report;

   - The ESAs have narrowed down the scope of mandatory weekend reporting by focusing only on credit institutions, trading venues, central counterparties, other FEs within the scope of NIS2 designated at national level, and entities with significant and systemic impact at national level (based on CAs’ judgement), and by excluding the reporting of incidents having a cross-border impact or those affecting TPPs/FEs as a criterion for requiring reporting over the weekend.

   - The ESAs have clarified the possibility for a few FEs to report major incidents in an aggregated way at national level, thus reducing the reporting effort for entities serviced by a single TPP or operating within a group.

<!-- page 8 -->

#### **_(ii) Reporting timelines_**

- 14.Many respondents were of the view that the reporting timelines are too short and that they should be extended or that the data fields requested should be significantly reduced. The main argument presented is that FEs will be handling the incident at the time of reporting and that some of the information requested requires input from various functions. Some respondents also suggested aligning them further with existing frameworks such as NIS2 and PSD2 and avoiding introducing more stringent requirements than those already in place. In the subsections below, the ESAs have introduced the different views expressed and changes introduced as a result of the public consultation with respect to the initial notification, intermediate and final reports.

#### **Initial notification**

- 15.The majority of the respondents suggested extending the time limits for submission of the initial notification with some respondents finding the 4-hour reporting limit too short for non-critical services and suggested aligning with NIS2 (24h), or aligning with GDPR (72 hours), or that the reporting takes place in the next working day. Several respondents expressed concerns with having two separate deadlines (from the moment of classification and from the moment FEs become aware of the incidents). As part of the rationale provided, respondents highlighted that FEs will be handling the incident at the time of reporting and that some of the information requested requires input from various functions.

- 16.Finally, several respondents were of the view that introducing a time limit for submitting a notification after FEs become aware of the incident may lead to significant overreporting since FEs will be forced to report the incident. Some of them sought clarity on how to approach the reporting of incident that becomes major after 24 hours from detection.

- 17.The ESAs are of the view that the timelines for classification of an incident as major are appropriate since they provide the right balance between the need of CAs to receive information to address potential systemic issues and the need of FEs to focus their resource to handle the incident.

- 18.The ESAs would like to highlight that the envisaged timelines of submitting an initial notification within 4 hours from the classification of the incident but no later than 24 hours from the moment the FE has become aware of the incident provides sufficient flexibility to FEs, especially smaller ones with less complex business models and time criticality of the service, to submit the notification within the 24-hour period if they require more time to handle the incident.

- 19.Nevertheless, the ESAs also acknowledge the need for FEs to prioritise the handling of the incident and not facing reporting burden at these early stages of the incident and have, therefore, reduced the number of reporting fields in the initial notification from 17 to 10 with only 7 mandatory fields.

<!-- page 9 -->

- 20.To reflect the difference in the time-criticality of the service, the ESAs have retained the two separate time limits (from moment of classification and from moment of becoming aware of the incident) for submission of the initial notification.

- 21.Finally, regarding the time limit for submission of initial notification after FEs become aware of the incident, the ESAs are of the view that this should not lead to overreporting since FEs will not be obliged to classify the incident as major if there is no indication it is such. Nevertheless, to acknowledge that there may be situations where an incident has not been classified as major within the first 24 hours after FEs become aware of it, but becomes major afterwards, the ESAs have introduced a new paragraph in Article 6 of the draft RTS.

#### **Intermediate report**

- 22.A large number of respondents were of the view that the proposed timelines of the intermediate report are too short and that they will introduce reporting burden, especially since they are more restrictive than any existing reporting framework. Many of these respondents suggested that the time limit for submitting the intermediate report should start counting from the submission of an initial notification and not from the moment of classification of the incident. The majority have suggested that 3 working days from the submission of the initial notification should work well. Several respondents (mainly from insurance and pension sub-sector) suggested even longer timelines.

- 23.A few respondents highlighted as a rationale for the extension of the timelines the large number of data fields, the need to coordinate between several functions and potential dependency on third-party providers introduce challenge to meet the reporting deadline.

- 24.In addition, some respondents indicated that it is impossible that FEs prepare an intermediate report immediately after the recovery of the activities and suggested that the ESAs introduce a specific time-limit (e.g. 4 hours) for the submission of the report.

- 25.The ESAs agree with the rationale provided and have amended Article 6(1)(b) of the draft RTS by referring to 72 hours from the submission of the initial notification. This should provide additional time for FEs to collect the requested information without posing burden to them while handling the incident.

- 26.In addition, the ESAs have clarified in the same paragraph that the submission of the intermediate report after the regular activities have been recovered should take place without undue delay to allow for time for FEs to prepare the report.

#### **Final report**

- 27.A large number of respondents were of the view that the timelines for submitting a final report should be one month after the submission of the intermediate report (rather than the moment of classification as set out in the Consultation paper). They also indicate that submitting the final

<!-- page 10 -->

report a day after the permanent resolution is unrealistic due to the high number of data fields to be provided. Additional rationale provided by these respondents included that the permanent resolution of the incident takes normally longer than one month after classification of an incident, that there are procedural steps for preparing the report and coordinating internally (especially for large entities), dependencies on third-party providers and the time required for carrying out the root-cause analysis.

- 28.Some respondents also indicated that clarification is needed on the distinction between resolution and permanent resolution of the incident and which one is intended. Relatedly, a few respondents queried whether the final report should be updated in case the permanent resolution takes longer than 1 month. In addition, a few respondents suggested longer timelines since the root cause analysis can at times also take longer than one month.

- 29.The ESAs agree with the concerns expressed and the rationale provided by the respondents and have amended Article 6(1)(c) by requiring the submission of the final report no later than 1 month from the submission of the latest intermediate report and have deleted the reference to ‘permanent’ resolution of the incident to clarify that the aim is not covering problem management.

#### **_(iii) Reporting over the weekend_**

- 30.Many respondents were of the view that FEs should not report major incidents over the weekend but only during business hours. In addition, several respondents indicated that the intermediate and final report should be reported only during business hours. The rationale provided by the respondents was that reporting 24/7 will have a negative impact on the FEs and pose reporting burden by adding extra cost of maintaining operational staff at no apparent added value.

- 31.Moreover, many respondents viewed the 1-hour deadline for reporting the incident in the following working day as inadequate and posing unnecessary burden. Most of them suggested extending this deadline to 4 hours.

- 32.Finally, some respondents indicated that reporting over the weekend should apply to significant and large institutions only that have a systemic impact. They viewed that many incidents have a cross-border impact and/or affect another FE, thus posing the risk of very wide scope of the reporting obligation over the weekend.

- 33.The ESAs agree with the rationale provided by the respondents and have amended the draft RTS to address the issues raised, including ensuring a more proportionate approach, namely by:

   - not requiring reporting of a final report over the weekend;

<!-- page 11 -->

- extending the exemption to the initial notification so that not all FEs will be required to maintain a 24/7 incident reporting support function;

   - requiring the submission of an initial notification and intermediate report over the weekend only by significant or systemic institutions at EU and national level, as well as critical or important entities under NIS2.

   - removing the reference to ‘from where the major incident has an impact in another Member State or to another financial entity’ from Article 6(3) of the draft RTS to decrease the scope of weekend reporting for non-systemic and significant FEs; and

   - increasing the time-limit for submission of an initial notification, intermediate and final reports in the working day following a weekend or a bank holiday from 1 hours after the start of business hours to 12:00 of the working day.

- **_(iv) Interplay between DORA and NIS2_**

- 34.Several respondents suggested ensuring further consistency between DORA and NIS2 by ensuring the timelines for incident reporting are consistent and the information requested.

- 35.The ESAs would like to highlight that the proposed requirements for reporting major ICT-related incidents have already been much aligned and made consistent with NIS2 in line with the requirements of Article 20 of DORA. It should also be noted that Article 4 of NIS2 introduces the _lex specialis_ regime of DORA (being a sector-specific legislation) over NIS2 and provides that the reporting requirements for major incidents under such sector-specific legislation should be ‘at least equivalent in effect’ to those laid down in NIS2. The ESAs would like to clarify that this does not mean that the requirements in relation to the timelines for reporting and the amount of information requested should be identical.

- 36.Following the public consultation, the ESAs assessed whether the proposed requirements in the Consultation paper and the amended requirements following the public consultation were aligned with NIS2. Accordingly, the ESAs arrived at the view that all provisions in the amended RTS and ITS are ‘at least equivalent in effect’ to the requirements in NIS2. In particular:

   - the 24-hour timeline for submission of initial notification after the FE has become aware of the incident were deemed identical to NIS2, with the requirement to submit the initial notification 4 hours after classification being stricter for some larger and more systemic FEs;

   - the timelines for reporting of the intermediate report at the latest within 72 hours from the submission of the initial report in DORA were deemed similar (slightly longer and more relaxed) compared to the requirement to submit incident notification within 72 hours from the moment of classification of the incident in NIS2 (as envisaged in the draft that was publicly consulted). However, since the key attributes required in the incident

<!-- page 12 -->

notification in NIS2 will be required in a high-level way in the initial notification in DORA, which is submitted within 24 hours, and that the intermediate report under DORA requires more information compared to NIS2, in practice the DORA requirements are considered at least equivalent, if not slightly stricter in some aspects, than those set out in NIS2. Moreover, DORA envisages that FEs shall submit an intermediate report to the CA (i) as soon as the status of the original incident has changed significantly and (ii) as soon as the handling of the major ICT-related incident has changed based on new information available. In addition, the RTS envisage a submission of the intermediate report when the incident is resolved and business is back to normal. All these three scenarios allow a submission of an intermediate report before the 72-hour deadline; and

- the timelines for the submission of the final report of one month after the submission of the intermediate report (incident notification under NIS2) were deemed identical to those set out in NIS2.

#### **_(v) Content of the reporting template_**

- 37.Many of the respondents to the public consultation viewed the reporting template for major ICT-related incidents too long, detailed and posing burden to the industry at a time when they will need to be handling an incident. Accordingly, the ESAs have received specific proposals to delete or merge certain data fields, and to move some information requested to the later stages of the incident reporting. The specific and more detailed views are reflected in the Feeback table at the end of this Final report.

- 38.The ESAs have assessed all the points raised by the respondents and the rationale behind. Accordingly, the ESAs have arrived at the view that some changes to the reporting template for major ICT-related incidents should be introduced to avoid posing burden to the industry, especially at the early stages of reporting. In particular, the ESAs have reduced the data fields from the reporting template from 84 to 59 (or 30% decrease) making the reporting template simpler and more efficient. In particular, the ESAs have streamlined the initial notification by requiring only 10 fields, 7 of which mandatory, so that FEs are able to focus their resources on handling the incident and report only essential elements at this early stage of the incident. The table below provides an overview of the change in the data fields included in the template for major incidents.

**Table 1: Changes made to the reporting fields in the template on major incidents**

|**Report**<br>**iiii**|**Mandatory fields**|**Conditional fields**|
|---|---|---|
|**Initial notification**|**i**<br>~~9 ~~=> 7|**ii**<br>~~8 ~~=> 3|
|**iiii**<br>**Intermediate report**|~~16~~=> 14|~~24 ~~=> 21|
|**Final report**|~~12~~=> 7|~~15~~=> 7|
|**TOTAL**|**~~37 ~~=> 28**|**~~47 ~~=> 31**|

**_(vi) Aggregated reporting_**

<!-- page 13 -->

- 39.Many respondents were of the view that it should be possible for ICT third-party providers or for financial groups to submit one aggregated/consolidated report for all affected FEs. They argue that disallowing such aggregated or consolidated reporting will pose reporting burden since:

   - ICT service providers would have to report the same incident multiple times or would have to answer many questions of FEs within the first hours such that they can fill out reports;

   - FEs would need to collect all information about the incident from TPPs, including intragroup providers;

   - Financial groups would need to report the same incident multiple times;

   - CAs that have to analyse multiple reports of the same incident and face difficulties in aggregating the impact of the incident.

- 40.Some of these respondents were of the view that the information about the incident should also be reported in an aggregated way without including individual information for each FE. The respondents also proposed that TPPs and financial groups should be allowed to submit one consolidated report including a list of all affected FEs to reduce the burden and to make incident reporting more efficient.

- 41.The ESAs would like to highlight that the CP already envisaged the possibility that there may be cases where several FEs outsource the incident reporting activities to a third-party service provider, including members within a financial group, in accordance with Article 19(5) of DORA and that in these cases, subject to an agreement between the FEs and their CA, it may be possible for said third-party service providers to provide one report at national level for the FEs supervised by the same CA containing the relevant individual information for each FE that would classify the incident as major.

- 42.Having assessed the feedback from the respondents and the arguments presented, the ESAs have decided to introduce explicitly the possibility for submission by an ICT TPPs or intragroup TPPs of a single aggregate report for multiple FEs affected by the same incident. The main rationale for introducing such aggregated reporting is that it provides a holistic overview of the impact of the incident and whether it is of systemic relevance, and to decrease the reporting effort by FEs and CAs. The ESAs also took into account that most of the information about the incident is likely to be available to the TPP if the incident originates from it.

- 43.However, the ESAs have introduced the following conditions to ensure that such aggregated reporting is aligned with the requirements of DORA:

   - The incident originates or is being caused by a TPP;

<!-- page 14 -->

- The third-party provider provides relevant ICT services to more than one FE or to a group, in the Member State;

   - The FEs impacted by the incident have outsourced the reporting obligations to a TPP in accordance with Art. 19(5) of DORA and Article 6 of the draft ITS;

   - The impact of the incident is assessed for each FE and has been classified as major individually by each FE covered in the aggregated report;

   - The incident has an impact in a single Member State and the aggregated report relates to FEs, which are supervised by the same competent authority (CA);

   - The aggregated report should contain aggregated information about the impact of the incident on all FEs covered in the report;

   - The aggregated report should not cover information about significant credit institutions and central counterparties, which should always report individually;

   - CAs have explicitly permitted aggregated reporting to those financial entities;

   - CAs can request the submission of an individual report from each FE; and

   - The list of names and LEI codes need to be provided for all FEs covered by the aggregated report.

- 44.Accordingly, the ESAs have introduced in the ITS a new Article 7 on aggregated reporting. The ESAs have also introduced changes to the instruction fields in Annex II to the ITS clarifying how specific information about the incident should be reported in an aggregated manner.

<!-- page 15 -->

# 4. Draft regulatory technical standards

**COMMISSION DELEGATED REGULATION (EU) …/…**

#### **of XXX**

**supplementing Regulation (EU) 2022/2554 of the European Parliament and of the Council with regard to regulatory technical standards specifying the content of the reports and notifications for major ICT-related incidents and significant cyber threats and the time limits for reporting of these incidents**

##### **(Text with EEA relevance)**

#### THE EUROPEAN COMMISSION,

Having regard to the Treaty on the Functioning of the European Union, Having regard  to Regulation (EU) 2022/2554 of the European Parliament and of the Council of 14 December 2022 on digital operational resilience for the financial sector and amending Regulations (EC) No 1060/2009, (EU) No 648/2012, (EU) No 600/2014, (EU) No 909/2014 and (EU) 2016/1011, and in particular Article 20(a) third subparagraph thereof, Whereas:

- (1) Given that Regulation (EU) 2022/2554 aims to harmonise and streamline incident reporting requirements, and to ensure that competent and other relveant authorities receive all necessary information about the major incident in order to take supervisory actions and to prevent potential spill-over effects, the reports for major incidents submitted from financial entities to competent authorities should provide essential and exhaustive information about the incident, in a consistent and standardised manner for all financial entities within the scope of Regulation (EU) 2022/2554.

- (2) With a view to ensure the harmonisation of the reporting requirements for major incidents and to maintain a consistent approach with Directive (EU) 2022/2555, the time limits for reporting major incidents should be consistent for all types of financial entities. The time limits should also be consistent with, to the greatest extent possible, and at least equivalent in effect to the requirements set out in Directive (EU) 2022/2555.

<!-- page 16 -->

- (3) In order to take proper action, competent authorities need to receive information about the major incident at the very early stages after the incident has been classified as major. Consequently, the timeline for submitting the initial notification should be as short as possible after classification of the incident but also providing flexibility for financial entities, especially for non-time critical service business models, with a longer timeline after financial entities become aware of the incident in case financial entities require more time to handle the incident. To avoid imposing an undue reporting burden to the financial entity at a time when it will be handling with the incident, the content of such initial notification should be limited to the most significant information.

- (4) Given that, after having received the initial notification, competent authorities will need more detailed information about the incident with the intermediate report and the full set of relevant information with the final report to further assess the situation and evaluate supervisory actions they may want to take, the reporting timelines should be such to allow competent authorities to receive the information timely, while ensuring financial entities have sufficient time to obtain complete and accurate information.

- (5) In accordance with the proportionality requirement set out in Article 20(a), second sub-paragraph of Regulation (EU) 2022/2554, the reporting timelines should not pose burden to microenterprises and other financial entities that are not significant. Therefore, the reporting timelines should take into account, in particular weekends and bank holidays.

- (6) Since significant cyber threats are to be reported on a voluntary basis, the requested information should not pose burden to financial entities to obtain and should be more limited than the information requested for major incidents.

- (7) This Regulation is based on the draft regulatory technical standards submitted to the Commission by the European Supervisory Authorities.

- (8) The European Supervisory Authorities have conducted open public consultations on the draft regulatory technical standards on which this Regulation is based, analysed the potential related costs and benefits and requested the advice of the […] Stakeholder Group established in accordance with Article 37 of Regulations (EU) No 1093/2010, 1094/2010 and 1095/2010 of the European Parliament and of the Council<sup>1</sup>

HAS ADOPTED THIS REGULATION:

_Article 1 General provisions_

<!-- page 17 -->

Financial entities shall provide the initial notification, the intermediate report or the final report with the content as set out in this Regulation following the description and instructions as set out in the Implementing Regulation [insert reference once published in OJ].

#### _Article 2_

#### _General information to be provided in the major incident initial notification, intermediate and final reports_

When submitting the initial notification, the intermediate report and the final report, financial entities shall provide the following general information:

- a) the type of report as referred to in Article 19(4) of Regulation (EU)2022/2554;

- b) name, LEI code of the financial entity and specify, which of the type of entities referred to in Article 2(1) of Regulation (EU)2022/2554 it is authorised or registered as;

- c) name and identification code of the entity submitting the report for the financial entity;

- d) names and LEI codes of all financial entities covered in the aggregated report, where applicable.

- e) contact details of the contact persons responsible for communicating with the competent authority;

- f) identification of the parent undertaking of the group, where applicable; and

- g) reporting currency.

#### _Article 3_

#### _Content of initial notifications_

Financial entities shall provide at least the following information about the incident in the initial notification:

- a) incident reference code

- b) date and time of detection and classification of the incident;

- c) description of the incident;

- d) classification criteria that triggered the incident report as set out in [ <mark>Articles 1 to 8 of Delegated Regulation [insert number once published in official journal]</mark> ;

- e) members States impacted by the incident, where applicable;

- f) information on how the incident has been discovered; g) information about the origin of the incident, where available;

- h) indication whether a business continuity plan has been activated;

- i) information about the reclassification of the incident from major to non-major, where applicable; and

- j) other information, where available.

<!-- page 18 -->

#### _Article 4_

_Content of intermediate reports_

Financial entities shall provide at least the following information about the incident in the intermediate report:

- a) incident reference code provided by the competent authority, where applicable;

- b) date and time of occurrence of the incident;

- c) date and time when regular activities have been restored, where applicable;

- d) information about the classification criteria that triggered the incident report;

- e) type of the incident;

- f) threats and techniques used by the threat actor, where applicable;

- g) affected functional areas and business processes; h) affected infrastructure components supporting business processes;

- i) impact on the financial interest of clients;

- j) information about reporting to other authorities;

- k) temporary actions/measures taken or planned to be taken to recover from the incident; and

- l) information on indicators of compromise, where applicable.

_Article 5_

_Content of final reports_

Financial entities shall provide the following information about the incident in the final report:

- a) information about the root causes of the incident

- b) dates and times when the incident was resolved and the root cause addressed;

- c) information on the incident resolution;

- d) information relevant for resolution authorities, where applicable;

- e) information about direct and indirect costs and losses stemming from the incident and information about financial recoveries; and

- f) information about recurring incidents, where applicable.

#### _Article 6_

_Time limits for the initial notification and intermediate report and final reports referred to in Article 19(4) of Regulation (EU)2022/2554_

1. The time limits for the submission of the initial notification and the intermediate and final reports as referred to in Article 19(4)(a) to (c) of Regulation (EU)2022/2554 shall be as follows:

   - a) the initial report shall be submitted as early as possible within 4 hours from the moment of classification of the incident as major, but no later than 24 hours from the moment the financial entity has become aware of the incident;

<!-- page 19 -->

- b) An intermediate report shall be submitted the latest within 72 hours from the submission of the initial notification even where the status or the handling of the incident have not changed as referred to in Article 19(4)(b) of Regulation (EU) 2022/2554. Financial entities shall submit without undue delay an updated intermediate report, in any case, when regular activities have been recovered.

   - c) the final report shall be submitted no later than one month from the submission of the latest updated intermediate report.

2. Where an incident that has not been classified as major within the 24 hours is classified as major at a later stage, the financial entity shall submit the initial notification within the four-hours after the classification of the incident.

3. Where financial entities are unable to submit the initial notification, intermediate report or final report within the timelines as set out in paragraph 1, financial entities shall inform the competent authority without undue delay, but no later than the respective time limit for submission of the notification/report, and shall explain the reasons for the delay.

4. Where the time limit for submission of an initial notification, intermediate report or a final report falls on a weekend day or a bank holiday in the Member State of the reporting financial entity, the financial entity may submit the initial notification, intermediate or final reports by noon of the next working day.

5. Paragraph 4 shall not apply for the submission of an initial notification and an intermediate report by credit institutions, central counterparties, operators of trading venues, and other financial entities identified as essential or important entities pursuant to national rules transposing Article 3 of Directive (EU) 2022/2555, or financial entities declared as significant or systemic by the competent authority. In this case, the financial entities shall apply the time limits set out in paragraph 1.

#### _Article 7_

#### _Content of the voluntary notification of significant cyber threat_

The content of the notification in relation to significant cyber threats in accordance with Article 19(2) of Regulation (EU) 2022/2554 shall cover:

- a) general information about the reporting entity as set out in Article 4;

- b) date and time of detection of the significant cyber threat and any other relevant timestamps related to the threat;

- c) description of the significant cyber threat;

- d) information about the potential impact of the cyber threat on the financial entity, its clients and/or financial counterparts;

- e) the classification criteria that would have triggered a major incident report, if the cyber threat had materialised;

- f) information about the status of the cyber threat and any changes in the threat activity;

<!-- page 20 -->

- g) description of the actions taken by the financial entity to prevent the materialisation of the significant cyber threats, where applicable; and

- h) information about notification of the cyber threat to other financial entities or authorities;

- i) information on indicators of compromise, where applicable; and

- j) other relevant information, where available.

#### _Article 8_ **Entry into force**

This Regulation shall enter into force on the twentieth day following that of its publication in the _Official Journal of the European Union._

This Regulation shall be binding in its entirety and directly applicable in all Member States. Done at Brussels,

_For the Commission_

The President

<!-- page 21 -->

FINAL REPORT ON RTS AND ITS ON CONTENT, FORMAT, TIMELINES AND PROCEDURES FOR REPORTING OF MAJOR INCIDENTS AND SIGNIFICANT CYBER THREATS UNDER DORA

# 5. Draft implementing technical standards

#### **COMMISSION IMPLEMENTING REGULATION (EU) …/...**

#### **of XXX**

**laying down implementing technical standards for the application of [Regulation (EU) 2022/2554 of the European Parliament and of the Council with regard to the standard forms, templates and procedures for financial entities to report a major ICT-related incident and to notify a significant cyber threat.**

#### **(Text with EEA relevance)**

THE EUROPEAN COMMISSION,

Having regard to the Treaty on the Functioning of the European Union,

Having regard to Regulation (EU) 2022/2554 of the European Parliament and of the Council of 14 December 2022 on digital operational resilience for the financial sector and amending Regulations (EC) No 1060/2009, (EU) No 648/2012, (EU) No 600/2014, (EU) No 909/2014 and (EU) 2016/1011 and in particular Article 20 (b) thereof,

Whereas:

1. In order to ensure consistent reporting of major incidents and submission of good quality data, it should be specified which data fields need to be provided by financial entities at various stages of the reporting, when providing initial notification, intermediate and final reports as referred to in Article 19(4) of Regulation (EU) 2024/2554<sup>2</sup> . It is important that information provided over the different reporting stages until the final report is presented in a way that allows for a single overview. Therefore, there should be a single template which covers all necessary information

> 2 Regulation (EU) 2022/2554 of the European Parliament and of the Council of 14 December 2022 on digital operational resilience for the financial sector and amending Regulations (EC) No 1060/2009, (EU) No 648/2012, (EU) No 600/2014, <u>(EU) No 909/2014 and (EU) 2016/1011 (OJ L 333, 27.12.2022, p. 1–79)</u>

<!-- page 22 -->

throughout the reporting stages that should be used for the submission of the initial notification, the intermediate and final report.

2. Financial entities should complete those data fields of the template, which correspond to the information requirements of the respective notification or report. However, where financial entities have information which they are required to provide at a later reporting stage, i.e. the intermediate or final report as relevant, they should be allowed to anticipate that data and complete those data fields and provide to the competent authorities.

3. The design of the template and data fields should also enable the reporting of multiple or recurring incidents, since those incidents may constitute a major incident in accordance with Commission Delegated Regulation specifying Article 18(3) of Regulation (EU) 2022/2554.

4. In order to ensure accurate and up to date information, financial entities should update the previously submitted information when submitting the intermediate and final report, respectively, and should reclassify major incidents as non-major, where necessary.

5. The legal identification of entities within the scope of this Implementing Regulation should be aligned with the identifiers specified in the Commission Implementing Regulation specifying Art. 28(9) of Regulation (EU) 2022/2554.

6. To identify more easily the impact of an incident having occurred at or being caused by a third-party provider affecting multiple financial entities within a single Member State, and to reduce the reporting effort for financial entities, the reporting template should allow for the submission of an aggregated report covering aggregated information about the impact of the incident on all impacted financial entities that have classified the incident as major.

7. The design of the template should be technology and reporting format neutral to allow for its integration into various incident reporting solutions that already exist or may be developed for the implementation of the requirements of the Regulation (EU) 2022/2554.

8. The design of the reporting templates and data fields should facilitate the reporting of major ICT-related incidents by third parties to whom financial entities outsourced their reporting obligation in accordance with Article 19(5) of Regulation (EU) 2022/2554.

9. This Regulation is based on the draft implementing technical standards submitted to the Commission by the European Supervisory Authorities (ESAs).

10. The ESAs have conducted open public consultations on the draft implementing technical standards on which this Regulation is based, analysed the potential related costs and benefits and requested the advice of the Banking Stakeholder Group established in accordance with Article 37 of Regulations (EU) No 1093/2010, 1094/2010, 1095/2010 of the European Parliament and of the Council,

<!-- page 23 -->

#### HAS ADOPTED THIS REGULATION:

#### _Article 1_

#### **Standard form for reporting of ICT-related major incidents**

1. Financial entities shall use the template in Annex I to submit the initial notification, intermediate and final report as follows:

   - (a) Where an initial notification is submitted, financial entities shall complete the data fields of the template which correspond to the information to be provided in accordance with Article 3 of Commission Delegated Regulation specifying Article 20a of Regulation (EU) 2022/2554.  Financial entities may complete data fields, the completion of which is not required for an initial notification, but for an intermediate or final report, where they have the relevant information.

   - (b) Where an intermediate report is submitted, financial entities shall complete the data fields of the template which correspond to the information to be provided in accordance with Article 4 of Commission Delegated Regulation specifying Article 20a of Regulation (EU) 2022/2554. Financial entities may complete data fields, the completion of which is not required for the intermediate report, but for the final report, where they have the relevant information.

   - (c) Where a final report is submitted, financial entities shall complete the data fields of the template be completed which correspond to the information to be provided in accordance with Article 5 of Commission Delegated Regulation specifying Article 20a of Regulation (EU) 2022/2554.

2. Financial entities shall ensure that the information contained in the initial notification, intermediate and final report is complete and accurate .

3. Where accurate data is not available at the time of reporting for the initial notification or the intermediate report, the financial entity shall provide estimated values based on other available data and information to the extent possible.

4. When submitting an intermediate or final report, financial entities shall update, where applicable, the information that was previously provided with the initial notification or the intermediate report.

5. Financial entities shall follow the data glossary and instructions set out in Annex II when completing the template in Annex I.

#### _Article 2_

#### **Submission of initial notification, intermediate and final reports together**

Financial entities may combine the submission of the initial notification, intermediate report and/or final report to provide two or all of those at the same time, where regular activities have been recovered and/or the root cause analysis has been completed, provided that the

<!-- page 24 -->

timelines set out in Article 6 of the Commission Delegated Regulation specifying Article 20a of Regulation (EU) 2022/2554 are met.

#### _Article 3_

#### **Recurring incidents**

Where the information is provided for recurring incidents, which do not individually meet the criteria for a major ICT related incident but do so cumulatively in accordance with Article 8(2) of Commission Delegated Regulation specifying Article 18(3) of Regulation (EU) 2022/2554, financial entities shall provide aggregated information regarding such incidents.

#### _Article 4_

#### **Use of secure channels in case of deviation from established channels or time limits**

1. Financial entities shall use secure electronic channels set out by their competent authority to submit  the initial notification and intermediate and final reports .

2. Where financial entities are unable to use established channels to submit incident notifications or reports to their competent authority, financial entities shall inform the competent authority about the major incident through other secure means, after consulting with or as previously agreed with the competent authority. If required by the competent authority, financial entities shall resubmit the initial notification, intermediate or final report through the established channels under paragraph 1 once they are able to do so.

#### _Article 5_

#### **Reclassification of major incidents**

Where after further assessment of the incident, the financial entity reaches the conclusion that the incident previously reported as major at no time fulfilled the classification criteria and thresholds in accordance with Article 18(4) of Commission Delegated Regulation specifying Article 18(3) of Regulation (EU) 2022/2554, the financial entity shall indicate it has reclassified the incident from major to non-major and shall submit the information related to the reclassification of the major incident as non-major by completing the template in Annex II in relation to the fields ‘type of report’ and ‘other information’.

#### _Article 6_

#### **Notification of outsourcing of the reporting obligation**

Where financial entities intend to outsource the incident reporting obligation in accordance with Article 19(5) of Regulation (EU) 2022/2554, including where such outsourcing will be part of a general and/or long-term outsourcing arrangement, they shall inform their competent authority prior to the first notification or reporting under such an arrangement and the latest as soon as the outsourcing arrangement has been concluded. Financial entities shall

<!-- page 25 -->

provide to the competent authority the name, contact details, and an identification code of the third-party that will submit the incident notifications or reports for them. Financial entities shall also inform their competent authority, where such outsourcing no longer takes place or has been cancelled.

#### _Article 7_

#### **Aggregated reporting**

1. A third-party provider, to whom reporting obligations have been outsourced, may aggregate the information about a major ICT-related incident impacting multiple financial entities in one single notification or report, and submit it to the competent authority for all impacted financial entities, provided that all of the following conditions are met:

   - a) the major incidents to be reported originate from or is being caused by a third-party provider;

   - b) this third-party provider provides the relevant ICT service to more than one financial entity, or to a group, in the Member State;

   - c) the incident is classified as major individually by each financial entity covered in the aggregated report,

   - d) the incident affects financial entities within a single Member State and the aggregated report relates to financial entities which are supervised by the same competent authority;

   - e) the financial entities affected by the incident have outsourced reporting obligations to a third-party provider in accordance with Art. 19(5) of Regulation (EU) 2022/2554 and Article 6 of this Regulation, and

   - f) competent authorities have explicitly permitted aggregated reporting to those financial entities.

2. Significant credit institutions in accordance with Article 6(4) of Regulation (EU) No 1024/2013, operators of trading venues and central counterparties shall be required to submit an incident notification or report at solo level to their competent authority.

3. Upon request by the competent authority, financial entities shall submit a separate individual incident notification or report.

#### _Article 8_

#### **Standard form for voluntary reporting of notification of significant cyber threats**

1. When notifying the competent authorities of significant cyber threats in accordance with Article 19(2) of Regulation (EU) 2022/2554, financial entities shall use the template in Annex III and follow the data glossary and instructions set out Annex IV.

2. Financial entities shall ensure that the information contained in the cyber threat notification is complete and accurate.

<!-- page 26 -->

_Article 9_

#### **Entry into force and application**

This Regulation shall enter into force on the twentieth day following that of its publication in the _Official Journal of the European Union_

This Regulation shall be binding in its entirety and directly applicable in all Member States. Done at Brussels,

_For the Commission The President_

<!-- page 27 -->

#### **<u>ANNEX I</u>**

##### **Templates for the reporting of major incidents**

|**Number**<br>**of field**|**Data field**<br>**iii**|
|---|---|
||**General information about the financial entity**|
|1.1|Type of report<br>i ti|
|1.2|Name of the entity submitting the report<br>iii    i ti|
|1.3|Identification code of the entity submitting the report<br>f i i|
|1.4|Type of the affected financial entity<br>i i f|
|1.5|Name of the financial entity affected<br>i i f|
|1.6|LEI code of the financial entity affected|
|1.7|Primary contact person name|
|1.8|Primarycontactperson email|
|1.9|Primarycontactperson telephone|
|1.10|Second contactperson name|
|1.11|Second contactperson email|
|1.12|Second contactperson telephone<br>i|
|1.13|Name of the ultimateparent undertaking<br>i|
|1.14|LEI code of the ultimateparent undertaking<br>i|
|1.15|Reportingcurrency<br>**iiii**|
||**Content of the initial notification**<br>i i|
|2.1|Incident reference codeprovided bythe financial entity<br>i  i|
|2.2|Date and time of detection of the incident<br>i  ii|
|2.3|Date and time of classification of the incident as major<br>i|
|2.4|Description of the incident|

<!-- page 28 -->

|**Number**<br>**of field**|**Data field**<br>ii|
|---|---|
|2.5|Classification criteria that triggered the incident report|
|2.6|Materialitythresholds for the classification criterion ‘Geographical spread’|
|2.7|Discoveryof the incident|
|2.8|Indication whether the incident originates from a third-party provider or another financial entity<br>ii   ii|
|2.9|Activation of business continuity plan,if activated|
|2.10|Other information|
||**Content of the intermediate report**|
|3.1|Incident reference codeprovided bythe competent authority<br>i|
|3.2|Date and time of occurrence of the incident<br>iiii|
|3.3|Date and time when services,activities and/or operations have been restored|
|3.4|Number of clients affected|
|3.5|Percentage of clients affected|
|3.6|Number of financial counterparts affected|
|3.7|Percentage of financial counterparts affected|
|3.8|Impact on relevant clients or financial counterparts|
|3.9|Number of affected transactions|
|3.10|Percentage of affected transactions<br>f|
|3.11|Value of affected transactions|
|3.12|Information whether the numbers are actual or estimates, or whether there has not been any<br>impact|
|3.13|Reputational impact|
|3.14|Contextual information about the reputational impact|
|3.15|Duration of the incident|
|3.16|Service downtime|
|3.17|Information whether the numbers for duration and service downtime are actual or estimates.|
|3.18|Types of impact in the Member States|

<!-- page 29 -->

|**Number**<br>**of field**|**Data field**<br>i|
|---|---|
|3.19|Description of how the incident has an impact in other Member States|
|3.20|Materialitythresholds for the classification criterion ‘Data losses’<br>i|
|3.21|Description of the data losses|
|3.22|Classification criterion ‘Critical services affected’|
|3.23|Type of the incident|
|3.24|Other types of incidents|
|3.25|Threats and techniques used by the threat actor|
|3.26|Other types of techniques<br>i  f i|
|3.27|Information about affected functional areas and business processes<br>f   i|
|3.28|Affected infrastructure components supporting business processes<br>i  f   i|
|3.29|Information about affected infrastructure components supporting business processes<br>i|
|3.30|Impact on the financial interest of clients<br>i   i|
|3.31|Reporting to other authorities<br>ii   i|
|3.32|Specification of ‘other’ authorities<br>i|
|3.33|Temporary actions/measures taken or planned to be taken to recover from the incident<br>i    i|
|3.34|Description of any temporary actions and measures taken or planned to be taken to recover from<br>the incident|
|3.35|Indicators of compromise<br>**i**|
||**Content of the final report**<br>ii|
|4.1|High-level classification of root causes of the incident<br>ii|
|4.2|Detailed classification of root causes of the incident<br>i ii|
|4.3|Additional classification of root causes of the incident|
|4.4|Other types of root cause types<br>i|
|4.5|Information about the root causes of the incident|

<!-- page 30 -->

|**Number**<br>**of field**|**Data field**<br>i|
|---|---|
|4.6|Incident resolution summary<br>i|
|4.7|Date and time when the incident root cause was addressed<br>i|
|4.8|Date and time when the incident was resolved<br>i    i     f   i|
|4.9|Information if the permanent resolution date of the incident differs from the initially planned<br>implementation date<br>i i  i|
|4.10|Assessment of risk to critical functions for resolution purposes<br>i   i i|
|4.11|Information relevant for resolution authorities|
|4.12|Materiality threshold for the classification criterion ‘Economic impact’|
|4.13|Amount of gross direct and indirect costs and losses|
|4.14|Amount of financial recoveries<br>i|
|4.15|Information whether the non-major incidents have been recurring<br>i|
|4.16|Date and time of occurrence of recurring incidents|

<!-- page 31 -->

#### **<u>ANNEX II</u>**

##### **Data glossary and instructions for the reporting of major incidents**

|**Data field**<br>|**Description**<br>**General information about the**<br>iii    t|**Mandatory**<br>**for initial**<br>**notification**<br>**financial entit**<br>|**Mandatory**<br>**for**<br>**intermediate**<br>**report**<br>**y**<br>|**Mandatory**<br>**for final**<br>**report**<br>|**Field type**<br>|
|---|---|---|---|---|---|
|1.1. Type of<br>report|Indicate the type of incident notification or report being submitted to<br>the competent authority.<br>i ti|Yes|Yes|Yes|Choice:<br>- initial notification<br>- intermediate report<br>- final report<br>- major incident<br>reclassified as non-major|
|1.2. Name of<br>the entity<br>submitting<br>the report|Full legal name of the entity submitting the report.<br>iii    i ti|Yes|Yes|Yes|Alphanumeric|
|1.3.<br>Identification<br>code of the<br>entity<br>submitting<br>the report|Identification code of the entity submitting the report.<br>Where financial entities submit the notification/report, the<br>identification code is to be a Legal Entity Identifier (LEI), which is a<br>unique 20 alphanumeric character code, based on ISO 17442-1:2020.<br>Where a third-party provider submits a report for a financial entity, they<br>can use an identification code as specified in the Commission<br>Implementing Regulation  specifying Art. 28(9) from Regulation (EU)<br>2022/2554.<br>i  i|Yes|Yes|Yes|Alphanumeric<br>i|
|1.4. Type of<br>the affected|Type of the entity under Article 2.1(a)-(t) of DORA for whom the report<br>is submitted.|Yes|Yes|Yes|Choice (multiselect):<br>- credit institution|

<!-- page 32 -->

|**Data field**<br>i|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**<br>ii|
|---|---|---|---|---|---|
|financial<br>entity|In case of aggregated reporting in accordance with Article 7, the<br>different types of financial entities covered in the aggregated report to<br>be selected.||||- payment institution<br>- exempted payment<br>institution<br>- account information<br>service provider<br>- electronic money<br>institution<br>- exempted electronic<br>money institution<br>- investment firm<br>- crypto-asset service<br>provider<br>- issuer of asset-<br>referenced tokens<br>- central securities<br>depository<br>- central counterparty<br>- trading venue<br>- trade repository<br>- manager of alternative<br>investment fund<br>- management company<br>- data reporting service<br>provider|

<!-- page 33 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||i i f||||- insurance and<br>reinsurance undertaking<br>- insurance intermediary,<br>reinsurance intermediary<br>and ancillary insurance<br>intermediary<br>- institution for<br>occupational retirement<br>provision<br>- credit rating agency<br>- administrator of critical<br>benchmarks<br>- crowdfunding service<br>provider<br>- securitisation repository|
|1.5. Name of<br>the financial<br>entity<br>affected|Full legal name of the financial entity affected by the major ICT-related<br>incident and required to report the major incident to their competent<br>authority under Article 19 of Regulation (EU) 2022/2554.<br>In case of aggregated reporting:<br>(a) list of all names of the financial entities affected by the major ICT-<br>related incident, separated by a semicolon.<br>(b) the third-party provider submitting a major incident notification or<br>in an aggregated manner in accordance with Article 7, to list the names|Yes, if the<br>financial<br>entity<br>affected by<br>the<br>incident is<br>different<br>from the<br>entity<br>submitting|Yes, if the<br>financial<br>entity<br>affected by<br>the incident<br>is different<br>from the<br>entity<br>submitting<br>the report|Yes, if the<br>financial<br>entity<br>affected by<br>the<br>incident is<br>different<br>from the<br>entity<br>submitting|Alphanumeric|

<!-- page 34 -->

|**Data field**|**Description**<br>i ii|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||of all financial entities impacted by the incident, separated by a<br>semicolon.|the report<br>and in case<br>of<br>aggregated<br>reporting.|and in case<br>of<br>aggregated<br>reporting|the report<br>and in case<br>of<br>aggregated<br>reporting||
|1.6. LEI code<br>of the<br>financial<br>entity<br>affected|Legal Entity Identifier (LEI) of the financial entity affected by the major<br>ICT-related incident assigned in accordance with the International<br>Organisation for Standardisation.<br>In case of aggregated reporting<br>(a) a list of all LEI codes of the financial entities affected by the<br>major ICT-related incident, separated by a semicolon.<br>(b) the third-party provider submitting a major incident notification<br>or report in an aggregated manner in accordance with Article 7<br>to list the LEI codes of all financial entities impacted by the<br>incident, separated by a semicolon.<br>The order of appearance of LEI codes and FE names has to be the same<br>so that it is possible to match name and LEI.|Yes, if the<br>financial<br>entity<br>affected by<br>the<br>incident is<br>different<br>from the<br>entity<br>submitting<br>the report<br>and in case<br>of<br>aggregated<br>reporting.|Yes, if the<br>financial<br>entity<br>affected by<br>the incident<br>is different<br>from the<br>entity<br>submitting<br>the report<br>and in case<br>of<br>aggregated<br>reporting.|Yes, if the<br>financial<br>entity<br>affected by<br>the<br>incident is<br>different<br>from the<br>entity<br>submitting<br>the report<br>and in case<br>of<br>aggregated<br>reporting|Unique 20 alphanumeric<br>character code, based on<br>ISO 17442-1:2020|
|1.7. Primary<br>contact<br>person name|Name and surname of the primary contact person of the financial entity|Yes|Yes|Yes|Alphanumeric|

<!-- page 35 -->

|**Data field**|**Description**<br>i    i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||In case of aggregated reporting in accordance with Article 7, the name<br>of the primary contact person in the entity submitting the aggregated<br>report.|||||
|1.8. Primary<br>contact<br>person email|Email address of the primary contact person that can be used by the<br>competent authority for follow-up communication<br>In case of aggregated reporting in accordance with Article 7, the email<br>of the primary contact person in the entity submitting the aggregated<br>report.|Yes|Yes|Yes|Alphanumeric|
|1.9. Primary<br>contact<br>person<br>telephone|Telephone number of the primary contact person that can be used by<br>the competent authority for follow-up communication<br>In case of aggregated reporting in accordance with Article 7, the<br>telephone number of the primary contact person in the entity<br>submitting the aggregated report.<br>Telephone number shall be reported with all international prefixes (e.g.<br>+33XXXXXXXXX)|Yes|Yes|Yes|Alphanumeric|
|1.10. Second<br>contact<br>person name|Name and surname of the second contact person or the name of the<br>responsible team of the financial entity or an entity submitting the<br>report on behalf of the financial entity<br>i|Yes|Yes|Yes|Alphanumeric|
|1.11. Second<br>contact<br>person email|i i<br>Email address of the second contact person or a functional email<br>address of the team that can be used by the competent authority for<br>follow-upcommunication|Yes|Yes|Yes|Alphanumeric|
|1.12. Second<br>contact<br>person<br>telephone|i<br>Telephone number of the second contact person or a team that can be<br>used by the competent authority for follow-up communication.<br>Telephone number shall be reported with all international prefixes (e.g.<br>+33XXXXXXXXX)|Yes|Yes|Yes|Alphanumeric|

<!-- page 36 -->

|**Data field**|**Description**<br>i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|1.13. Name<br>of the<br>ultimate<br>parent<br>undertaking|Name of the ultimate parent undertaking of the group in which the<br>affected financial entity belongs to, where applicable<br>i|Yes, if the<br>FE belongs<br>to a group.|Yes, if the FE<br>belongs to a<br>group.|Yes, if the<br>FE belongs<br>to a group.|Alphanumeric|
|1.14. LEI<br>code of the<br>ultimate<br>parent<br>undertaking|LEI of the ultimate parent undertaking of the group in which the<br>affected financial entity belongs to, where applicable. Assigned in<br>accordance with the International Organisation for Standardisation.<br>i|Yes, if the<br>FE belongs<br>to a group.|Yes, if the FE<br>belongs to a<br>group.|Yes, if the<br>FE belongs<br>to a group.|Unique 20 alphanumeric<br>character code, based on<br>ISO 17442-1:2020.|
|1.15.<br>Reporting<br>currency|Currency used for the incident reporting<br>**i**|Yes<br>**iii**|Yes|Yes|Choice populated by<br>using ISO 4217 currency<br>codes|
||**Content of the initial no**<br>i i|**tification**||||
|2.1. Incident<br>reference<br>code<br>provided by<br>the financial<br>entity|**i**<br>Unique reference code issued by the financial entity unequivocally<br>identifying the major incident.<br>In case of aggregated reporting in accordance with Article 7, the<br>incident reference code assigned by the third-party provider.<br>i    i i|**iii**<br>Yes|Yes|Yes|Alphanumeric|
|i<br>2.2. Date and<br>time of<br>detection of<br>the incident|Date and time at which the financial entity has become aware of the<br>ICT-related incident.<br>For recurring incidents, the data and time at which the last ICT-related<br>incident was detected.|Yes|Yes|Yes|ISO 8601 standard UTC<br>(YYYY-MM-DD Thh:<br>mm:ss)|

<!-- page 37 -->

|**Data field**|**Description**<br>i      i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|2.3. Date and<br>time of<br>classification<br>of the<br>incident as<br>major|Date and time when the ICT-related incident was classified as major<br>according to the classification criteria established in Regulation (EU)<br>2023/XXXX<br>i|Yes|Yes|Yes|ISO 8601 standard UTC<br>(YYYY-MM-DD Thh:<br>mm:ss)|
|2.4.<br>Description<br>of the<br>incident|Description of the most relevant aspects of the major ICT-related<br>incident.<br>Financial entities shall provide a high-level overview of the following<br>information such as possible causes, immediate impacts, systems<br>affected, and others. Financial entities, shall include, where known or<br>reasonably expected, whether the incident impacts third-party<br>providers or other financial entities, the type of provider or financial<br>entity, their name and their respective identification codes.<br>In subsequent reports, the field content can evolve over time to reflect<br>the ongoing understanding of the ICT-related incident and include  also<br>a description of any other relevant information about the incident not<br>captured by the data fields, including the internal severity assessment<br>by the financial entity (e.g. very low, low, medium, high, very high) and<br>an indication of the level and name of most senior decision structures<br>that has been involved in response to the incident.|Yes|Yes|Yes|Alphanumeric|

<!-- page 38 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|2.5.<br>Classification<br>criteria that<br>triggered the<br>incident<br>report|Classification criteria under Commission Delegated Regulation<br>specifying Article 18(3) of Regulation (EU) 2022/2554 that have<br>triggered determination of the ICT-related incident as major and<br>subsequent notification and reporting.<br>In the case of aggregated reporting in accordance with Article 7, the<br>classification criteria that have triggered determination of the ICT-<br>related incident as major for at least one or more financial entities.|Yes|Yes|Yes|Choice (multiple):<br>- Clients, financial<br>counterparts and<br>transactions affected<br>- Reputational impact<br>- Duration and service<br>downtime<br>- Geographical spread<br>- Data losses<br>- Critical services affected<br>Economic impact|
|2.6.<br>Materiality<br>thresholds<br>for the<br>classification<br>criterion<br>‘Geographica<br>l spread’|EEA Member States impacted by the ICT-related incident<br>Financial entities shall have regard to Articles 4 and 12 of Commission<br>Delegated Regulation specifying Article 18(3) of Regulation (EU)<br>2022/2554 for more details.<br>i|Yes, if<br>‘Geographi<br>cal spread’<br>threshold is<br>met.|Yes, if<br>‘Geographica<br>l spread’<br>threshold is<br>met.|Yes, if<br>‘Geographic<br>al spread’<br>threshold is<br>met.|Choice (multiple)<br>populated by using ISO<br>3166 ALPHA-2 of the<br>affected countries|
|2.7.<br>Discovery of<br>the incident|Indication of how the incident has been discovered.|Yes|Yes|Yes|Choice:<br>- IT Security<br>- Staff<br>- Internal audit<br>- External audit<br>- Clients|

<!-- page 39 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||||||- Financial counterparts<br>- Third-party provider<br>- Attacker<br>- Monitoring systems<br>- Authority/agency/law<br>enforcement body<br>- Other|
|2.8.<br>Indication<br>whether the<br>incident<br>originates<br>from a third-<br>party<br>provider or<br>another<br>financial<br>entity|Indication whether the incident originates from a third-party provider<br>or another financial entity<br>Financial entities shall indicate whether the incident originates from a<br>third-party provider or another financial entity (including financial<br>entities belonging to the same group as the reporting entity) and the<br>name and identification code of the third-party provider or financial<br>entity.<br>i        ii|Yes, if the<br>incident<br>originates<br>from a<br>third-party<br>provider or<br>another<br>financial<br>entity|Yes, if the<br>incident<br>originates<br>from a third-<br>party<br>provider or<br>another<br>financial<br>entity|Yes, if the<br>incident<br>originates<br>from a third-<br>party<br>provider or<br>another<br>financial<br>entity|Alphanumeric|
|2.9.<br>Activation of<br>business<br>continuity<br>plan, if<br>activated|Indication of whether there has been a formal activation of their<br>business continuity response measures.|Yes|Yes|Yes|Boolean (Yes or No)|

<!-- page 40 -->

|**Data field**|**Description**<br>i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|2.10.  Other<br>information|Any further information not covered in the template.<br>Where the incident has been reclassified as non-major, financial entities<br>shall provide a description of the reasons why the incident does not<br>fulfil the criteria to be considered as major and is not expected to fulfil<br>them any longer before it is resolved.|Yes, if there<br>is other<br>information<br>not<br>covered in<br>the<br>template or<br>if the<br>incident<br>has been<br>reclassified<br>as non-|Yes, if there<br>is other<br>information<br>not covered<br>in the<br>template or<br>if the<br>incident has<br>been<br>reclassified<br>as non-major|Yes, if there<br>is other<br>information<br>not<br>covered in<br>the<br>template or<br>if the<br>incident<br>has been<br>reclassified<br>as non-|Alphanumeric|
|||major.||major||
||**Content of the intermedia**<br>i|**te report**||||
|3.1. Incident<br>reference<br>code<br>provided by<br>the<br>competent<br>authority|Unique reference code assigned by the competent authority at the time<br>of receipt of the initial notification to unequivocally identify the major<br>incident.<br>i|No|Yes, if<br>applicable|Yes, if<br>applicable|Alphanumeric|
|3.2. Date and<br>time of<br>occurrence|Date and time at which the ICT-related incident has occurred, if<br>different from the time of the financial entity has become aware of the<br>incident|No|Yes|Yes|ISO 8601 standard UTC<br>(YYYY-MM-DD Thh:<br>mm:ss)|

<!-- page 41 -->

|**Data field**|**Description**<br>i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|of the<br>incident|For recurring incidents, the date and time at which the last ICT-related<br>incident has occurred|||||
|3.3. Date and<br>time when<br>services,<br>activities<br>and/or<br>operations<br>have been<br>restored|Information on the date and time of the restoration of the services,<br>activities and/or operations affected by the incident<br>f|No|Yes, if data<br>field 3.16.<br>‘Service<br>downtime’<br>has been<br>populated|Yes, if  data<br>field 3.16.<br>‘Service<br>downtime’<br>has been<br>populated|ISO 8601 standard UTC<br>(YYYY-MM-DD Thh:<br>mm:ss)|
|3.4. Number<br>of clients<br>affected|Number of clients affected by the ICT-related incident, which may be<br>natural or legal persons, that make use of the service provided by the<br>financial entity<br>Financial entities shall have regard of Articles 1.1 and 9.1(b) of the<br>Commission Delegated Regulation specifying Article 18(3) of Regulation<br>(EU) 2022/2554 for more details. Where the actual number of clients<br>impacted cannot be determined, the financial entity shall use estimates<br>based on available data from comparable reference periods.<br>In the case of aggregated reporting in accordance with Article 7, the<br>total number of clients affected across all financial entities.|No|Yes|Yes|Numerical integer|

<!-- page 42 -->

|**Data field**|**Description**<br>f      i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|3.5.<br>Percentage<br>of clients<br>affected|Percentage of clients affected by the ICT-related incident in relation to<br>the total number of clients that make use of the affected service<br>provided by the financial entity. In case of more than one service<br>affected, these shall be provided in an aggregated manner.<br>Financial entities shall have regard of Articles 1.1 and 9.1(a) of the<br>Commission Delegated Regulation specifying Article 18(3) of Regulation<br>(EU) 2022/2554 for more details.<br>Where the actual percentage of clients impacted cannot be determined,<br>the financial entity shall use estimates based on available data from<br>comparable reference periods.<br>In the case of aggregated reporting in accordance with Article 7, the<br>sum of all affected clients divided by the total number of clients of all<br>impacted financial entities.|No|Yes|Yes|Expressed as percentage -<br>any value up to 5 numeric<br>characters including up to<br>1 decimal place expressed<br>as percentage (e.g. 2.4<br>instead of 2.4%). If the<br>value has more than 1<br>digit after the decimal,<br>reporting counterparties<br>shall round half-up|
|3.6. Number<br>of financial<br>counterparts<br>affected|Number of financial counterparts affected by the ICT-related incident,<br>that have concluded a contractual arrangement with the financial entity<br>Financial entities shall have regard to Article 1.2 of the Commission<br>Delegated Regulation specifying Article 18(3) of Regulation (EU)<br>2022/2554 for more details. Where the actual number of financial<br>counterparts impacted cannot be determined,the financial entityshall|No|Yes|Yes|Numerical integer|

<!-- page 43 -->

|**Data field**|**Description**<br>i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||use estimates based on available data from comparable reference<br>periods.<br>In the case of aggregated reporting in accordance with Article 7, the<br>total number of financial counterparts affected across all financial<br>entities.|||||
|3.7.<br>Percentage<br>of financial<br>counterparts<br>affected|Percentage of financial counterparts affected by the ICT-related<br>incident, in relation to the total number of financial counterparts that<br>have concluded a contractual arrangement with the financial entity<br>Financial entities shall have regard to see Articles 1.1 and 9.1(c) of the<br>Commission Delegated Regulation specifying Article 18(3) of Regulation<br>(EU) 2022/2554 for more details.<br>Where the actual percentage of financial counterparts impacted cannot<br>be determined, the financial entity shall use estimates based on<br>available data from comparable reference periods.<br>In the case of aggregated reporting in accordance with Article 7,<br>indicate the sum of all affected financial counterparts divided by the<br>total number of financial counterparts of all impacted financial entities.|No|Yes|Yes|Expressed as percentage -<br>any value up to 5 numeric<br>characters including up to<br>1 decimal place expressed<br>as percentage (e.g. 2.4<br>instead of 2.4%). If the<br>value has more than 1<br>digit after the decimal,<br>reporting counterparties<br>shall round half-up|

<!-- page 44 -->

|**Data field**|**Description**<br>ii      i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|3.8. Impact<br>on relevant<br>clients or<br>financial<br>counterpart|Any identified impact on relevant clients or financial counterpart in<br>accordance with Articles 1.3 and 9.1(f) of the Commission Delegated<br>Regulation specifying Article 18(3) of Regulation (EU) 2022/2554.<br>i f|No|Yes, if<br>‘Relevance of<br>clients and<br>financial<br>counterparts<br>’ threshold is<br>met|Yes, if<br>‘Relevance<br>of clients<br>and<br>financial<br>counterpar<br>ts’<br>threshold is<br>met|Boolean (Yes or No)|
|3.9. Number<br>of affected<br>transactions|Number of transactions affected by the ICT-related incidents.<br>In accordance with article 1.4 of the Commission Delegated Regulation<br>specifying Article 18(3) of Regulation (EU) 2022/2554, the financial<br>entity shall take into account all affected domestic and cross-border<br>transactions containing a monetary amount that have at least one part<br>of the transaction carried out in the EU.<br>Where the actual number of transactions impacted cannot be<br>determined, the financial entity shall use estimates based on available<br>data from comparable reference periods.<br>In the case of aggregated reporting in accordance with Article 7,<br>indicate the total number of transactions affected across all financial<br>entities.|No|Yes, if any<br>transaction<br>has been<br>affected by<br>the incident|Yes, if any<br>transaction<br>has been<br>affected by<br>the<br>incident|Numerical integer|

<!-- page 45 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|3.10.<br>Percentage<br>of affected<br>transactions|Percentage of affected transactions in relation to the daily average<br>number of domestic and cross-border transactions carried out by the<br>financial entity related to the affected service<br>Financial entities shall have regard of Article 1.4 and article 9.1(d) of the<br>Commission Delegated Regulation specifying Article 18(3) of Regulation<br>(EU) 2022/2554.<br>Where the actual percentage of transactions impacted cannot be<br>determined, the financial entity shall use estimates.<br>In the case of aggregated reporting in accordance with Article 7, the<br>sum of the number of all affected transactions divided by the total<br>number of transactions of all impacted financial entities.|No|Yes, if any<br>transaction<br>has been<br>affected by<br>the incident|Yes, if any<br>transaction<br>has been<br>affected by<br>the<br>incident|Expressed as percentage -<br>any value up to 5 numeric<br>characters including up to<br>1 decimal place expressed<br>as percentage (e.g. 2.4<br>instead of 2.4%). If the<br>value has more than 1<br>digit after the decimal,<br>reporting counterparties<br>shall round half-up|
|3.11. Value<br>of affected<br>transactions|Total value of the transactions affected by the ICT-related incident in<br>accordance with Article 1.4 and article 9.1e of the Commission<br>Delegated Regulation specifying Article 18(3) of Regulation (EU)<br>2022/2554.<br>Where the actual value of transactions impacted cannot be determined,<br>the financial entity shall use estimates based on available data from<br>comparable reference periods.<br>The monetaryamount is to be reported as apositive value.|No|Yes, if any<br>transactions<br>have been<br>affected by<br>the incident|Yes, if any<br>transaction<br>has been<br>affected by<br>the<br>incident|Monetary<br>The data point shall be<br>reported in units using a<br>minimum precision<br>equivalent to thousands<br>of units (e.g. 2.5 instead<br>ofEUR 2500).|

<!-- page 46 -->

|**Data field**|**Description**<br>i    i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||In the case of aggregated reporting in accordance with Article 7, the<br>total value of the transactions affected across all financial entities.|||||
|3.12.<br>Information<br>whether the<br>numbers are<br>actual or<br>estimates, or<br>whether<br>there has not<br>been any<br>impact|Information whether the values reported in the data fields 3.4. to 3.11.<br>are actual or estimates, or whether there has not been any impact.|No|Yes|Yes|Choice (multiple):<br>- Actual figures for clients<br>affected<br>- Actual figures for finan-<br>cial counterparts affected<br>- Actual figures for trans-<br>actions affected<br>- Estimates for clients af-<br>fected<br>- Estimates for financial<br>counterparts affected<br>- Estimates for transac-<br>tions affected<br>- No impact on clients<br>- No impact on financial<br>counterparts<br>- No impact on transac-<br>tions|
|3.13.<br>Reputational<br>impact|Information about the reputational impact resulting from the incident in<br>accordance with Article 2 and Article 10 of the Commission Delegated<br>Regulation specifyingArticle 18(3)of Regulation(EU)2022/2554.|No|Yes, if<br>‘Reputational|Yes, if<br>‘Reputation<br>al impact’|i<br>Choice (multiple):<br>- the incident has been<br>reflected in the media;|

<!-- page 47 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||In the case of aggregated reporting in accordance with Article 7, the<br>reputational impact categories that apply to at least one financial entity.<br>i       f||impact’<br>criterion met|criterion<br>met|- the incident has resulted<br>in repetitive complaints<br>from different clients or<br>financial counterparts on<br>client-facing services or<br>critical business relation-<br>ships<br>- the financial entity will<br>not be able to or is likely<br>not to be able to meet<br>regulatory requirements<br>as a result of the incident<br>- the financial entity will<br>or is likely to lose clients<br>or financial counterparts<br>with a material impact on<br>its business as a result of<br>the incident|
|3.14.<br>Contextual<br>information<br>about the<br>reputational<br>impact|Information describing how the ICT-related incident has affected or<br>could affect the reputation of the financial entity, such as infringements<br>of law, regulatory requirements not met, number of client complaints<br>and others.<br>The contextual information Include additional information, such as type<br>of media(e.g. traditional,social media,blogs,social networks,|No|Yes, if<br>'Reputational<br>impact’<br>criterion<br>met.|Yes, if<br>'Reputation<br>al impact’<br>criterion<br>met.|Alphanumeric|

<!-- page 48 -->

|**Data field**|**Description**<br>f|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||streaming platforms) and media coverage, including reach of the media<br>(local, national, international). It should be noted that media coverage<br>in this context does not mean only a few negative comments by<br>followers or users of social networks.<br>The financial entity shall also indicate whether the media coverage<br>highlighted significant risks for its clients in relation to the incident, such<br>as the risk of the financial entity’s insolvency or the risk of losing funds.<br>Financial entities shall also indicate whether it has provided information<br>to the media that served to reliably inform the public about the incident<br>and its consequences.<br>Financial entities may also indicate whether there was false information<br>in the media in relation to the incident, including information based on<br>deliberate misinformation spread by threat actors, or information<br>relating to or illustrating defacement of the financial entity's website.|||||
|3.15.<br>Duration of<br>the incident|The duration of the ICT-related incident shall be measured from the<br>moment the incident occurs until the moment when the incident is<br>resolved<br>Where financial entities are unable to determine the moment when the<br>incident has occurred, they shall measure the duration of the incident<br>from the earlier between the moment it was detected and the moment<br>when it has been recorded in network or system logs or other data<br>sources. Where financial entities do notyet know the moment when|No|Yes|Yes|DD:HH:MM|

<!-- page 49 -->

|**Data field**|**Description**<br>i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||the incident will be resolved, they shall apply estimates. The value shall<br>be expressed in days, hours and minutes.<br>In the case of aggregated reporting in accordance with Article 7, the<br>longest duration of the incident in case of differences between financial<br>entities.<br>i|||||
|3.16. Service<br>downtime|Service downtime measured from the moment the service is fully or<br>partially unavailable to clients, financial counterparts or other internal<br>or external users to the moment when regular activities or operations<br>have been restored to the level of service that was provided prior to the<br>incident.<br>Where the service downtime causes a delay in the provision of service<br>after regular activities/operations have been restored, the downtime<br>shall be measured from the start of the incident to the moment when<br>that delayed service is provided. Where financial entities are unable to<br>determine the moment when the service downtime has started, they<br>shall measure the service downtime from the earlier between the<br>moment it was detected and the moment when it has been recorded.<br>In the case of aggregated reporting in accordance with Article 7, the<br>longest duration of the service downtime in case of differences between<br>financial entities.<br>i|No|Yes, if the<br>incident has<br>caused a<br>service<br>downtime|Yes, if the<br>incident<br>has caused<br>a service<br>downtime|DD:HH:MM|
|3.17.<br>Information<br>whether the<br>numbers for|i ii<br>Information whether the values reported in data fields 3.15 and 3.16.<br>are actual or estimates.|No|Yes, if<br>‘Duration<br>and service|Yes, if<br>‘Duration<br>and service<br>downtime’|Choice:<br>- Actual figures<br>- Estimates|

<!-- page 50 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**<br>i|**Mandatory**<br>**for final**<br>**report**|**Field type**<br>i  i|
|---|---|---|---|---|---|
|duration and<br>service<br>downtime<br>are actual or<br>estimates.|i||downtime’<br>criterion met|criterion<br>met|- Actual figures and esti-<br>mates<br>- No information available<br>i|
|3.18. Types<br>of impact in<br>the Member<br>States|Type of impact in the respective EEA Member States.<br>Indication of whether the major ICT-related incident has had an impact<br>in other EEA Member States (other than the Member State of the<br>competent authority to which the incident is directly reported), in<br>accordance with Article 4 of the Commission Delegated Regulation<br>specifying Article 18(3) of Regulation (EU) 2022/2554, and in particular<br>with regard to the significance of the impact in relation to:<br>a) clients and financial counterparts affected in other Member States; or<br>b) Branches or other financial entities within the group carrying out<br>activities in other Member States; or<br>c) Financial market infrastructures or third-party providers, which may<br>affect financial entities in other Member States to which they provide<br>services.<br>i           f|No|Yes, if<br>‘Geographica<br>l spread’<br>threshold is<br>met|Yes, if<br>‘Geographi<br>cal spread’<br>threshold is<br>met|Choice (multiple):<br>- clients<br>- financial counterparts<br>- branch of the financial<br>entity<br>- financial entities within<br>the group carrying out ac-<br>tivities in the respective<br>Member State<br>- financial market infra-<br>structure<br>- third-party providers<br>that may be common<br>with other financial enti-<br>ties|
|3.19.<br>Description<br>of how the<br>incident has<br>an impact in|Description of the impact and severity of the incident in each affected<br>Member State<br>Information should include the assessment of impact and severity on:<br>a) clients;or|No|Yes, if<br>‘Geographica<br>l spread’<br>threshold is<br>met|Yes, if<br>‘Geographi<br>cal spread’<br>threshold is<br>met|i<br>Alphanumeric|

<!-- page 51 -->

|**Data field**|**Description**<br>i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|other<br>Member<br>States|b) financial counterparts; or<br>c) Branches of the financial entity; or<br>d) Other financial entities within the group carrying out activities in<br>the respective Member State; or<br>e) Financial market infrastructures; or<br>f) Third-party providers that may be common with other financial en-<br>tities as applicable in other member state(s).|||||
|3.20.<br>Materiality<br>thresholds<br>for the<br>classification<br>criterion<br>‘Data losses’|Type of data losses that the ICT-related incident entails in relation to<br>availability, authenticity, integrity and confidentiality of data.<br>In accordance with Articles 5 and 13 of the Commission Delegated<br>Regulation specifying Article 18(3) of Regulation (EU) 2022/2554.<br>In case of aggregated reporting in accordance with Article 7, the data<br>losses affectingat least one financial entity.<br>i         i|No|Yes, if ‘Data<br>losses’<br>criterion is<br>met|Yes, if ‘Data<br>losses’<br>criterion is<br>met|Choice (multiple):<br>- availability<br>- authenticity<br>- integrity<br>- confidentiality|
|3.21.<br>Description<br>of the data<br>losses|Description of the impact of the incident on availability, authenticity,<br>integrity and confidentiality of critical data<br>In accordance with Articles 5 and 13 of the Commission Delegated<br>Regulation specifying Article 18(3) of Regulation (EU) 2022/2554.<br>Information about the impact on the implementation of the business<br>objectives of the financial entity and/or on meeting regulatory<br>requirements.|No|Yes, if ‘Data<br>losses’<br>criterion is<br>met|Yes, if ‘Data<br>losses’<br>criterion is<br>met|Alphanumeric|

<!-- page 52 -->

|**Data field**|**Description**<br>i  i ii|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||As part of the information provided, financial entities shall indicate<br>whether the data affected is client data, other entities’ data (e.g.<br>financial counterparts) or data of the financial entity itself.<br>The financial entity may also indicate the type of data involved in the<br>incident - in particular, whether the data is confidential and what type<br>of confidentiality was involved (e.g. commercial/business<br>confidentiality, personal data, professional secrecy: banking secrecy,<br>insurance secrecy, payment services secrecy, etc.).<br>The information may also include possible risks associated with the data<br>losses, such as whether the data affected by the incident can be used to<br>identify individuals and could be used by the threat actor to obtain<br>credit or loans without their consent, to conduct spear phishing attacks,<br>to disclose information publicly.<br>In the case of aggregated reporting in accordance with Article 7, a<br>general description of the impact of the incident on the affected<br>financial entities. Where there are differences of the impact, the<br>description of the impact should clearly indicate the specific impact on<br>the different financial entities.|||||
|3.22.<br>Classification<br>criterion<br>‘Critical<br>services<br>affected’|Information related to the criterion ‘Critical services affected’.<br>In accordance with Articles 6 of the Commission Delegated Regulation<br>specifying Article 18(3) of Regulation (EU) 2022/2554, including<br>information about:|No|Yes|Yes|Alphanumeric|

<!-- page 53 -->

|**Data field**|**Description**<br>f   ii   i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||- the affected services or activities that require authorisation,<br>registration or that are supervised by competent authorities; and/or<br>- the ICT services or network and information systems that support<br>critical or important functions of the financial entity; and<br>- the nature of the malicious and unauthorised access to the network<br>and information systems of the financial entity.<br>In the case of aggregated reporting in accordance with Article 7, the<br>impact on critical services that apply to at least one financial entity.|||||
|3.23. Type of<br>the incident|Classification of incidents by type.<br>i ii|No|Yes|Yes|Choice (multiple):<br>- Cybersecurity-related<br>- Process failure<br>- System failure<br>- External event<br>- Payment-related<br>- Other(please specify)|
|3.24. Other<br>types of<br>incidents|Other types of incidents, where financial entities have selected ‘other’<br>type of incidents in the data field 3.23, financial entities shall specify the<br>type of incident.|No|Yes, if ‘other’<br>type of<br>incidents is<br>selected in<br>data field<br>3.23|Yes, if<br>‘other’ type<br>of incidents<br>is selected<br>in data field<br>3.23|Alphanumeric<br>i|
|3.25. Threats<br>and|Indicate the threats and techniques used by the threat actor.|No|Yes, if the<br>type of the|Yes, if the<br>type of the|Choice (multiple):|

<!-- page 54 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|techniques<br>used by the<br>threat actor|The following threats and techniques shall be considered:<br>1. Social engineering, including phishing<br>2. (D)DoS<br>3. Identity theft<br>4. Data encryption for impact, including ransomware<br>5. Resource hijacking<br>6. Data exfiltration and manipulation, excluding identity theft<br>7. Data destruction<br>8. Defacement<br>9. Supply-chain attack<br>10. Other (please specify)||incident is<br>‘cybersecurit<br>y-related’ in<br>field 3.23|incident is<br>‘cybersecur<br>ity-related’<br>in field 3.23|- Social engineering (in-<br>cluding phishing)<br>- (D)DoS<br>- Identity theft<br>- Data encryption for im-<br>pact, including ransom-<br>ware<br>- Resource hijacking<br>- Data exfiltration and<br>manipulation, including<br>identity theft<br>- Data destruction<br>- Defacement<br>- Supply-chain attack<br>- Other(please specify)|
|3.26. Other<br>types of<br>techniques|Other types of techniques<br>Where financial entities have selected ‘other’ type of techniques in data<br>field 3.25, financial entities shall specify the type of technique.<br>i   i|No|Yes, if other’<br>type of<br>techniques is<br>selected in<br>data 3.25|Yes, if<br>other’ type<br>of<br>techniques<br>is selected<br>in data 3.25|Alphanumeric|
|3.27.<br>Information<br>about<br>affected|Indication of the functional areas and business processes that are<br>affected by the incident, including products and services.<br>The functional areas mayinclude but are not limited to:|No|Yes|Yes|Alphanumeric|

<!-- page 55 -->

|**Data field**<br>i|**Description**<br>i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|functional<br>areas and<br>business<br>processes|• Marketing and business development<br>• Customer service<br>• Product management<br>• Regulatory compliance<br>• Risk management<br>• Finance and accounting<br>• HR and general services<br>• Information Technology<br>Business processes<br>The business processes may include but are not limited to:<br>• Account information<br>• Actuarial services<br>• Acquiring of payment transactions<br>• Authentication/authorization<br>• Authority/client on-boarding<br>• Benefit administration<br>• Benefit payment management<br>• Buying and selling packages insurances policies between insurances<br>• Card payments<br>• Cash management<br>• Cash placement and/or withdrawals<br>• Claim management<br>• Claimprocess insurance|||||

<!-- page 56 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||• Clearing<br>• Corporate loans conglomerates<br>• Collective insurances<br>• Credit transfers<br>• Custody and asset safekeeping<br>• Customer onboarding<br>• Data ingestion<br>• Data processing<br>• Direct debits<br>• Export insurances<br>• Finalizing trades/deals trade floors<br>• Financial instruments placing<br>• Fund accounting<br>• FX money<br>• Investment advice<br>• Investment management<br>• Issuing of payment instruments<br>• Lending management<br>• Life insurance payments process<br>• Money remittance<br>• Net asset calculation<br>• Order<br>• Payment initiation<br>• Policyunderwritingissuance|||||

<!-- page 57 -->

|**Data field**|**Description**<br>f|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||• Portfolio management<br>• Premium collection<br>• Reception/transmission/execution<br>• Reinsurance<br>• Settlement<br>• Transaction monitoring<br>In the case of aggregated reporting in accordance with Article 7, the<br>affected functional areas and business processes that have been<br>impacted in at least one financial entity.<br>i      i|||||
|3.28.<br>Affected<br>infrastructur<br>e<br>components<br>supporting<br>business<br>processes|Information on whether infrastructure components (servers, operating<br>systems, software, application servers, middleware, network<br>components, others) supporting business processes have been affected<br>by the incident.<br>i|No|Yes|Yes|Choice:<br>- Yes<br>- No<br>- Information not availa-<br>ble|
|3.29.<br>Information<br>about<br>affected<br>infrastructur<br>e<br>components|Description on the impact of the incident on infrastructure components<br>supporting business processes including hardware and software.<br>Hardware includes servers, computers, data centres, switches, routers,<br>hubs. Software includes operating systems, applications, databases,<br>security tools, network components, others please specify. The<br>descriptions should include the description or name of affected|No|Yes, if the<br>incident has<br>affected<br>infrastructur<br>e<br>components<br>supporting|Yes, if the<br>incident<br>has<br>affected<br>infrastructu<br>re<br>component|Alphanumeric|

<!-- page 58 -->

|**Data field**<br>i|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|supporting<br>business<br>processes|infrastructure components or systems, which may be complemented<br>with the following information, where available:<br>• Version information<br>• Internal infrastructure/partially outsourced/fully outsourced – third-<br>party provider name<br>• Whether the infrastructure is shared/dedicated across multiple busi-<br>ness functions<br>• Relevant resilience/continuity/recovery/ substitutability arrange-<br>ments in place||business<br>processes|s<br>supporting<br>business<br>processes||
|3.30. Impact<br>on the<br>financial<br>interest of<br>clients|Information on whether the incident has impacted financial interest of<br>clients|No|Yes|Yes|Choice:<br>- Yes<br>- No<br>- Information not availa-<br>ble|
|3.31.<br>Reporting to<br>other<br>authorities|Specification of what authorities were informed about the incident.<br>Taking into account the differences resulting from the national<br>legislation of the Member States, the concept of law enforcement<br>authorities should be understood broadly to include public authorities<br>empowered to prosecute cybercrime, including but not limited to<br>police, law enforcement agencies or public prosecutors|No|Yes|Yes|Choice (multiple):<br>- Police/Law Enforcement<br>- CSIRT<br>- Data Protection Author-<br>ity<br>- National Cybersecurity<br>Agency<br>- None<br>- Other(please specify)|

<!-- page 59 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|3.32.<br>Specification<br>of ‘other’<br>authorities|Specification of ‘other’ types of authorities informed about the incident<br>If selected in Data field 3.31. ‘Other’ the description shall include more<br>detailed information about the authority to which the information<br>about the incident was submitted.<br>i   i i|No|Yes, if ‘other’<br>type of<br>authorities<br>have been<br>informed by<br>the financial<br>entity about<br>the incident|Yes, if<br>‘other’ type<br>of<br>authorities<br>have been<br>informed<br>by the<br>financial<br>entity<br>about the<br>incident|Alphanumeric|
|3.33.<br>Temporary<br>actions/meas<br>ures taken or<br>planned to<br>be taken to<br>recover from<br>the incident|Indication of whether financial entity has implemented (or plan to<br>implement) any temporary actions that have been taken (or planned to<br>be taken) to recover from the incident.|No|Yes|Yes|Boolean (Yes or No)|
|3.34.<br>Description<br>of any<br>temporary|The information shall include description of the immediate actions<br>taken such as isolation of the incident at the network level, workaround<br>procedures activated, USB ports blocked, Disaster Recovery site|No|Yes, if<br>temporary<br>actions/meas<br>ures have|Yes, if<br>temporary<br>actions/me<br>asures have|Alphanumeric|

<!-- page 60 -->

|**Data field**<br>i|**Description**<br>i   i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|actions and<br>measures<br>taken or<br>planned to<br>be taken to<br>recover from<br>the incident|activated, any other additional security controls temporarily put in<br>place.<br>Financial entities shall also indicate the date and the time of the<br>implementation of the temporary actions and the expected date of<br>return to the primary site. For any temporary actions that have not<br>been implemented but are still planned, indication of the date by when<br>their implementation is foreseen.<br>If no temporary actions/measures have been taken, please indicate the<br>reason.||been taken<br>or are<br>planned to<br>be taken<br>(data field<br>3.33)|been taken<br>or are<br>planned to<br>be taken<br>(data field<br>3.33)||
|3.35.<br>Indicators of<br>compromise|Information related to the incident that may help identify malicious<br>activity within a network or information system (Indicators of<br>Compromise, or IoC), where applicable.<br>The field applies only to the financial entities within the scope of<br>Directive (EU) 2022/2555 and those financial entities financial entities<br>identified as essential or important entities pursuant to national rules<br>transposing Article 3 of Directive (EU) 2022/2555, where relevant.<br>The IoC provided by the financial entity may include, but not be limited<br>to, the following categories of data:<br>• IP addresses;<br>• URL addresses;<br>• Domains;|No|Yes, if<br>cybersecurity<br>-related is<br>selected as a<br>type of<br>incident in<br>data field<br>3.23s|Yes, if<br>cybersecuri<br>ty-related is<br>selected as<br>a type of<br>incident in<br>data field<br>3.23|Alphanumeric|

<!-- page 61 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||• File hashes;<br>• Malware data (malware name, file names and their locations, spe-<br>cific registry keys associated with malware activity);<br>• Network activity data (ports, protocols, addresses, referrers, user<br>agents, headers, specific logs or distinctive patterns in network traf-<br>fic);<br>• E-mail message data (sender, recipient, subject, header, content);<br>• DNS requests and registry configurations;<br>• User account activities (logins, privileged user account activity, privi-<br>lege escalation);<br>• Database traffic (read/write), requests to the same file.<br>In practice, this type of information may include data relating to, for<br>example, indicators describing patterns in network traffic corresponding<br>to known attacks/botnet communications, IP addresses of machines<br>infected with malware (bots), data relating to “command and control”<br>servers used by malware (usually domains or IP addresses), URLs<br>relating to phishing sites or websites observed hosting malware or<br>exploit kits, etc|||||
||**Content of the final re**|**port**||||
|4.1. High-<br>level<br>classification<br>of root|High-level classification of root cause of the incident under the incident<br>types.<br>The followinghigh-level categories shall be considered:|No|No|Yes|Choice (multiple):<br>- Malicious actions<br>- Process failure|

<!-- page 62 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|causes of the<br>incident|1. Malicious actions<br>2. Process failure<br>3. System failure/malfunction<br>4. Human error<br>5.External event||||- System<br>failure/malfunction<br>- Human error<br>- External event|
|4.2. Detailed<br>classification<br>of root<br>causes of the<br>incident|Detailed classification of root causes of the incident under the incident<br>types.<br>The following detailed categories shall be considered linked to the high-<br>level categories that are reported in data field 4.1:<br>**1. Malicious actions**(if selected, choose one or more the following)<br>a. Deliberate internal actions<br>b. Deliberate physical damage/manipulation/theft<br>c. Fraudulent actions<br>**2. Process failure**(if selected, choose one or more the following):<br>a. Insufficient and/or failure of monitoring and control<br>b. Insufficient/unclear roles and responsibilities<br>c. ICT risk managementprocess failure:|No|No|Yes|Choice (multiple):<br>**-**Malicious actions: delib-<br>erate internal actions<br>- Malicious actions delib-<br>erate physical dam-<br>age/manipulation/theft<br>- Malicious actions: fraud-<br>ulent actions<br>- Process failure**:**insuffi-<br>cient and/or failure of<br>monitoring and control<br>- Process failure**: i**nsuffi-<br>cient/unclear roles and<br>responsibilities|

<!-- page 63 -->

|**Data field**|**Description**<br>fi     i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||d. Insufficient and/or failure of ICT operations and ICT security opera-<br>tions<br>e. Insufficient and/or failure of ICT project management<br>f. Inadequate of internal policies, procedures and documentation<br>g. Inadequate ICT Systems Acquisition, Development, and Mainte-<br>nance<br>h. Other (please specify)<br>**3. System failure/malfunction**(if selected, choose one or more the fol-<br>lowing)<br>a. Hardware capacity and performance: incidents caused by hardware<br>resources which prove inadequate in terms of capacity or perfor-<br>mance to fulfil the applicable legislative requirements.<br>b. Hardware maintenance: incidents resulting from inadequate or in-<br>sufficient maintenance of hardware components, other than “Hard-<br>ware obsolescence/ageing” as defined below.<br>c. Hardware obsolescence/ageing: This root cause type involves inci-<br>dents resulting from outdated or aging hardware components.<br>d. Software compatibility/configuration: incidents caused by software<br>components that are incompatible with other software or system<br>configurations. It includes, but it is not limited to, incidents resulting<br>from software conflicts, incorrect settings, or misconfigured param-<br>eters that impact the overall system functionality.||||- Process failure**:**ICT risk<br>management process fail-<br>ure:<br>- Process failure**:**insuffi-<br>cient and/or failure of ICT<br>operations and ICT secu-<br>rity operations<br>- Process failure: insuffi-<br>cient and/or failure of ICT<br>project management<br>- Process failure**:**inade-<br>quate of internal policies,<br>procedures and docu-<br>mentation<br>- Process failure**:**inade-<br>quate ICT Systems Acqui-<br>sition, Development, and<br>Maintenance<br>- Process failure**:**other<br>(please specify)<br>- System failure**:**hardware<br>capacity and performance<br>- System failure: hardware<br>maintenance|

<!-- page 64 -->

|**Data field**|**Description**<br>t   i  t|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||e. Software performance: incidents resulting from software compo-<br>nents that exhibit poor performance or inefficiencies, for reasons<br>other than those defined under “Software compatibility/configura-<br>tion” above. It includes incidents caused by slow response times, ex-<br>cessive resource consumption, or inefficient query execution im-<br>pacting the performance of the software or system.<br>f. Network configuration: incidents resulting from incorrect or miscon-<br>figured network settings or infrastructure. It includes but it is not<br>limited to incidents caused by network configuration errors, routing<br>issues, firewall misconfigurations, or other network-related prob-<br>lems affecting connectivity or communication.<br>g. Physical damage: incidents caused by physical damage to ICT infra-<br>structure which lead to system failures.<br>h. Other (please specify)<br>**4. Human error**(if selected, choose one or more the following)<br>a. Omission (unintentional)<br>b. Mistake<br>c. Skills & knowledge: incidents resulting from a lack of expertise or<br>proficiency in handling ICT systems or processes, that may be<br>caused by inadequate training, insufficient knowledge, or gaps in<br>skills required to perform specific tasks or address technical chal-<br>lenges||||- System failure: hardware<br>obsolescence/ageing<br>- System failure : software<br>compatibility/configura-<br>tion<br>- System failure: software<br>performance<br>- System failure: network<br>configuration<br>- System failure: physical<br>damage<br>- System failure: other<br>(please specify)<br>- Human error**:**omission -<br>- Human error: mistake<br>- Human error: skills &<br>knowledge<br>- Human error: inade-<br>quate human resources<br>- Human error  miscom-<br>munication<br>- Human error: other<br>(please specify)|

<!-- page 65 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||d. Inadequate human resources: incidents caused by a lack of neces-<br>sary resources, such as hardware, software, infrastructure, or per-<br>sonnel. It includes but it is not limited to situations where insuffi-<br>cient resources lead to operational inefficiencies, system failures, or<br>an inability to meet business demands<br>e. Miscommunication<br>f. Other (please specify)<br>**5. External event**(if selected, choose one or more the following)<br>a. Natural disasters/force majeure<br>b. Third-party failures<br>c. Other (please specify)<br>Financial entities shall take into account that for recurring incidents, the<br>specific apparent root cause of the incident.<br>i ii||||- External event**:**natural<br>disasters/force majeure<br>- External event**:**third-<br>party failures<br>- External event**:**other<br>(please specify)<br>i|
|4.3.<br>Additional<br>classification<br>of root<br>causes of the<br>incident|i<br>Additional classification of root causes of the incident under the<br>incident types.<br>The following additional classification categories shall be considered<br>linked to the detailed categories that reported in data field 4.2.<br>The field is mandatory for the final report if specific values required<br>additional classification listed below are reported in data field 4.2.<br>2(a)Insufficient and/or failure of monitoringand control:|No|No|Yes|Choice (multiple):<br>-<br>Monitoring of policy<br>adherence<br>-<br>Monitoring of third-<br>party service provid-<br>ers<br>-<br>Monitoring and verifi-<br>cation of remediation<br>of vulnerabilities|

<!-- page 66 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**<br>i|
|---|---|---|---|---|---|
||-<br>Monitoring of policy adherence<br>-<br>Monitoring of third-party service providers<br>-<br>Monitoring and verification of remediation of vulnerabilities<br>-<br>Identity and access management<br>-<br>Encryption and cryptography<br>-<br>Logging<br>2(c) ICT risk management process failure:<br>-<br>Failure in defining accurate risk tolerance levels<br>-<br>Insufficient vulnerability and threat assessments<br>-<br>Inadequate risk treatment measures<br>-<br>Poor management of residual ICT risks<br>2(d) Insufficient and/or failure of ICT operations and ICT security opera-<br>tions:<br>-<br>Vulnerability and patch management<br>-<br>Change management<br>-<br>Capacity and performance management<br>-<br>ICT asset management and information classification<br>-<br>Backup and restore<br>-<br>Error Handling<br>2(g) Inadequate ICT Systems Acquisition, Development, and Mainte-<br>nance:<br>-<br>Inadequate ICT Systems Acquisition, Development, and Mainte-<br>nance<br>Insufficient and /or failure of software testing||||-<br>Identity and access<br>management<br>-<br>Encryption and cryp-<br>tography<br>-<br>Logging<br>-<br>Failure in defining ac-<br>curate risk tolerance<br>levels<br>-<br>Insufficient vulnera-<br>bility and threat as-<br>sessments<br>-<br>Inadequate risk treat-<br>ment measures<br>-<br>Poor management of<br>residual ICT risks<br>-<br>Vulnerability and<br>patch management<br>-<br>Change management<br>-<br>Capacity and perfor-<br>mance management<br>-<br>ICT asset manage-<br>ment and information<br>classification<br>-<br>Backup and restore<br>-<br>Error Handling|

<!-- page 67 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||ii||||-<br>Inadequate ICT Sys-<br>tems Acquisition, De-<br>velopment, and<br>Maintenance<br>-<br>Insufficient and /or<br>failure of software<br>testing|
|4.4. Other<br>types of root<br>cause types|Financial entities shall specify other types of root cause types where<br>they have selected ‘other’ type of root cause in data field 4.2.<br>i|No|No|Yes, if<br>‘other’ type<br>of root<br>causes is<br>selected in<br>data field<br>4.2.|Alphanumeric|
|4.5.<br>Information<br>about the<br>root causes<br>of the<br>incident|Description of the sequence of events that led to the incident and<br>description of how the incident has a similar apparent root cause if the<br>incident is classified as a recurring incident. This includes a concise<br>description of all underlying reasons and primary factors that<br>contributed to the occurrence of the incident.<br>Where there were malicious actions, description of the modus operandi<br>of the malicious action, including the tactics, techniques and procedures<br>used, as well as the entry vector of the incident.<br>Includes description of the investigations and analysis that led to the<br>identification of the root causes,if applicable.|No|No|Yes|Alphanumeric|

<!-- page 68 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|4.6.<br>Incident<br>resolution|Additional information regarding the actions/measures taken/planned<br>to permanently resolve the incident and to prevent that incident from<br>happening again in the future.<br>Lessons learnt from the incident.<br>The description shall include the following points in your answer (non-<br>exhaustive list):<br>A) Resolution actions description<br>• Actions taken to permanently resolve the incident (excluding any<br>temporary actions);<br>• For each action taken, indicate the potential involvement of a third-<br>party provider and of the financial entity;<br>• Indicate if procedures have been adapted, following the incident;<br>• Indicate any additional controls that were put in place or that are<br>planned with related implementation timeline.<br>Potential issues identified regarding the robustness of the IT systems<br>impacted and/or in terms of the procedures and/or controls in place, if<br>applicable.<br>Financial entities shall clearly indicate how the envisaged remediation<br>actions will address the identified root causes and when the incident is<br>expected to be resolved permanently.|No|No|Yes|Alphanumeric|

<!-- page 69 -->

|**Data field**|**Description**|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||B) Lessons learnt|||||
||Financial entities shall describe findings from thepost-incident review.<br>i|||||
|4.7. Date and<br>time when<br>the incident<br>root cause<br>was<br>addressed|ii   i<br>Date and time when the incident root cause was addressed.<br>i|No|No|Yes|ISO 8601 standard UTC<br>(YYYY-MM-DD Thh:<br>mm:ss)|
|4.8. Date and<br>time when<br>the incident<br>was resolved|Date and time when the incident was resolved.<br>i       i|No|No|Yes|ISO 8601 standard UTC<br>(YYYY-MM-DD Thh:<br>mm:ss)|
|4.9.<br>Information<br>if the<br>permanent<br>resolution<br>date of the<br>incidents<br>differs from<br>the initially<br>planned<br>implementati<br>on date|Descriptions of the reason for the permanent resolution date of the<br>incidents being different from the initially planned implementation<br>date, if applicable.|No|No|Yes|Alphanumeric|

<!-- page 70 -->

|**Data field**|**Description**<br>i i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
|4.10.<br>Assessment<br>of risk to<br>critical<br>functions for<br>resolution<br>purposes|Assessment on whether the incident poses a risk to critical functions<br>within the meaning of Article 2(1), point (35) of Directive 2014/59/EU .<br>Entities referred to in Art. 1(1) of the Directive 2014/59/EU shall<br>indicate whether the incident poses a risk to critical functions within the<br>meaning of Article 2(1), point (35) of the BRRD, and reported in<br>Template Z07.01 of Commission Implementing Regulation (EU)<br>2018/1624 and mapped to the specific entity in Template Z07.02.|No|No|Yes, if the<br>incident<br>poses a risk<br>to critical<br>functions<br>of financial<br>entities<br>under Art.<br>2(1), point<br>35 of<br>Directive<br>2014/59/E<br>|Alphanumeric|
||i|||U||
|4.11.<br>Information<br>relevant for<br>resolution<br>authorities|Description of whether and, if so, how the major ICT-related incident<br>has affected the resolvability of the entity or the group.<br>Entities referred to in Art. 1(1) of the Directive 2014/59/EU shall provide<br>information on whether and, if so, how the major ICT-related incident<br>has affected the resolvability of the entity or the group.<br>The entities shall also indicate whether the incident affects the solvency<br>or liquidity of the financial entity and the potential quantification of the<br>impact.|No|No|Yes, if the<br>incident<br>has<br>affected<br>the<br>resolvabilit<br>y of the<br>entity or<br>the group.|Alphanumeric|

<!-- page 71 -->

|**Data field**|**Description**<br>ii    i     i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||The entities shall also provide information on the impact on operational<br>continuity, impact on resolvability of the entity, any additional impact<br>on the costs and losses from the incident, including on the financial<br>entity’s capital position, and whether the contractual arrangements on<br>the use of ICT services are still robust and fully enforceable in the event<br>of resolution of the institution.|||||
|4.12.<br>Materiality<br>threshold for<br>the<br>classification<br>criterion<br>‘Economic<br>impact’|Detailed information about thresholds eventually reached by the<br>incident in relation to the criterion ‘Economic impact’ in accordance<br>with articles 7 and 14 of the Commission Delegated Regulation<br>specifying Article 18(3) of Regulation (EU) 2022/2554.|No|No|Yes|Alphanumeric|
|4.13.<br>Amount of<br>gross direct<br>and indirect<br>costs and<br>losses|Total amount of gross direct and indirect costs and losses incurred by<br>the financial entity stemming from the major incident, including:<br>Amount of expropriated funds or financial assets for which the financial<br>entity is liable<br>Amount of replacement or relocation costs of software, hardware or<br>infrastructure.|No|No|Yes|Monetary|

<!-- page 72 -->

|**Data field**|**Description**<br>f|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||Amount of staff costs, including costs associated to replacing or<br>relocating staff, hiring extra staff, remuneration of overtime and<br>recovering lost or impaired skills of staff.<br>Amount of fees due to non-compliance with contractual obligations.<br>Amount of customer redress and compensation costs.<br>Amount of losses due to forgone revenues.<br>Amount of costs associated with internal and external communication.<br>Amount of advisory costs, including costs associated with legal<br>counselling, forensic and remediation services.<br>Amount other costs and losses, including:<br>• direct charges, including impairments and settlement charges, to<br>the Profit and Loss account and write-downs due to the major ICT-<br>related incident;<br>• provisions or reserves accounted for in the Profit and Loss account<br>against probable losses related to the major ICT-related incident;<br>• pending losses, in the form of losses stemming from the major ICT-<br>related incident, which are temporarily booked in transitory or sus-<br>pense accounts and are not yet reflected in the Profit and Loss<br>which are planned to be included within a time period commensu-<br>rate to the size and age of thependingitem;|||||

<!-- page 73 -->

|**Data field**|**Description**<br>i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||• material uncollected revenues, related to contractual obligations<br>with third parties, including the decision to compensate a client fol-<br>lowing the major ICT-related incident, rather than by a reimburse-<br>ment or direct payment, through a revenue adjustment waiving or<br>reducing contractual fees for a specific future period of time;<br>• timing losses, where they span more than one financial accounting<br>year and give rise to legal risk.<br>In accordance with article 7(1) and (2) of the Commission Delegated<br>Regulation specifying Article 18(3) of Regulation (EU) 2022/2554, before<br>taking into account financial recoveries of any type.<br>The monetary amount is to be reported as a positive value.<br>In the case of aggregated reporting in accordance with Article 7, the<br>total amount of costs and losses across all financial entities.<br>The data point shall be reported in units using a minimum precision<br>equivalent to thousands of units.<br>i|||||
|4.14.<br>Amount of<br>financial<br>recoveries|Total amount of financial recoveries.<br>Financial recoveries cover the occurrence related to the original loss<br>that is independent of that loss and that is separate in time, in which<br>funds or inflows of economic benefits are received from first or third<br>parties.|No|No|Yes|Monetary<br>The data point shall be<br>reported in units using a<br>minimum precision|

<!-- page 74 -->

|**Data field**|**Description**<br>i|**Mandatory**<br>**for initial**<br>**notification**|**Mandatory**<br>**for**<br>**intermediate**<br>**report**|**Mandatory**<br>**for final**<br>**report**|**Field type**|
|---|---|---|---|---|---|
||The monetary amount is to be reported as a positive value.<br>In the case of aggregated reporting in accordance with Article 7, the<br>total amount of financial recoveries across all financial entities.<br>i||||equivalent to thousands<br>of units|
|4.15.<br>Information<br>whether the<br>non-major<br>incidents<br>have been<br>recurring|i    i ii<br>Information on whether more than one non-major incident have been<br>recurring and are considered a major incident within the meaning of<br>Article 8(2) of Commission Delegated Regulation specifying Article 18(3)<br>of Regulation (EU) 2022/2554.<br>Financial entities shall indicate whether the non-major incidents have<br>been recurring and are considered as one major incident.<br>Financial entities shall also indicate the number of occurrences of these<br>non-major incidents.|No|No|Yes, if the<br>major<br>incident<br>comprises<br>more than<br>one non-<br>major<br>recurring<br>incidents.|Alphanumeric|
|4.16. Date<br>and time of<br>occurrence<br>of recurring<br>incidents|Where recurring incidents are being reported, date and time at which<br>the first ICT-related incident has occurred.|No|No|Yes, for<br>recurring<br>incidents|ISO 8601 standard UTC<br>(YYYY-MM-DD Thh:<br>mm:ss)|

<!-- page 75 -->



<!-- page 76 -->

#### **<u>ANNEX III</u>**

##### **Templates for notification of significant cyber threats**

|**Number**<br>**of field**|**Data field**<br>i ti  iii|
|---|---|
|1|Name of the entity submitting the notification<br>iii    i ti  iii|
|2|Identification code of the entity submitting the notification<br>i i ti  iii|
|3|Type of the financial entity submitting the notification<br>i i|
|4|Name of the financial entity<br>i i|
|5|LEI code of the financial entity|
|6|Primary contact person name|
|7|Primarycontactperson email|
|8|Primarycontactperson telephone|
|9|Second contactperson name|
|10|Second contactperson email|
|11|Second contactperson telephone<br>i  i|
|12|Date and time of detection of the cyber threat<br>ii|
|13|Description of the significant cyber threat<br>ii|
|14|Information aboutpotential impact<br>i  ii|
|15|Potential incident classification criteria|
|16|Status of the cyber threat<br>ii|
|17|Actions taken toprevent materialisation<br>iii|
|18|Notification to other stakeholders|
|19|Indicators of compromise<br>i|
|20|Other relevant information|

<!-- page 77 -->

#### **<u>ANNEX IV</u>**

##### **Data glossary and instructions for notification of significant cyber threats**

|**Data field**|**Description**|**Mandatory field**|**Field type**|
|---|---|---|---|
|1. Name of the<br>entity<br>submitting the<br>notification<br>iii|Full legal name of the entity submitting the notification.<br>iii    i ti  iii|Yes|Alphanumeric|
|iii<br>2. Identification<br>code of the<br>entity<br>submitting the<br>notification|Identification code of the entity submitting the notification.<br>Where financial entities submit the notification/report, the identification<br>code is to be a Legal Entity Identifier (LEI), which is a unique 20 alphanumeric<br>character code, based on ISO 17442-1:2020.<br>Where a third-party provider submits a report for a financial entity, they can<br>use an identification code as specified in the Commission Implementing<br>Regulation  specifyingArt. 28(9)from Regulation(EU)2022/2554.<br>i  i    ti|Yes|Alphanumeric<br>i|
|3. Type of<br>financial entity<br>submitting the<br>report|ii<br>Type of the entity under Article 2.1(a)-(t) of DORA submitting the report.|Yes, if the report is not<br>provided by the affected<br>financial entity directly.|Choice (multiselect):<br>- credit institution<br>- payment institution<br>- exempted payment<br>institution<br>- account information service<br>provider<br>- electronic money institution<br>- exempted electronic money<br>institution<br>- investment firm|

<!-- page 78 -->

|**Data field**|**Description**|**Mandatory field**|**Field type**|
|---|---|---|---|
||||- crypto-asset service provider<br>- issuer of asset-referenced<br>tokens<br>- central securities depository<br>- central counterparty<br>- trading venue<br>- trade repository<br>- manager of alternative<br>investment fund<br>- management company<br>- data reporting service<br>provider<br>- insurance and reinsurance<br>undertaking<br>- insurance intermediary,<br>reinsurance intermediary and<br>ancillary insurance<br>intermediary<br>- institution for occupational<br>retirement provision<br>- credit rating agency<br>- administrator of critical<br>benchmarks<br>- crowdfunding service<br>provider|

<!-- page 79 -->

|**Data field**|**Description**|**Mandatory field**|**Field type**|
|---|---|---|---|
||i i i  i|i i|- securitisation repository|
|4. Name of the<br>financial entity|Full legal name of the financial entity notifying the significant cyber threat.<br>i ii    i i i  i|Yes, if the financial entity is<br>different from the entity<br>submittingthe notification.<br>i i|Alphanumeric|
|5. LEI code of<br>the financial<br>entity|Legal Entity Identifier (LEI) of the financial entity notifying the significant<br>cyber threat, assigned in accordance with the International Organisation for<br>Standardisation.<br>i i|Yes, if the financial entity<br>notifying the significant<br>cyber threat is different from<br>the entity submitting the<br>report|Unique alphanumeric 20<br>character code, based on ISO<br>17442-1:2020|
|6. Primary<br>contact person<br>name|Name and surname of the primary contact person of the financial entity.|Yes|Alphanumeric|
|7. Primary<br>contact person<br>email|Email address of the primary contact person that can be used by the<br>competent authority for follow-up communication.|Yes|Alphanumeric (|
|8. Primary<br>contact person<br>telephone|Telephone number of the primary contact person that can be used by the<br>competent authority for follow-up communication.<br>Telephone number shall be reported with all international prefixes (e.g.<br>+33XXXXXXXXX)<br>i i|Yes|Alphanumeric|
|9. Second<br>contact person<br>name|Name and surname of the second contact person of the financial entity or an<br>entity submitting the notification on behalf of the financial entity, where<br>available.|Yes, if name and surname of<br>the second contact person of<br>the financial entity or an<br>entity submitting the<br>notification for the financial<br>entityis available.|Alphanumeric|

<!-- page 80 -->

|**Data field**|**Description**|**Mandatory field**|**Field type**|
|---|---|---|---|
|10. Second<br>contact person<br>email|Email address of the second contact person or a functional email address of<br>the team that can be used by the competent authority for follow-up<br>communication, where available.|Yes, if email address of the<br>second contact person or a<br>functional email address of<br>the team that can be used by<br>the competent authority for<br>follow-up communication is<br>available.|Alphanumeric|
|11. Second<br>contact person<br>telephone|Telephone number of the second contact person that can be used by the<br>competent authority for follow-up communication, where available.<br>Telephone number shall be reported with all international prefixes (e.g.<br>+33XXXXXXXXX).<br>i    i i|Yes, if telephone number of<br>the second contact person<br>that can be used by the<br>competent authority for<br>follow-up communication is<br>available.|Alphanumeric|
|12. Date and<br>time of<br>detection of the<br>cyber threat<br>i|Date and time at which the financial entity has become aware of the<br>significant cyber threat.<br>i        i|Yes|ISO 8601 standard UTC (YYYY-<br>MM-DD Thh: mm:ss)|
|13. Description<br>of the<br>significant cyber<br>threat|Description of the most relevant aspects of the significant cyber threat.<br>Financial entities shall provide:<br>- a high-level overview of the most relevant aspects of the significant cyber<br>threat;<br>- the related risks arising from it, including potential vulnerabilities of the<br>systems of the financial entitythat can be exploited;|Yes|Alphanumeric|

<!-- page 81 -->

|**Data field**|**Description**|**Mandatory field**|**Field type**|
|---|---|---|---|
|i|- information about the probability of materialisation of the significant cyber<br>threat; and<br>- Information about the source of information about the cyber threat.<br>i   i        i|||
|14. Information<br>about potential<br>impact<br>i|Information about the potential impact of the cyber threat on the financial<br>entity, its clients and/or financial counterparts if the cyber threat has<br>materialised<br>ii|Yes|Alphanumeric<br>i|
|15. Potential<br>incident<br>classification<br>criteria|The classification criteria that could have triggered a major incident report if<br>the cyber threat had materialised.<br>i          i i|Yes|Choice (multiple):<br>- Clients, financial counter-<br>parts and transactions af-<br>fected<br>- Reputational impact<br>- Duration and service down-<br>time<br>- Geographical spread<br>- Data losses<br>- Critical services affected<br>- Economic impact|
|16. Status of the<br>cyber threat|Information about the status of the cyber threat for the financial entity and<br>whether there have been any changes in the threat activity.<br>Where the cyber threat has stopped communicating with the financial<br>entity’s information systems, the status can be marked as inactive. If the<br>financial entity has information that the threat remains active against other<br>parties or the financial system as a whole, the status should be marked as<br>active.|Yes|Choice:<br>- active<br>- inactive|

<!-- page 82 -->

|**Data field**|**Description**|**Mandatory field**|**Field type**|
|---|---|---|---|
|17. Actions<br>taken to prevent<br>materialisation<br>iii|High-level information about the actions taken by the financial entity to<br>prevent the materialisation of the significant cyber threats, if applicable.<br>i  iii       i ii|Yes<br>i ii|Alphanumeric|
|18. Notification<br>to other<br>stakeholders|Information about notification of the cyber threat to other financial entities<br>or authorities.<br>i    i     i|Yes, if other financial entities<br>or authorities have been<br>informed about the cyber<br>threat).<br>i|Alphanumeric|
|19. Indicators of<br>compromise|Information related to the significant threat that may help identify malicious<br>activity within a network or information system (Indicators of Compromise,<br>or IoC), where applicable.<br>The IoC provided by the financial entity may include, but not be limited to,<br>the following categories of data:<br>• IP addresses;<br>• URL addresses;<br>• Domains;<br>• File hashes;<br>• Malware data (malware name, file names and their locations, specific<br>registry keys associated with malware activity);<br>• Network activity data (ports, protocols, addresses, referrers, user agents,<br>headers, specific logs or distinctive patterns in network traffic);<br>• E-mail message data (sender, recipient, subject, header, content);<br>• DNS requests and registry configurations;<br>• User account activities (logins, privileged user account activity, privilege<br>escalation);|Yes, if information about<br>indicators of compromise<br>connected with the cyber<br>threat are available.)|Alphanumeric|

<!-- page 83 -->

|**Data field**|**Description**|**Mandatory field**|**Field type**|
|---|---|---|---|
||• Database traffic (read/write), requests to the same file.<br>In practice, this type of information may include data relating to, for<br>example, indicators describing patterns in network traffic corresponding to<br>known attacks/botnet communications, IP addresses of machines infected<br>with malware (bots), data relating to “command and control” servers used<br>by malware (usually domains or IP addresses), URLs relating to phishing sites<br>or websites observed hosting malware or exploit kits, etc.|||
|20. Other<br>relevant<br>information|Any other relevant information about the significant cyber threat|Yes, if applicable and if there<br>is other information<br>available, not covered in the<br>template.|Alphanumeric|

<!-- page 84 -->

# 6. Accompanying documents

## 6.1. Draft cost-benefit analysis / impact assessment

According to Articles 10 of Regulations (EU) No 1093/2010, 1094/2010 and 1095/2010 of the European Parliament and of the Council (ESAs’ Regulations), the ESAs shall analyse the potential costs and benefits of draft Regulatory Technical Standards (RTS) developed by the ESAs. The RTS and the Implementing Technical Standards (ITS) developed by the ESAs shall therefore be accompanied by an Impact Assessment (IA) which analyses ‘the potential related costs and benefits.'

This analysis presents the IA of the main policy options included in this Final report (FR) on RTS and the ITS on the content and timing of incident reports under Article 20 of the DORA Regulation.

- A. Problem identification

DORA (Art. 19) requires financial entities (FEs) to report major ICT-related incidents to competent authorities (CAs). CAs, in turn, will forward the received incident reports to EBA, ESMA, EIOPA and/or ECB. Article 20a of DORA mandates the ESAs to develop through the Joint Committee the content of the incident reports for major ICT-related incidents, the timelines for submitting incident reports and notification, and the content of the voluntary cyber threats notifications.

The information is to be reported for major ICT-related incidents across 20 types of FEs within the scope of DORA. Accordingly, the requirements of the RTS will impact more than 20 000 FEs. DORA requires that FEs provide both initial notifications and intermediate and final reports on major incidents.

The reporting exercise is complex and requires alignment of reporting practices across many types of FEs, to ensure a smooth data collection, transmission and processing.

- B. Policy objectives

The main objective of the RTS and ITS on the content and timing of incident reports is that CAs obtain sufficient and good quality information about major ICT-related and security and operational payment-related incidents and significant cyber threats in a timely manner, while avoiding the imposition of a disproportionate operational burden on reporting FEs and ensuring proportionality for all types of FEs within the scope of DORA. In addition, the RTS aims to have data fields that are simple, concise, and clear.

##### C. Baseline scenario

The baseline scenario is the situation where the current reporting requirements are kept, without further changes or further harmonisation. This includes:

<!-- page 85 -->

FINAL REPORT ON RTS AND ITS ON CONTENT, FORMAT, TIMELINES AND PROCEDURES FOR REPORTING OF MAJOR INCIDENTS AND SIGNIFICANT CYBER THREATS UNDER DORA

- ENISA taxonomy, NIS 2

- PSD2 payment-related major incidents

The Directive (EU) 2022/2555 or Network and Information Security (NIS2) Directive was adopted on 17 January 2023, at the same time as DORA. It is an expansion of NIS Directive, which was the first piece of EU-wide legislation on cybersecurity aiming to achieve a high common level of cyber security across the EU. NIS1, and subsequently NIS2, are considered as the horizontal framework for cybersecurity in the EU and serves as a baseline standard for a minimum harmonisation of all sectoral legislation in this field.

##### **Policy issue 1: general approach on timelines for reporting major ICT-related incidents**

Option 1A - a harmonised set of reporting timelines applicable to all FEs, embedding proportionality within the common timelines

Option 1B - a harmonised timelines for two groups of FEs (smaller and larger firms) reflecting proportionality

Option 1C - separate timelines for the different types of FEs within the scope of DORA.

Option 1A ensures harmonisation and streamlining of requirements, in line with the objectives of DORA. It will also be simpler to apply, as the rules will be the same for all FEs.

Option 1B will provide proportionality along the size dimension. However, it may be difficult to achieve a single classification by size that would be meaningful for all the types of FEs covered by DORA. Providing multiple classifications depending on the type of FEs would add complexity and fragmentation to the framework.

Finally, Option 1C, would also be proportionate, but would require tailored timelines for each type of FEs covered under DORA. Such an approach would be very complex to implement, apply and monitor. Due to its low level of harmonisation, it might determine unjustified differences in treatment among FEs.

Options 1B and 1C risk loosing situational awareness of CAs in times of crisis, as many of the underlying technologies which may be impacted are ubiquitous across FEs.

Given the above benefits and costs, Option 1A is preferred. It also appears the one most in line with the overarching harmonisation and simplification objectives of DORA.

##### **Policy issue 2: Timelines for reporting of major ICT-related incidents’**

<!-- page 86 -->

Information on major ICT-related incident is provided in 3 stages: initial notification, intermediate report and final report that are to be submitted to the CAs within specific timelines. When reviewing the timelines for each of these submissions, the following options were considered:

Option 2a: replicate NIS2 reporting requirements.

Option 2b: align to the extent possible with NIS2, with adjustments to consider DORA specificities.

Option 2c: introduce separate DORA-specific requirements

Alignment with NIS2 (i.e. Option 2a or 2b) is generally preferred as NIS2 provides a horizontal framework that has been applied over many years. Moreover, some FEs within the scope of DORA are covered in NIS2, therefore synergies between the frameworks will be desirable. Finally, NIS2 indicates that sector-specific legislation that are lex specialis should be at least as stringent as the requirements set out in NIS2.

However certain aspects are specific to DORA, and therefore had to be adjusted:

- While initial notification from the time of FEs become aware of the incident is 24h in line with the early warning under NIS2, the submission deadline from the moment of classification is not covered under NIS2, and therefore has been assessed separately. In particular, potentially shorter timelines will be applied for the reporting of the initial notification from the moment of classification of the incident as major, adequate even for most time critical notifications (4 hours). Thus DORA being more stringent than NIS2.

- The intermediate report (incident notification) under NIS2 is submitted without undue delay and in any event within 72 hours of becoming aware of the significant incident. The timeline envisaged under DORA is the latest within 72 hours from the submission of the initial notification, which gives additional hours for FEs. However, it should be noted that most of the information requested under NIS2 is required in a high-level way in the initial notification. Moreover, the current reporting template for intermediate report is more detailed compared to NIS2.

Option 2b therefore is preferred.

##### **Policy issue 3: Data fields of the notifications and reports for incident reports and cyber threats**

Option 3a: minimalistic approach, asking only for essential data to classify an incident and understand its nature and impact

Option 3b: a balanced approach, asking immediately for essential data fields, and allowing FEs to provide other relevant fields that may be helpful to the NCAs in a scattered manner

Option 3c: Comprehensive approach, asking for all the data that may be needed for supervisory, regulatory or statistical purposes

<!-- page 87 -->

FINAL REPORT ON RTS AND ITS ON CONTENT, FORMAT, TIMELINES AND PROCEDURES FOR REPORTING OF MAJOR INCIDENTS AND SIGNIFICANT CYBER THREATS UNDER DORA

Option 3a ensures that the FEs’ focus on what is essential, envisages less resources and costs related to filling in template and data processing by NCAs. However, with this approach, there is the risk of some important information missing. Moreover, there may be a lack of (i) situational awareness by CAs to identify where a supervisory response is required; (ii) unnecessary increase of communications between the CA and FE during time of stress and (iii) missing statistical information to allow for the awareness and learning in the financial system on an ongoing basis.

Option 3c, by contrast ensures that all data is available, so that the CAs can have a good understanding of the situation, including the detailed specificities of each incident. This would allow the CAs to conduct additional data processing, such as statistical analysis, to get additional insights into the patterns of the reported incidents. The drawback of this approach is that it would involve higher costs and resources related to filling the templates on the FEs side and processing the data on the CAs’ (and ESAs’) side.

Option 3b achieves a good balance between essential and comprehensive information, and hence is the preferred option. It would allow the CAs to get more information, but without overburdening the FEs with the need to provide too much data. In addition, it will allow meeting the needs of other authorities and bodies, such as resolution authorities, CSIRTs and others. Furthermore, FEs are permitted to correct information submitted in an initial notification and intermediate report and use estimates when initially submitting these.

Option 3b is therefore preferred.

##### **Policy issue 4: ITS on the format and process of reporting major incidents**

The ITS centres around the template for reporting and supporting technical details designed in the similar way as other prudential reporting requirements. Three options were considered on the way the templates are structured

Option 4a: Submit the notification and reports in an incremental manner (current PSD2 approach)

Option 4b: Structured intermediate and final reports and a general free text field for the initial notification

Option 4c: Single template with data fields, which will clearly indicate which fields are expected to be submitted with the initial notification, the intermediate report and final report respectively.

Option 4a, while currently applied as part of PSD2 approach for reporting major payment-related incidents, would not allow FEs to easily submit additional information about the incident that may be available, if this information is required by a report to be submitted at a later stage (e.g. receiving with the initial notification information that is requested only with the final report). Such information, if available early could be useful to the CAs.

<!-- page 88 -->

FINAL REPORT ON RTS AND ITS ON CONTENT, FORMAT, TIMELINES AND PROCEDURES FOR REPORTING OF MAJOR INCIDENTS AND SIGNIFICANT CYBER THREATS UNDER DORA

Option 4b allows the submission of the initial notification in a general free text format. This approach acknowledges the importance of submitting in a flexible and simple manner the initial notification as soon as possible, even when data is incomplete. This approach would be easy to implement, as it would not require a template. However, the absence of structured data will lead to issues for CAs and the ESAs in assessing the information received and automatically processing it, especially in cases where the report needs to be forwarded to other authorities.

Finally, Option 4c, is more complex to implement technically. However, it provides a good balance between the flexibility for the FEs on the one hand, as FEs can populate also fields that are not necessarily expected to be submitted with the respective notification/intermediate report in the cases where FEs possess this information, and, on the other hand, it ensures that the CAs get all the available data in a structured form.

Considering, the above advantages and drawbacks, option 4c is preferred.

##### **Policy issue 5: Optionality of data fields**

Option 5a: All data fields optional

Option 5b: All data fields mandatory

Option 5c: Specific fields mandatory and others conditional

Option 5d: Data fields for the initial notification optional, the other data fields mandatory

Option 5a envisages that all the fields are optional. This approach would provide flexibility and would ensure that the FEs will submit the major ICT-incident report even when not all data is available. It will also mean less burden and costs for the FEs to fill in the templates. On the drawbacks side, this approach may lead to low data quality, missing out on essential information, lack of harmonisation, as well as inability for the CAs and ESAs to assess the data provided in a consistent, efficient and structured manner. Moreover, it will not be legally sound and reflective of the mandatory and binding nature of Regulatory Technical Standards.

Option 5b, which requires all data fields to be mandatory, has the benefit of having all data available for the CAs and would ensure full consistency and harmonisation of data. On the other hand, such a strict approach may result in missing information being an obstacle to submission. Alternatively, the data may be filled in by the FEs with irrelevant or inaccurate information, just to fulfil the mandatory requirement, and to be able to submit the report. Finally, this option would be burdensome for the FEs to fill in the templates and will introduce additional cost.

Both Option 5a and 5b are seen as either too lax or too restrictive, so are not preferred. Option 5c and 5d represent a hybrid approach, combining both optional, conditional and/or mandatory fields.

Option 5c requires that the FEs fill in only the essential information (as defined in this draft CP), ensuring that NCAs have the essential information, while at the same time giving flexibility to FEs to provide more information should they wish to, while not being an obstacle to submission of the

<!-- page 89 -->

report swiftly. This approach allows the FEs to tailor the response based on the nature and impact of the incident, and represents a smaller reporting burden. While this approach does not ensure the consistency and harmonisation of all the information, it ensures consistency and harmonisation of essential information for the CAs to process it in a more efficient and automatic manner. The drawback of this approach is that some incident=specific fields may be missing, but it should be acceptable, since CAs can identify these and request an update to the incident report so that CAs can conduct their core assessment.

Option 5d, which requires that the data in the initial notification only is optional, has the benefit of allowing the initial notification to be submitted swiftly. This gives the FEs flexibility, and ensures a lower reporting burden at a time when it is most crucial to manage the incident. The drawback of this option is that the initial notification includes some essential information that should be provided to the CAs. Lack of such information in the first submission may lead to incomplete assessment of the situation by supervisors, and the potential inability to identify spill-over effects to other FEs. Moreover, it will not be legally sound and reflective of the mandatory and binding nature of the RTS.

Given the above arguments, Option 5c is preferred, as it provides sufficient flexibility to the FEs and ensures that the CAs have all the essential information in a timely manner.

D. Cost-benefit analysis

When comparing with the baseline scenario (where the FEs subject to existing incident reporting frameworks, such as NIS and PSD2) keep reporting using these), the RTS and the ITS are expected to bring benefits by achieving a higher level of harmonisation of reporting templates, timelines, data fields and definitions, which will increase data comparability and quality. This in turn will contribute to more effective supervision and monitoring of the major ICT-related incidents by the NCAs and ESAs, in line with the DORA requirements. In that way, these RTS and ITS contribute to ensuring the safety and soundness of the European financial system.

The RTS is expected to lead to moderate costs to FEs in relation to the adjustment of the infrastructure and process to align with the new reporting requirements. CAs will incur one-off costs related to implementation of the infrastructure and processes, as well as incurring costs related to processing of data. These costs are expected to be moderate, given that the costs of the RTS are only incremental to the costs for implementing the existing reporting requirements set out in DORA.

<!-- page 90 -->

FINAL REPORT ON RTS AND ITS ON CONTENT, FORMAT, TIMELINES AND PROCEDURES FOR REPORTING OF MAJOR INCIDENTS AND SIGNIFICANT CYBER THREATS UNDER DORA

- 6.2. Feedback on the public consultation and on the opinion of the ESAs stakeholder groups

The ESAs publicly consulted on the draft proposal contained in this paper.

The consultation period lasted for 3 months and ended on 4 March 2024. 109 responses were received.

This paper presents a summary of the key points and other comments arising from the consultation, the analysis and discussion triggered by these comments and the actions taken to address them if deemed necessary.

In many cases several industry bodies made similar comments or the same body repeated its comments in the response to different questions. In such cases, the comments, and ESAs analysis are included in the section of this paper where ESAs considers them most appropriate.

Changes to the draft RTS and ITS have been incorporated as a result of the responses received during the public consultation.

<!-- page 91 -->

### **Views of the ESAs Stakeholder Groups and ESAs’ analysis**

#### **General comments**

The SGs welcome and support the ESAs’ general approach of aligning the requirements of these RTS and ITS, to the greatest extent possible, with existing sectoral legal instruments, such as the revised EBA Guidelines on major incident reporting under Directive (EU) 2015/2366 (PSD2), and the various related Guidelines issued by ENISA under Directive (EU) 2022/2555 (NIS2). The SGs agree that cross-sectoral harmonisation is essential given that ICT incidents and cyber-threats are not inherently sector-specific and should therefore be addresses in a consistent manner that concentrates on the nature and significance of the incident or threat rather than the place where it originates or is first detected. Within the financial sector, a degree continuity of reporting requirements with existing, proven incident reporting frameworks is, of course, highly desirable to reduce implementation costs and capitalise on existing investments in infrastructure, systems. skills and experience.

##### **Response from the ESAs**

The ESAs have acknowledge the preference of the ESAs Stakeholder Groups of aligning the RTS and ITS with existing sectorial legal instruments and for ensuring cross-sectorial harmonization and consistency. The ESAs have retained this approach in the draft RTS and ITS following the public consultation.

**Q1. Do you agree with the proposed timelines for reporting of major incidents? If not, please provide your reasoning and suggested changes.**

The SGs largely agree with the ESAs proposal to introduce harmonised timelines for all FEs across all sectors (policy option 1a).

While the SGs acknowledge that some of the sectors covered by DORA operate in very different ways – including, in particular, the architecture and use of ICT systems and the frequency and ‘cycle time’ of transactions – they appreciate that ICT-related risks are capable of propagating rapidly and across sectors. It is of critical importance, therefore, for financial institutions – as much as for other providers of essential services that are subject to similar obligations, e.g. under Directives (EU) 2022/2555 (NIS2) and 2022/2557 (CER2) – to adhere to consistent, harmonised timelines. Moreover, some entities subject to incident reporting under DORA may be in scope of more than one regulator; different timelines could create uncertainty and needlessly complicate the implementation process for these entities.

From a sectoral perspective, however, some members of the SGs observe that the proposed timelines may not be feasible to implement for the insurance sector, in particular. They note that these deadlines are stricter than any comparable legislation that applies to the sector – e.g. 72 hours under GDPR or 24 hours for an ‘early warning’ under NIS 2. They suggest that a more appropriate timeline would be for an initial notification to be submitted, at the latest, within 24

<!-- page 92 -->

FINAL REPORT ON RTS AND ITS ON CONTENT, FORMAT, TIMELINES AND PROCEDURES FOR REPORTING OF MAJOR INCIDENTS AND SIGNIFICANT CYBER THREATS UNDER DORA

hours after classification, or on the next working day if the due date a major incident is detected on a weekend or bank holiday. They propose that the intermediate report could be submitted within ten working days of the initial notification, and the final report within 30 working days from the permanent resolution of the incident.

The SGs emphasise that proportionality must be maintained in order not to overload smaller entities which may have limited capacities and may therefore be less capable of detecting, analyzing and reporting on ICT incidents than their larger peers. The SGs therefore welcome the provisions in Article 6(2) and 6(3) RTS, which exempt FEs from the obligation to file intermediate and final reports for major incidents over the weekend or bank holidays if they are not classified as ‘significant’ or the incident does not have a systemic or a cross-border impact. The SGs are satisfied, moreover, that a significant degree of proportionality is already reflected in the criteria for classifying an incident as ‘major’ and refer to their comments to the ESAs’ earlier consultation on this matter.

The SGs note that the ability of FEs which rely on third-party providers (TPPs) to operate some or all of their ICT services to report on major incidents in a timely manner critically depends on the alertness and responsiveness of these TPPs. An incident that occurs within the sphere of the TPP and affects the operations of a FE may not immediately be detected by the FE. Instead, the FE may be reliant upon the TPP to issue an alert. The responsibility for timely reporting, however, still lies with the FE unless incident reporting itself has been outsourced (Article 6 ITS). It is important, in any event, that the relevant service-level agreements are consistent with FEs’ obligations under DORA. It may be helpful, in this context, for the incident reporting framework to provide additional transparency on the effectiveness of these arrangements so that regulation and supervision can be designed and calibrated more effectively.

The SGs agree with the principle of aligning the reporting framework under DORA as much as possible with that of NIS2, subject to adjustments for financial-sector DORA specificities (policy option 2b).

Given the interconnectedness of the financial sector, and the potential systemic risk arising from a major incident, the introduction of a shorter notification period (24 hours from detection) and of an additional criterion (4 hours after the incident has been classified as ‘major’) appears appropriate and prudent. The SGs notes, however, that the rationale for extending the deadline for submission of the final report from 20 days (under NIS2) to one month is not well explained in the draft RTS. The SGs appreciate that a balance needs to be struck between the objectives of incentivising entities to report, resolve, and analyse major incidents rapidly, on the one hand, and the need to allow for a thorough forensic analysis and ex-post assessment, on the other. The draft RTS appears to prioritise the latter – if so, the argument should be spelt out more clearly.

##### **Response from the ESAs**

<!-- page 93 -->

The ESAs agree with the views to ensure harmonised and consistent incident reporting framework, including timelines.

Regarding the points on sector-specificities for the insurance sector, the ESAs view this would bring divergent approaches, fragmentation and unlevel-playing field. Accordingly, the ESAs have not introduced such changes. However, to address on some of the points about additional time, the ESAs extended slightly the time for submission of intermediate report and final report by having the timeline counted from the submission of the initial notification or the latest intermediate report (when regular activities have been recovered) respectively, instead of the moment of classification. The ESAs have also exempted smaller entities from weekend reporting, which should bring further proportionality and address further the concerns expressed by the insurance stakeholders. Moreover, it is worth highlighting that the classification criteria for major ICT-related incidents already embed proportionality.

The ESAs also welcome the positive assessment of the ESAs Stakeholder Groups on the level of proportionality ensured with the reporting timelines and weekend reporting. The ESAs would like to highlight that they have introduced further proportionality by reducing the number of reporting fields in the reporting template, including by significantly streamlining the requested information in the initial notification to not put burden on entities while they will be handling the major incident.

On the service-level agreements between FEs and TPPs, the ESAs would like to highlight that it goes beyond the legal mandate conferred by DORA. Furthermore, the ESAs are not able to address requirements directly to TPPs.

The timeline for submission of the final report under the draft RTS is aligned with the one month deadline set out in NIS2.

**Q2. Do you agree with the data fields proposed in the draft RTS and the Annex (I and II) to the ITS for inclusion in the initial notification for major incidents under DORA? If not, please provide your reasoning and suggested changes.**

The SGs agree with the ESAs approach to differentiate between essential, mandatory data fields and additional, optional data fields that provide valuable information for supervisory, regulatory or statistical purposes (policy option 3b).

The SGs agree, in principle, with the proposed format and data fields of the initial report, subject to the following observation:

- As mentioned previously (Q1.), additional information on the circumstances of the detection of a major incident could be useful for supervisory authorities to evaluate the effectiveness of outsourcing arrangements, and the attendant sharing of monitoring and incident reporting responsibilities. With respect to fields 1.16 and 1.17 it may be of considerable relevance for the assessment of the incident by supervisory authorities to include information on whether the

<!-- page 94 -->

incident was detected by the affected TPP or by the FE. An additional, optional data field could be added for that purpose.

- Some members of the SGs observe, however, that certain data points, in particular items (d), (e), (g) and (h) from Article 3, might be included more appropriately in the intermediate or final notification as this information may be too burdensome to collect at the time of the initial notification, or might not yet be available.

##### **Response from the ESAs**

The ESAs welcome the broad support for the approach with the data fields. Regarding the proposal to add a field in the general information on whether the incident is detected by the TPP or the FE, the ESAs would like to clarify that such fields exist in the initial notification.

The fields proposed to be moved to the intermediate or final report related to the discovery of the incident, classification criteria, impact in other Member States and information about impact on TPPs or other FEs, the ESAs would like to clarify that the first three are high-level and should be available to the FE at the time of submission of the initial notification. The impact on TPPs or other FEs has been deleted and covered in the description of the incident, if applicable. Regarding the impact in other Member States, this information is critical to enable timely assessment of the need to forward notifications to CAs in other Member States where the incident has an impact.

**Q3. Do you agree with the data fields proposed in the draft RTS and the Annex (I and II) to the ITS for inclusion in the intermediate report for major incidents under DORA? If not, please provide your reasoning and suggested changes.**

The SGs agree, in principle, with the proposed format and data fields of the intermediate report, subject to the following observations:

- For the purposes of completing fields 3.8 to 3.10, FEs are required to make an assessment of the number/percentage of financial counterparties affected by the incident and the impact of the incident on these counterparties. The SGs agree with the intended purpose of this information, i.e. to alert supervisors to potential spillover effects and any risk of cross-border contagion. FEs may find it difficult, however, to provide accurate, factual information on these points at the time when the intermediate report is due, i.e. most likely before a comprehensive forensic analysis could have been completed. The draft RTS should therefore be amended to clarify that the reporting entity would only be expected to provide a preliminary assessment on this stage, based on available information and reasonable assumptions. This preliminary assessment should then be updated and completed in the final report.

- Some members of the SGs expressed concerns that the timeline of 72 hours may not allow sufficient time for companies to provide material updates. They suggest that reporting should be reduced so as to not pose an excessive burden while the incident is ongoing. In particular, they suggest that information already covered by the initial notification (items (d) and (e) of

   - 94

<!-- page 95 -->

FINAL REPORT ON RTS AND ITS ON CONTENT, FORMAT, TIMELINES AND PROCEDURES FOR REPORTING OF MAJOR INCIDENTS AND SIGNIFICANT CYBER THREATS UNDER DORA

Article 4) should be limited, and non-essential information that will require more time to be collected (items (b), (k) and (l) of Article 4) should be moved to the final report.

- Some FEs also expressed concerns about the breadth of the requested information on affected infrastructure components (field 3.31). They argue that the list of components is too detailed, bearing in mind that many components may be affected in a major incident. The SGs are of the view that the relevance of this information depends materially on the nature of the incident. Reporting at the proposed level of granularity appears justified if this information appears relevant to assess, in particular, the potential cause, scope, or systemic risk, i.e. the speed and scale of propagation, of the incident. A detailed list should be provided in the final report, in any event.

- For the purposes of correctly determining the time for submission of the intermediate report (item. b. of Article 6(1) RTS), it would be helpful to define in more detail when _“regular activities”_ are deemed to “ _have been recovered and business is back to normal”_ . In particular, it appears unclear if all services have to be restored to or whether a partial resumption of services would be considered sufficient. Similarly, it is not entirely clear if services should be considered as having been restored as long as ‘temporary actions’ (field 3.37) are still in place.

##### **Response from the ESAs**

Regarding the information about clients, financial counterparts and transactions affected, the ESAs would like to highlight that the instructions of the fields clearly envisage the possibility for provision of estimates if actual numbers are not available. Accordingly, the ESAs have not amended the draft ITS.

On the proposal to delete the fields on type of incident or the detailed information about the classification criteria, the ESAs disagree since this information is crucial for the assessment of the incident by CAs.

Regarding the comments to move specific data fields to the final report (vulnerabilities exploited, indicators of compromise), the ESAs have deleted the field vulnerabilities exploited due to concerns raised by various stakeholders (see also the Feedback table in the next sub-section). The ESAs have retained the indicators of compromise, where applicable, in the intermediate report to ensure alignment with NIS2.

On the information on infrastructure components, the ESAs view the level of detail of the information requested sufficient and not burdensome, especially since the mandatory requirement is to provide the description or name of affected infrastructure components or systems, with any additional information being complementary.

The ESAs have introduced minor changes to reflect on the clarifications sought on different terminology with more details available in the feedback table.

<!-- page 96 -->

FINAL REPORT ON RTS AND ITS ON CONTENT, FORMAT, TIMELINES AND PROCEDURES FOR REPORTING OF MAJOR INCIDENTS AND SIGNIFICANT CYBER THREATS UNDER DORA

**Q4. Do you agree with the data fields proposed in the draft RTS and the Annex (I and II) to the ITS for inclusion in the final report for major incidents under DORA? If not, please provide your reasoning and suggested changes.**

The SGs agree, in principle, with the proposed format and data fields of the final report, subject to the following observations:

- As for the intermediate report, the conditions for submission of the final report ( _“the incident has been resolved permanently”;_ item. c. of Article 6(1) RTS) should be defined more precisely. The SGs are mindful that the problem management process may be complex and time-consuming, and may not be completed within one month even though normal operations may have been fully restored by then. Arguably, the final report should be submitted at the earliest possible time, but not until the root cause of the incident has been identified and analysed, and a permanent fix has been applied.

- In the present draft ITS, FEs are required to provide a description of data losses associated with the incident (field 3.23). According to the current wording, “the FE may also indicate the type of data involved in the incident.” The SGs are of the view that this wording suggests a degree of optionality that does not correspond to either the classification of the item in this ITS (as ‘mandatory’ for both the intermediate and final report) or the separate, but related legal obligation to report a ‘personal data breach’ to the CA under Article 33(1) of Regulation (EU) 2016/679 (GDPR) within 72 hours of its detection. In the interest of legal consistency, transparency, and procedural efficiency, the SGs would suggest to add clear instructions in this field that any loss of personal data in the context of the incident would be have to be notified, assessed and, if appropriate, notified to the CAs.

- Some members of the SGs are of the view that the current deadline for the final report –one month after the incident or one day after closing – may not be feasible, especially in the insurance sector, as FEs will be focused on resolving the incident and not have sufficient time to gather the necessary data.

##### **Response from the ESAs**

On the reference to permanent resolution as a reference point for the submission of the final report, the ESAs agree with the comments made and have amended the draft RTS by focusing on the root cause analysis only.

The data breaches as type of incident fall within the scope of the draft RTS on incident classification, which was published in January 2024.

Regarding the timeline of the final report, it is consistent with NIS2 and provides sufficient time for FEs to obtain the necessary information (one month after the business has been recovered). It should also be noted that the ESAs have extended the timeline for submission of the final report

<!-- page 97 -->

(from the submission of the intermediate report, rather than the moment of classification of the incident).

**Q5. Do you agree with the data fields proposed in the RTS and the Annex (III and IV) to the draft ITS for inclusion in the notification for significant cyber threats under DORA? If not, please provide your reasoning and suggested changes.**

The SGs agree with the ESAs approach of creating a simple, low-barrier template to encourage FEs to report cyber threats, which is voluntary. In the interest of making this data usable, e.g. for sectoral/cross-sectoral threat analysis and statistical purposes, a broad categorisation, in addition to the threat description (field 14), may be useful. These broad categories could be based, for instance, on the list used by ENISA in its periodic Threat Landscape (ETL) report. This categorisation may require inserting an additional, mandatory data field.

##### **Response from the ESAs**

To incentivize FEs to submit notifications about significant cyber threats and not posing burden to FEs, the ESAs would like to keep the mandatory fields to a minimum. Moreover, the information may be captured by the description of the cyber threat. Finally, the mandate has been developed in consultation with ENISA. Accordingly, the ESAs have not introduced any changes to the draft RTS and ITS.

**Q6. – Do you agree with the proposed reporting requirements set out in the draft ITS? If not, please provide your reasoning and suggested changes.**

The SGs agree in principle with the ESAs proposed approach. They note, however that if an incident affects several FEs within a consolidated group, it should be possible for them to file one consolidated report, by the parent company, provided that all affected entities are supervised by the same CA. Some members of the SGs suggest that it should be possible for FEs to submit the reports in any of the official EU languages, including English, as the need to translate them for the regulator prior to submission may cause delays.

##### **Response from the ESAs**

The ESAs agree with the views expressed by the ESAs stakeholder groups and have amended the draft ITS by introducing a new Article (7) with specific requirement about aggregated reporting. Additional information about the rationale and the changes introduced are available in the Rationale section, the Feedback table, Article 7 of the draft ITS and Annex II to the draft ITS.

On the language of reporting, the ESAs would like to clarify that the RTS and ITS cannot impose a specific language of reporting.

<!-- page 98 -->



<!-- page 99 -->

### **Summary of responses to the consultation and the EBA’s analysis**

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|**Feedback on**|**the general comments**|||
|DORA-NIS2<br>interplay|Several<br>respondents<br>suggested<br>ensuring<br>further<br>consistency between DORA and NIS2 by ensuring the<br>timelines for incident reporting and the information<br>requested are consistent.|The ESAs would like to highlight that the proposed requirements<br>for reporting major ICT-related incidents have already been<br>much aligned and made consistent with NIS2 in line with the<br>requirements of Article 20 of DORA. It should also be noted that<br>Article 4 of NIS2 introduces the_lex specialis_regime of DORA<br>(being a sector-specific legislation) over NIS2 and provides that<br>the reporting requirements for major incidents under such<br>sector-specific legislation should be ‘at least equivalent in effect’<br>to those laid down in NIS2. The ESAs would like to clarify that this<br>does not mean that the requirements in relation to the timelines<br>for reporting and the amount of information requested should<br>be identical.<br>Following the public consultation, the ESAs assessed whether the<br>proposed requirements in the Consultation paper and the<br>amended requirements following the public consultation were<br>aligned with NIS2. Accordingly, the ESAs arrived at the view that<br>all provisions in the amended RTS and ITS are ‘at least equivalent<br>in effect’ to the requirements in NIS2. In particular:<br>• the 24-hour timeline for submission of initial notification after<br>the FE has become aware of the incident were deemed identi-<br>cal to NIS2, with the requirement to submit the initial notifica-<br>tion 4 hours after classification being stricter for some larger<br>and more systemic FEs;|No specific change but<br>related amendments<br>introduced with regard to<br>the submission of the<br>intermediate report.|

<!-- page 100 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|||• the timelines for reporting of the intermediate report at the<br>latest within 72 hours from the submission of the initial notifi-<br>cation in DORA were deemed similar (slightly longer and more<br>relaxed) compared to the requirement to submit incident no-<br>tification within 72 hours from the moment of becoming<br>aware of the significant incident in NIS2 (as envisaged in the<br>draft that was publicly consulted). However, since the key at-<br>tributes required in the incident notification in NIS2 will be re-<br>quired in a high-level way in the initial notification in DORA,<br>which is submitted within 24 hours, and that the intermediate<br>report under DORA requires more information compared to<br>NIS2, in practice the DORA requirements are considered at<br>least equivalent, if not slightly stricter in some aspects, than<br>those set out in NIS2. Moreover, DORA envisages that FEs shall<br>submit an intermediate report to the CA (i) as soon as the sta-<br>tus of the original incident has changed significantly and (ii) as<br>soon as the handling of the major ICT-related incident has<br>changed based on new information available. In addition, the<br>RTS envisage a submission of the intermediate report when<br>the incident is resolved and business is back to normal. All<br>these three scenarios allow a submission of an intermediate<br>report before the 72-hour deadline; and<br>• the timelines for the submission of the final report of one<br>month after the submission of the intermediate report (inci-<br>dent notification under NIS2) were deemed identical to those<br>set out in NIS2.||
|Transitional<br>period for<br>implementing the<br>technical<br>standards|A few respondents were of the view that the application<br>date of 17 Jan 2025 is very challenging to the industry and<br>propose extending.|The ESAs understand the potential implementation challenge for<br>the industry. However, it should be noted that DORA has not<br>envisaged a transitional period for the implementation of the<br>incident reporting requirements and the related technical<br>standards. Accordingly, the ESAs do not have a mandate to<br>introduce such a transitionalprovision in the RTS/ITS.|No change.|

<!-- page 101 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|Alignment with<br>the Financial<br>Stability Board<br>work on Format<br>for Incident<br>Reporting<br>Exchange (FIRE)|A few respondents suggested the ESAs to take into<br>account the work carried out by the Financial Stability<br>Board on FIRE and to ensure alignment.|The ESAs are very supportive of alignment with international<br>initiatives, which will bring synergies and efficiencies for FEs<br>operating worldwide.  However, it should be noted that the FIRE<br>framework is not finalised yet and is not publicly available in<br>order for the ESAs to align with it.<br>Nevertheless, due to participation of some of the ESA CAs in the<br>discussions on the development of the FIRE framework, the ESAs<br>took into account some aspects and slightly amended particular<br>aspects of the reporting template in the Annex to the ITS (e.g.<br>retaining the collecting information on internal escalation, entity<br>internal severity assessment of the incident, lessons learnt, and<br>slightly adjusting the description and in relation to discovery of<br>the incident, description of the measures taken for the<br>permanent resolution of the incident, aligning the approach for<br>the data fields with ISO 8601).<br>In addition, the ESAs have amended the TS in line with the<br>feedback received duringthepublic consultation.|Minor amendments to<br>various fields in the Annex<br>to the template (Fields 2.2,<br>2.3, 2.4, 3.2, 3.3, 4.4, 4.5,<br>4.6, 4.14, in Annex II and<br>field 13 in Annex IV)|
|Secure reporting<br>channels|Several respondents were of the view that the RTS should<br>ensure confidentiality and security of reported data when<br>receiving incident reporting data. A few of them suggested<br>that access to the data, which includes sensitive data,<br>need to take place on a need-to-know basis and receiving<br>CAs to have professional secrecy obligations|The transmission of data on incidents through the use of secure<br>electronic channels is already addressed in Article 4(1) of the<br>draft ITS. It should also be noted that any shared information falls<br>under<br>general<br>professional<br>secrecy<br>requirements<br>and<br>confidential handling in accordance with Article 55 of DORA, as<br>well as the general professional secrecy requirements of CAs<br>based on their statutory mandate.<br>The ESAs duly take note of these concerns and are fully aware of<br>them and will take them into account for the incident reporting<br>process set out in Article 19 of DORA, including by ensuring<br>security and confidentiality of the transmitted data.|No change.|

<!-- page 102 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|Reclassification of<br>incidents from<br>major to non-<br>major|Several respondents suggested being able to re-classify<br>major incidents to non-major (in cases where FE arrive at<br>the view that the incident does not meet the classification<br>criteria as initially thought) at an early stage of the<br>reporting process.|The ESAs would like to clarify that in the cases where FEs<br>reclassify a major incident to non-major (which is expected to be<br>an exception), the only additional information to be provided<br>should be the reasons for reclassification.<br>To address the concerns expressed, the ESAs have removed the<br>fields on the reclassification of the incident from the final report<br>and introduced the following amendments to the template in<br>Annex II to the ITS to capture this information:<br>• introduced the respective option to indicate the reclassifica-<br>tion of an incident in field 1.1. ‘Type of report’<br>• amended the description and instructions of field 2.10 ‘Other<br>information’ to clarify that the information for the reclassifica-<br>tion of the incident is expected to be provided in that field.|Changes to data fields 1.1.<br>and 2.10 of Annex II.|
|Identification of<br>payment-related<br>incidents|Several respondents suggested introducing a field to<br>identify payment-related incidents.|The ESAs have amended the ITS by introducing a new type of<br>incident in field 3.23 of the template in Annex II by adding a type<br>of incident - ‘payment-related’. This will allow the identification<br>ofpayment-related incidents.|Change in field 3.23 of<br>Annex II to the ITS.|
|Significant<br>changes|Several respondents sought clarification on the term<br>significant changes and suggested that the ESAs should<br>introduce time limits for reporting of significant changes.|The ESAs would like to clarify that the term ‘significant change’ is<br>used in Article 19(4)(b) of DORA and is not covered by the<br>mandate conferred on the ESAs in Article 20. Accordingly, the<br>proposed clarification goes beyond the scope of the RTS, which<br>need to set-out the time limits and content for incident<br>reporting.|No change.|
|Solo vs<br>consolidated<br>reporting|Several respondents queried whether the incident<br>reporting should be carried out by the FEat individual<br>(solo) level or whether it can also be done at group level.<br>In addition, these respondents queried how should|The ESAs would like to clarify that in accordance with the<br>requirements of DORA (e.g. Article 19), the reporting of major<br>incidents is a responsibility of the FE at solo level. Nevertheless,<br>the ESAs have envisaged specific cases where FEs can report in<br>an aggregated wayat national level in accordance with DORA|Change to field 2.8 of<br>Annex II.|

<!-- page 103 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||intragroup service agreements be considered.  in this<br>context?<br>A few of these respondents also sought clarification on<br>how field 2.8 (Indication whether the incident originates<br>from a third-party provider or another FE) should be filled<br>in for intra-group service provider whose services are<br>affected.|(see point ‘aggregated reporting’ in the feedback on the<br>responses to question 6).<br>The ESAs amended field 2.8 to alphanumeric to provide for<br>flexibility on the reporting of different types of providers,<br>including intra-group service provider (who is a third-party<br>provider from the perspective of the FE). It will also allow<br>capturing the LEI code of said third-party provider.||
|Data fields: types<br>and character<br>limitations|Many respondents requested information on the size<br>limitation of the alphanumeric fields, with a few of them<br>suggesting introducing good practices examples.<br>Several respondents also suggested that some fields can<br>be populated by CAs.<br>Several respondents proposed to change all alphanumeric<br>fields with multiselect.<br>A few respondents proposed some data fields to be<br>optional/recommended.|The responses to the questions depend on the type of the<br>incident and its impact on the FE. Accordingly the ESAs have not<br>provided any examples of good reporting practices for each field.<br>With regard to the population of the fields, this falls within the<br>responsibility of the FE, not the CA. In addition, the requested<br>information cannot be known to the CA.<br>Regarding the proposal not to use alphanumeric fields, the ESAs<br>would like to clarify that choice and multiselect fields were used<br>to the greatest extent possible. The remaining alphanumeric<br>fields either require qualitative information or aim at providing<br>flexibility and reducing burden to FEs (in particular where a<br>multiselect may cover 20+ entries, such as functional areas<br>affected).<br>Finally, it should be noted that data fields in the RTS cannot be<br>optional, which is the reason why the ESAs have used mandatory<br>fields and ‘conditional’, with the latter depending on the type of<br>incident.|No change|
|Financial entities<br>subject to<br>incident<br>reporting|A few respondents queried whether FEs are obliged to<br>submit incident reports also in the case when an incident<br>occurs in subsidiaries outside the EU, i.e. outside<br>jurisdictions covered by Regulation (EU) 2022/2554.|The ESAs would like to clarify that according to Article 19 of<br>DORA, all FEs within the scope of DORA shall report major ICT-<br>related incidents to their CA. Accordingly, FEs shall report any<br>incident that affects the FEs within the EU, including cases where<br>the incident originates from a subsidiaryoutside the EU.|No change|

<!-- page 104 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|**Feedback on r**|**esponses to question 1 (reporting timelines)**|||
|Reporting<br>timelines|Many respondents were of the view that the reporting<br>timelines are too short and that they should be extended<br>or that the data fields requested significantly reduced. The<br>main argument presented is that FEs will be handling the<br>incident at the time of reporting and that some of the<br>information requested requires input from various<br>functions.<br>Some of the respondents also indicated that the proposed<br>timelines, in particular for the intermediate report, are<br>more stringent than any existing framework.<br>Finally, several respondents were of the view that the<br>reporting timelines should be aligned with NIS2 Directive.|The ESA agree with the concerns expressed by the respondents<br>to the public consultation and the arguments provided.<br>Accordingly, the ESAs have introduced changes to the RTS to<br>address these, by both extending the reporting timelines for the<br>intermediate and final reports, and by removing certain data<br>fields or moving them to subsequent reports.<br>On the latter point, the ESAs in particular streamlined the data<br>fields requested with the initial report to not pose burden on FEs<br>while they handle incidents.<br>With regard to the timelines and the interplay with NIS2, the<br>ESAs leveraged between several objectives of retaining a<br>harmonised approach for all FEs, retaining the effect of the<br>requirements to at least equivalent effect to NIS2 (in line with Art<br>4 of NIS2) and to reduce the required efforts by FEs while<br>handling an incident. Accordingly, the ESAs have amended only<br>the intermediate and final report within the boundaries set out<br>byNIS2.|See specific changes<br>covered in the entire<br>feedback table.|
|Proportionality<br>and sector<br>specificities|Several respondents were of the view that the RTS and ITS<br>do not fully incorporate the proportionality principle and<br>suggested introducing different timelines reflecting the<br>size and the overall risk profile of the FE, and the nature,<br>scale and complexity of its services, activities and<br>operations. Some of these respondents highlighted that<br>specificities and time-criticality of the services provided by<br>FEs need to be taken into account in relation to the<br>reporting timelines and requested the timelines to be<br>extended. In particular, these respondents indicated that<br>the timelines for the initial notification are too short,|With regard to proportionality and sector/entity-specificities, the<br>ESAs would like to clarify that:<br>• In line with the objectives of DORA and taking into account<br>that often incidents within a group or originating from a TPP<br>may affect different types of FEs, the ESAs have arrived at the<br>view that retaining a harmonised timelines for reporting major<br>incidents is preferrable and did not find compelling reasons<br>why different timelines should apply to different FEs;|Various changes applied in<br>the draft RTS and ITS|

<!-- page 105 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||especially for FEs in the insurance and pension sub-<br>sectors, as well as savings banks, asset managers,<br>investment firms and trade repositories. They indicated<br>that the reporting timelines for the intermediate report<br>should also be extended also be extended.|• Proportionality is embedded in the timelines set, which were<br>designed to address to a great extent the specificities of differ-<br>ent types of FEs leveraging between the need to allow suffi-<br>cient time for FEs to handle the incident, while at the same<br>time providing CAs with relevant information about the major<br>incident early enough.<br>• Proportionality is embedded in the approach for classification<br>of major ICT-related incidents set out in the RTS on criteria for<br>classification of major incidents under DORA.<br>Nevertheless, the ESAs agree with some of the points raised on<br>proportionality and, to ensure that the draft RTS and ITS are<br>proportionate, introduced the following amendments:<br>• The ESAs have reduced the number of reporting fields in the<br>reporting template, including by significantly streamlining the<br>requested information in the initial notification to not put bur-<br>den on entities while they will be handling the major incident.<br>• The ESAs have provided additional time for the reporting of<br>the intermediate report (with up to one day more) and the fi-<br>nal report (with close to 72 hours or more) due to the change<br>in the start of calculating the time from the previous submitted<br>notification/report, instead of the moment of classification of<br>the incident.<br>• The ESAs have narrowed down the scope of weekend report-<br>ing by focusing only on credit institutions, operators of trading<br>venues, central counterparties, other FEs within the scope of<br>NIS2 designated at national level and entities with significant<br>and systemic impact at national level (based on CAs’ judge-<br>ment),and byexcludingthe reportingof incidents havinga||

<!-- page 106 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|||cross-border impact or those affecting TPPs/FEs as a criterion<br>for requiring reporting over the weekend.<br>• The ESAs have clarified the possibility for a few FEs to report<br>major incidents in an aggregated way at national level, thus<br>reducing the reporting effort for entities serviced by a single<br>TPP or operating within a group.||
|Reporting over<br>the weekend /<br>bank holidays|Many respondents were of the view that FEs shall not<br>report major incidents over the weekend but only during<br>business hours.<br>In addition, several respondents indicated that the<br>intermediate and final report should be reported only<br>during business hours.<br>The rationale provided by the respondents was that<br>reporting 24/7 will have a negative impact on the FEs and<br>pose reporting burden by adding extra cost of maintaining<br>operational staff at no apparent added value.<br>Moreover, many respondents viewed the 1-hour deadline<br>for reporting the incident in the following working day as<br>inadequate and posing unnecessary burden. Most of them<br>suggested extending this deadline to 4 hours.<br>Finally, some respondents indicated that reporting over<br>the weekend should apply to significant and large<br>institutions only that have a systemic impact. They viewed<br>that many incidents have a cross-border impact and/or<br>affect another FE, thus posing the risk of very wide scope<br>of the reporting obligation over the weekend.|The ESAs agree with the arguments of the respondents and have<br>amended the RTS to address the issues raised, including ensuring<br>a more proportionate approach, namely by:<br>• Not requiring reporting of a final report over the weekend.<br>• Extending the exemption to initial notifications so that not all<br>FEs will be required to maintain a 24/7 incident reporting sup-<br>port function.<br>• Requiring the submission of an initial notification and interme-<br>diate report over the weekend only by significant or systemic<br>institutions at EU and national level, as well as critical or im-<br>portant entities under NIS2.<br>• Removing the reference to ‘from where the major incident has<br>an impact in another Member State or to another FE’ from Ar-<br>ticle 6(3) of the draft RTS since it increased the scope of week-<br>end reporting significantly.<br>• Increasing the time-limit for submission of an initial notifica-<br>tion, intermediate and final reports in the working day follow-<br>ing a weekend or a bank holiday from 1 hours after the start of<br>business hours to 12:00 of the working day.|Insert changes in Article 6,<br>paragraphs 4 and 5 of the<br>draft RTS.|

<!-- page 107 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|Initial notification|The majority of the respondents suggested extending the<br>time limits for submission of the initial notification. As<br>mentioned in the issue related to proportionality, some<br>respondents found the 4-hour reporting limit too short for<br>non-critical services and suggested aligning with NIS2<br>(24h), or aligning with GDPR (72 hours), or that the<br>reporting takes place in the next working day.<br>Several respondents expressed concerns with having two<br>separate deadlines.<br>As part of the rationale provided, respondents highlighted<br>that FEs will be handling the incident at the time of<br>reporting and that some of the information requested<br>requires input from various functions.<br>Finally, several respondents were of the view that<br>introducing a time limit for submitting a notification after<br>FEs become aware of the incident may lead to significant<br>overreporting since FEs will be forced to report the<br>incident. Some of them sought clarity on how to approach<br>the reporting of incident that becomes major after 24<br>hours from detection.|The ESAs are of the view that the timelines for classification of an<br>incident as major are appropriate since they provide the right<br>balance between the need of CAs to receive information to<br>address potential systemic issues and the need of FEs to focus<br>their resource to handle the incident.<br>The ESAs would like to highlight that the envisaged timelines of<br>submitting an initial notification within 4 hours from the<br>classification of the incident but no later than 24 hours from the<br>moment the FE has become aware of the incident provides<br>sufficient flexibility to FEs, especially smaller ones with less<br>complex business models and time criticality of the service, to<br>submit the notification within the 24-hour period if they require<br>more time to handle the incident.<br>Nevertheless, the ESAs also acknowledge the need for FEs to<br>prioritise the handling of the incident and not to face reporting<br>burden at these early stages of the incident and have, therefore,<br>reduced the number of reporting fields in the initial notification<br>from 17 to 10 with only 7 mandatory fields.<br>To reflect the difference in the time-criticality of the service, the<br>ESAs have retained the two separate time limits (from moment<br>of classification and from moment of becoming aware of the<br>incident) for submission of the initial notification.<br>Finally, regarding the time limit for submission of initial<br>notification after FEs become aware of the incident, the ESAs are<br>of the view that this should not lead to overreporting since FEs<br>will not be obliged to classify the incident as major if there is no<br>indication it is such. Nevertheless, to acknowledge that there<br>may be situations where an incident has not been classified as<br>major within the first 24 hours after FEs become aware of it,but|New proposed paragraph<br>(2) in Article 6:<br>‘_Where an incident that_<br>_has not been classified as_<br>_major within the 24 hours_<br>_is classified as major at a_<br>_later stage, the financial_<br>_entity shall submit the_<br>_initial notification within_<br>_the 4-hour timeline set out_<br>_in paragraph 1_.|

<!-- page 108 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|||becomes major afterwards, the ESAs have introduced a new<br>paragraph in Article 6.||
|Intermediate<br>report|A large number of respondents were of the view that the<br>proposed timelines of the intermediate report are too<br>short and that they will introduce reporting burden,<br>especially since they are more restrictive than any existing<br>reporting framework. Many of these respondents<br>suggested that the time limit for submitting the<br>intermediate report should start counting from the<br>submission of an initial notification and not from the<br>moment of classification of the incident. The majority have<br>suggested that 3 working days from the submission of the<br>initial notification should work well. Several respondents<br>(mainly from insurance and pension sub-sector) suggested<br>even longer timelines.<br>A few highlighted as a rationale for the extension of the<br>timelines that the large number of data fields, the need to<br>coordinate between several functions and potential<br>dependency on third-party providers introduce challenge<br>to meet the reporting deadline.<br>In addition, some respondents indicated that it is<br>impossible that FEs prepare an intermediate report<br>immediately after the recovery of the activities and<br>suggested that the ESAs introduce a specific time-limit<br>(e.g. 4 hours)for the submission of the report.|The ESAs agree with the rationale provided and have amended<br>Article 6(1)(b) of the draft RTS by referring to 72 hours from the<br>submission of the initial notification and clarifying that in any<br>case FEs shall submit the intermediate report without undue<br>delay after the regular activities have been recovered.<br>This should provide additional time for FEs to collect the<br>requested information and to prepare the report without posing<br>burden to them while handling the incident.|Change in Article 6.1.b. of<br>the draft RTS|
|Final report|A large number of respondents were of the view that the<br>timelines for submitting a final report should be one<br>month after the submission of the intermediate report<br>(rather than the moment of classification). They also<br>indicate that submitting the final report a day after the|The ESAs agree with the concerns expressed and the rationale<br>provided by the respondents and have amended Article 6(1)(c)<br>by requiring the submission of the final report within 1 month<br>from the submission of the latest intermediate report and have<br>deleted the reference to ‘permanent’ resolution of the incident<br>to clarifythat the aim is not covering problem management.|Change in Article 6(1)(c) of<br>the draft RTS.<br>Article 4(3) of the draft ITS<br>was moved to Article 6(3)<br>of the draft RTS.|

<!-- page 109 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||permanent resolution is unrealistic due to the high<br>number of data fields to be provided.<br>Additional rationale provided by these respondents<br>include that the permanent resolution of the incident<br>takes normally longer than one month after classification<br>of an incident, that there are procedural steps for<br>preparing the report and<br>coordinating<br>internally<br>(especially for large entities), dependencies on third-party<br>providers and the time required for carrying out the root-<br>cause analysis.<br>The proposed timelines for submitting the final report<br>ranged from a few days up to 3 months after the last<br>intermediate report.<br>Some respondents also indicated that clarification is<br>needed on the distinction between resolution and<br>permanent resolution of the incident and which one is<br>intended. Relatedly, a few respondents queried whether<br>the final report should be updated in case the permanent<br>resolution takes longer than 1 month. In addition a few<br>respondents suggested longer timelines since the root<br>cause analysis can at times also take longer than one<br>month.<br>A few respondents suggested moving Article 4(3) of the<br>draft ITS in relation to informing CAs about delays in<br>submission of the notifications/reports to Article 6 of the<br>RTS.|The ESAs have also moved Article 4(3) of the ITS in relation to<br>informing<br>CAs<br>about<br>delays<br>in<br>submission<br>of<br>the<br>notifications/reports to Article 6 of the RTS as suggested by the<br>few respondents for consistency purposes.|‘Where financial entities<br>are unable to submit the<br>initial notification,<br>intermediate report or<br>final report within the<br>timelines as set out in<br>paragraph 1, financial<br>entities shall in-form the<br>competent authority<br>without undue delay, but<br>no later than the<br>respective time limit for<br>submission of the<br>notification/report, and<br>shall explain the reasons<br>for the delay.|
|Business hours /<br>Time zones|Several respondents requested clarification on the<br>applicable time zone for reporting of the incident.|The ESAs would like to clarify that since FEs are required to<br>notify/report to the CA in the home Member State, it should be<br>noted that the time zone is the one of that Member State.<br>No changes are required in the RTS and ITS to reflect that.|No change.|

<!-- page 110 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|Detection of the<br>incident|Several respondents requested a clarification of the term<br>detection. Some of these, highlighted that there should be<br>a distinction between incidents ‘detected’ by the FE and<br>incidents reported to the FE by a TPP.<br>Several respondents suggested referring to the moment<br>the FE has become aware of the incident instead of the<br>moment of detection.<br>Some respondents also suggested clarifying who should<br>carry out the classification of the incident in case it is<br>detected by a third-party provider.|The ESA agree with the rationale presented in relation to the<br>starting point of calculation of the timeline for submission of the<br>intermediate report and have amended Article 6(1)(a) of the<br>draft RTS by referring to the ‘moment the FE has become aware<br>of the incident’ instead of the ‘time of detection of the incident’.<br>With regard to the classification of the incident, while DORA is<br>clear that the FE is responsible for the classification, the ESAs<br>have amended article 6(1)(a) to bring about greater clarity that it<br>is within the responsibility of the FE.|Proposal to change article<br>6.1.a by referring to the<br>‘moment the financial<br>entity has become aware<br>of the incident’<br>'the initial report shall be<br>submitted as early as<br>possible within 4 hours<br>from the moment the<br>financial entity classifies<br>the incident as major, but<br>no later than 24 hours<br>from the moment the<br>financial entity has<br>become aware of the<br>incident.’|
|**Feedback on re**|**sponses toquestion 2(initial notification)**|||
|Streamlining,<br>simplifying and<br>clarifying the<br>initial notification|Many respondents were of the view that the initial<br>notification should not include much detail since FEs will<br>be handling the incident at that time and should not face<br>reporting burden.<br>Several respondents suggested moving the initial<br>reference code provided by the FE to the initial notification<br>in Annex II to the ITS in order to be consistent with the RTS.<br>Several respondents suggested to allow the FEs to provide<br>the contact details related to a function (e.g.<br>function/group mailbox) instead of specific persons. A few<br>others suggested to remove these fields or make them|To address the concerns expressed on the level of detail, the ESAs<br>have deleted some data fields (e.g. description of the business<br>continuation plan), moved certain fields to subsequent reports<br>(e.g. recurring incidents) or merged fields (e.g. impact on TPPs or<br>other FEs included in the general description of the incident).<br>On the business continuity plan, the ESAs viewed that where such<br>a plan is activated, the CAs may request it from the supervised<br>entity, if needed.<br>The ESAs have moved the incident reference code provided by<br>the FE to the initial notification (part of Annex II to the ITS) to<br>ensure consistencywith the RTS.|The ESAs have moved data<br>fields<br>on<br>recurring<br>incidents<br>to<br>the<br>final<br>report.<br>The ESAs have deleted the<br>data fields on impact of the<br>incident on TPP and FEs<br>and included them in the<br>field on description of the<br>incident.|

<!-- page 111 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||optional as the NCAs are supposed to already have this<br>type of information.<br>A<br>few<br>respondents<br>suggested<br>using<br>alternative<br>identification codes (e.g. tax ID) instead of LEIs.<br>A few respondents suggested adding an option<br>‘Monitoring systems’ in the field discovery of the incident.<br>Several respondents also suggested aligning the field with<br>the ECB and PSD2 terminology. Relatedly, some<br>respondents suggested removing the field from the initial<br>notification as the information may not be known or be<br>accurate at the time of reporting.<br>Many respondents suggested that the field on ‘origination<br>of the incident’ should be either removed, made optional,<br>or included only in the intermediate or final report as this<br>information might not be known or sufficiently accurate at<br>the time of the initial report.<br>Many respondents suggested deleting the field related to<br>information about the activation of the business<br>continuity plan. Some of the respondents were of the view<br>that the information may not be available during the time<br>of submission of the initial notification, while others<br>questioned the relevance of a full description of the<br>information about the business continuity plans and<br>suggested providing a high-level summary.|Regarding the contact details, the ESAs, in line with the<br>suggestion by the respondents, included a functional team<br>contact details in the contact details of the second contact<br>person. However, the ESAs viewed it crucial to retain a specific<br>person responsible as a primary contact person.<br>The ESAs would like to highlight that LEIs allow for unequivocal<br>identification of FEs However, to ensure consistency with the<br>Implementing Regulation based on the DORA ITS on the register<br>of information, the ESAs have amended the RTS and ITS by<br>allowing TPPs reporting for FEs to provide an LEI code or any<br>other identification code specified in the implementing technical<br>standard specifying Art. 28(9) from Regulation (EU) 2022/2554.<br>The ESAs have included an option ‘monitoring systems’, ‘external<br>audit’ and ‘Authority/agency/law enforcement body’ in the field<br>discovery of the incident, to address the proposals from the<br>respondents.<br>The ESAs do not find sufficient rationale for removing the field on<br>‘discovery of the incident’ since this information should be<br>known to the FEs.<br>Regarding the field ‘origination of the incident’ the ESAs agree<br>that the field can be made conditional since it will depend on the<br>type of the incident. In addition, to provide more flexibility to FEs<br>in providing information to the CAs, the ESAs have converted the<br>field to alphanumeric.|The ESAs have deleted the<br>field on description of the<br>business continuity plan.<br>Data field on incident<br>reference code provided<br>by the financial entity<br>moved<br>to<br>the<br>initial<br>notification, part of Annex<br>II to the ITS.<br>Additional<br>identification<br>code added for the fields<br>related to TPPs reporting<br>for FEs.<br>Contact<br>details<br>of<br>a<br>functional team added in<br>the fields related to the<br>second contact person.<br>Three additional options<br>added<br>in<br>Field<br>2.7<br>Discovery of the incident.<br>Change of the field 2.8. to<br>conditional<br>and<br>alphanumeric.|
|Information on<br>impacted TPP and<br>FEs|The majority of the respondents suggested that the fields<br>on impact on TPP and/or FEs should be either removed,<br>made optional, or included only in the intermediate or<br>final report as this information will likelynot be known at|To address the concerns expressed by the respondents, the ESAs<br>have included all information relevant to affected TPPs and<br>affected FEs in the description of the incident and have indicated<br>that this information is to beprovided where known or|The specific data fields<br>related to the impact on<br>third-party providers and<br>other<br>financial<br>entities|

<!-- page 112 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||the time of the initial notification, as the FEs primarily<br>focus on resolving the incident internally or are relying on<br>the third-party provider to get the information. Some of<br>these respondents proposed specific changes to the data<br>format of the data fields, including a suggestion to<br>combine them.<br>A few respondents highlighted that, in practice, it will be<br>impossible or too time-consuming for FEs to know with<br>certainty, or to list, all affected third-party providers<br>within the timeframe for the initial report. Therefore, they<br>suggested to add “known affected third-party providers”<br>in the field names and to amend the description and the<br>instruction accordingly.|reasonably expected. This includes deleting data fields related to<br>the Impact or potential impact on other FEs and/or TPPs and<br>Description of how the incident affects or could affect other<br>FEs/TPPs.<br>Data fields 1.16 and 1.17 from the Consultation paper were<br>deleted from the reporting template.<br>The following text was included in the instruction of the data field<br>2.4 ‘Description of the incident’:<br>FEs, shall include, where known or reasonably expected, whether<br>the incident impacts third-party providers or other FEs, the type<br>of provider or FE, their name and identification codes.|have been removed and<br>covered in data field 2.4<br>‘Description<br>of<br>the<br>incident’.|
|Recurring<br>incidents|Almost half of the respondents suggested that the fields<br>related to recurring incidents should be either removed,<br>made optional, or included only in the intermediate or<br>final report. The main reason put forward is that the root<br>cause analysis is generally finalised at a later stage and,<br>therefore, the information will not be available at the time<br>of the initial notification. Others argued that this<br>requirement will lead to a burdensome classification and<br>compilation of all the minor ICT-related incidents to detect<br>when the thresholds for reporting are reached. Finally,<br>some respondents viewed these fields disproportionate to<br>be submitted with the initial notification.<br>Some of these respondents proposed specific changes to<br>the type of data fields (multiple choice) or to be reported<br>via a separate template.<br>In addition, some clarification was sought on when an<br>incident should be considered as a recurring incident,<br>whatperiod should be taken into account and what is a|To address the concerns expressed by the respondents, the ESAs<br>have moved the information requested for recurring incidents to<br>the final report.<br>Regarding the clarifications sought, it should be noted that the<br>reporting of recurring incidents covers non-major incidents that<br>together are considered as one major incidents. Due to the<br>nature of the incidents and the requirement to assess whether<br>the incidents have the same apparent root cause, the ESAs<br>expect that the FEs would normally become aware of such as part<br>of their root cause analysis incidents. It should be noted that a<br>final report should be submitted directly for such incidents,<br>comprising all the information requested in the initial notification<br>and intermediate report.<br>The additional clarification sought on how to classify a recurring<br>incident and the assessment period have been set out in the<br>Commission Delegated Regulation specifying Article 18(3) of<br>Regulation (EU) 2022/2554. In particular, the non-major<br>incidents should have occurred at least twice within 6 months,|The data fields related to<br>recurring incidents have<br>been moved to the Final<br>report.<br>Minor changes introduced<br>to clarify the nature of the<br>recurring incidents.|

<!-- page 113 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||recurring incident. Additional clarification was sought on<br>when and how recurring incidents should be reported.|have the same apparent root cause, and collectively qualify as a<br>major incident.||
|**Feedback on re**|**sponses toquestion 3(intermediate report)**|||
|Proportionality<br>and level of detail|Many respondents commented on the level of detail of the<br>intermediate report and proposed to decrease the<br>number of fields or the prescriptiveness of some of the<br>fields.<br>Some of the respondents proposed to take a more<br>proportionate approach by excluding certain data fields<br>(e.g. impact in other Member States and description of the<br>impact) from the scope of reporting for specific FEs, IORPs<br>in particular.<br>Some of the respondents suggested deleting the fields<br>related to information to CSIRTS since they will not be<br>useful for CAs.<br>Some respondents have also indicated that particular data<br>fields may not be available within 72 hours after<br>classification of the incident (e.g. data and time when<br>regular activities have been recovered, affected business<br>areas and processes, infrastructure affected).<br>A few respondents suggested introducing a flag in the<br>intermediate report when services have been restored.<br>Several respondents suggested that the fields related to<br>communication to clients should be deleted. The main<br>rationale provided relates to the confidentiality of some of<br>the information, especially since parts may need to be<br>anonymised. It was alsoquestioned the use of this|As a general remark, the ESAs have tried to streamline and<br>simplify the template by removing or combining data fields, or<br>moving them to the final report.<br>Regarding the point on proportionality, the ESAs would like to<br>highlight that proportionality does not only focus on not applying<br>requirements but also encompasses application of the<br>requirements in a proportionate way. Accordingly, this should be<br>taken into account when submitting incident reports.<br>It should also be noted that if certain data fields are not<br>applicable to specific FEs, they should not report on them (e.g.<br>the fields on impact in other Member States and description of<br>the impact).<br>In addition, the ESAs assessed the relevance of fields for all FEs<br>and decided to narrow down the scope of particular fields that<br>may not apply to all FEs. In particular, the ESAs have clarified that<br>field 3.35 ‘indicators of compromise’ applies to FEs within the<br>scope of NIS2 only and 4.9 on information relevant for resolution<br>authorities applies to entities referred to in Directive<br>2014/59/EU.<br>Regarding the information to CSIRTS, the ESAs agree with the<br>respondents and have deleted the field. Moreover, the<br>information can also be covered in field 3.31 Reporting to other<br>authorities.|The ESAs have deleted the<br>fields<br>related<br>to<br>the<br>information to CSIRTS and<br>the<br>information<br>about<br>communication to clients.<br>The ESAs have changed the<br>field on whether FEs have<br>communicated to clients<br>with a field on the ‘Impact<br>on the financial interest of<br>clients’.<br>Field<br>on<br>vulnerabilities<br>exploited<br>has<br>been<br>deleted.<br>Scope of the field on<br>indicators of compromise<br>narrowed down to FEs<br>within the scope of NIS2.|

<!-- page 114 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||information. A few respondents suggested moving it to<br>the final report and a few others that the field should be<br>clarified.<br>Some respondents viewed the fields related to the<br>infrastructure components affected as too detailed and<br>proposed moving it to the final report.<br>Several respondents suggested that the fields related to<br>indicators of compromise and vulnerabilities exploited<br>should be deleted since they contain sensitive and<br>confidential information. The respondents also expressed<br>concerns on sharing this information. Some respondents<br>suggested that the field could be moved to the final report.|In relation to the availability of the information requested, the<br>ESAs are of the view that it should be feasible for FEs to provide<br>it, especially taking into account that the timeline for submission<br>of intermediate report was extended with up to 24 hours by<br>requiring the submission of the intermediate report 72 from the<br>submission of the initial notification or when regular activities<br>have been restored. Moreover, it should be noted that the<br>information provided can be an estimate if no actual and final<br>data is available.<br>On the indication when services have been restored, the ESAs are<br>of the view that the submission of the intermediate report and<br>filling in field 3.3 ‘Date and time when services, activities and/or<br>operations have been restored’ already address this point.<br>Accordingly, no change in the RTS and ITS is needed.<br>In relation to communication to clients, the ESAs agree with the<br>arguments presented and have deleted the fields and introduced<br>a new one focusing on the impact on the financial interest of<br>clients to be better aligned with Article 19(3) of DORA, which<br>anyway requires FEs to inform impacted clients about the<br>incident.<br>On the information about specific infrastructure components<br>being affected, the ESAs are of the view that the information is<br>likely to be available before the final report. Even at an early<br>stage of incident handling, the FE may be able to identify the<br>affected<br>infrastructure<br>components<br>supporting<br>business<br>processes when analysing the impact of the incident on its<br>business.<br>The level of granularity of the data in this data field serves to<br>provide CAs with the information necessary to assess the nature<br>of the incident and its impact and consequences on FE. This type||

<!-- page 115 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|||of information may also be relevant from NIS2 perspective.<br>Accordingly, no change has been introduced.<br>Regarding the field on vulnerabilities exploited, the ESAs agree<br>with the concerns expressed and have deleted the field.<br>On the indicators of compromise, this information cannot be<br>deleted since DORA is lex specialis to NIS2 and NIS2 requires it at<br>the intermediate report stage. However, the ESAs narrowed<br>down the scope of the data field by making it applicable to FEs<br>within the scope of NIS2 only.||
|Classification<br>criteria|Many<br>respondents<br>provided<br>comments<br>on<br>the<br>information requested for the classification criteria.<br>Some of these respondents proposed that information<br>about the classification criteria is simplified by requesting<br>only a yes/no answer on whether the respective<br>thresholds have been met or that information is provided<br>in the final report. A few of these proposed changes in the<br>catalogue of options provided in some of the criteria.<br>Several respondents were of the view that the information<br>on some criteria (e.g. reputational impact, clients affected)<br>may not be available within 72 hours. Relatedly, some<br>respondents suggested that the fields are made optional<br>in case information is not available or difficult to calculate<br>(e.g. impact on clients/transactions).<br>Several respondents proposed that all data fields related<br>to<br>the<br>classification<br>criterion<br>clients/financial<br>counterparts/transactions affected should allow for<br>provision of estimates.<br>A few respondents proposed to add the following text to<br>the instruction of the field related to value of the|The ESAs would like to highlight that the information about the<br>classification criteria is key for assessing the impact of the<br>incident by CAs and whether other FEs may be impacted.<br>In relation to the remarks on the difficult to provide information<br>about certain criteria, the ESAs would like to clarify that FEs can<br>provide estimates in case the actual numbers are not available.<br>Accordingly, to increase data precision and to address the related<br>specific proposal from a few respondents, the ESAs have<br>amended field 3.12 to indicate whether the figures are actual,<br>estimates or whether there is no impact. The ESAs have also<br>amended field 3.11 on the value of the transactions affected to<br>envisage the provision of estimates.<br>Regarding the change in the catalogue of information for the<br>classification criteria, the ESAs would like to highlight that these<br>are aligned with the RTS on criteria for classification of major ICT-<br>related incidents and are not subject to change. The RTS and ITS<br>on incident reporting merely replicate these classification<br>criteria.<br>Regarding the impact in other Member States, which information<br>is crucial to understanding if additional CAs need to be informed<br>of the incident under the forwardingset out in DORA article 19(7)|Change to field 3.12 to<br>indicate<br>whether<br>the<br>figures for clients, financial<br>counterparts<br>and<br>transactions affected are<br>actual,<br>estimates<br>or<br>whether<br>there<br>is<br>no<br>impact.<br>Change to field 3.11 to<br>allow for the provision of<br>estimates in relation to<br>value<br>of<br>transactions<br>affected.<br>The ESAs have deleted the<br>field ‘comments to the<br>classification criteria’ from<br>the template in Annex II to<br>the ITS.|

<!-- page 116 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||transactions affected: ‘Where the actual value of<br>transactions impacted cannot be determined, the FE shall<br>use estimates’.<br>Several respondents indicated that FEs will not be able to<br>determine how an incident has affected a third-party<br>within another member state. They proposed that the<br>impact in other Member States is removed or that a<br>clarification ‘if known’ is included in the instructions.<br>Some respondents did not see value added in the field<br>‘comments to the classification criteria’.<br>Some respondents highlighted a few typos and<br>suggestions to align with the RTS on criteria for<br>classification of major incidents under DORA.|the ESAs have arrived at the view that no change is needed. It<br>should be noted that the fields are conditional since they depend<br>on whether there has been an impact in two or more Member<br>States. In addition, regarding the concern that impact on other<br>FEs or TPPs may not be known, the descriptive fields provides<br>sufficient flexibility to FEs to highlight this.<br>On the data field ‘comments to the classification criteria’, the<br>ESAs agree that the field will not add much to the descriptive<br>information requested for each classification criterion and have<br>removed it from the template.<br>The ESAs would also like to highlight that the classification<br>criteria have been amended to align with the changes made to<br>the Commission Delegated Regulation specifying Article 18(3) of<br>Regulation(EU)2022/2554||
|Types of<br>incidents, threats<br>and techniques|Some respondents suggested that the data fields on types<br>of incidents is more relevant for the final report, as the<br>type of incident may not be fully available/known during<br>the intermediate reporting phase. A few of the<br>respondents suggested deleting the field altogether.<br>Some respondents also highlighted the overlap between<br>the type of incident ‘cybersecurity’ and the same field<br>covered as a malicious action in the final report template<br>as a type of root cause.<br>Some respondents were of the view that additional<br>clarification is needed to distinguish between different<br>incident types in data field 3.26, as they are often<br>interconnected. They highlighted that a “process failure”<br>could lead to a “cybersecurity” incident, and “external<br>events” can cause both “cybersecurity” and “system<br>failures”. Additionally,it was highlighted that the term|The ESAs do not find compelling reasons to remove the fields on<br>type of incidents and threats and techniques used. This fields will<br>provide useful information to supervisors and allow ESAs to<br>deliver on their mandate under Article 20(2) of DORA to develop<br>a report covering the number of major ICT-related incidents,<br>their nature and their impact on the operations of FEs or clients,<br>remedial actions taken and costs incurred.<br>The ESAs are also of the view that the timelines for reporting an<br>intermediate report would allow sufficient time for FE to provide<br>that information. It should also be noted that, in line with the RTS<br>and ITS, the information provided can be updated with the final<br>report in case of inaccuracies.<br>With regard to the interdependence and partial overlap of the<br>types of incidents and the types of root causes, it should be noted<br>that it is not possible to delimit them precisely because of the<br>varietyof events that maylead to occurrence of the incident. For|Change in data field 3.23<br>on types of incidents, by<br>amending<br>the<br>type<br>‘cybersecurity’<br>to<br>‘cybersecurity-related’.<br>The field other types of<br>incidents and threats and<br>techniques used split into<br>two fields.|

<!-- page 117 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||"cybersecurity" in this context is misused. A more<br>appropriate term would be "cyber breach" as it better<br>aligns with the intended meaning of protecting against<br>cyber-attacks.<br>With regard to the threats and techniques used, some<br>respondents highlighted that detailed information on<br>threats and techniques used, as well as other types of<br>incidents and techniques, may not be available at the<br>intermediate stage and should be moved to the final<br>report.<br>Other respondents proposed to align the threats and<br>techniques with other known frameworks, such as MITRE<br>ATT&CK for better clarity.|this reason, this data field has a multiple-choice character. There<br>is also the possibility of ticking the 'other' option, which allows<br>FEs to indicate other options and provide an explanation about<br>the potential other type of the incident.<br>In order to clarify what the ESAs understand by the term<br>"cybersecurity" within the data field on type of incident, it should<br>be noted that DORA only refers to cybersecurity in its recitals.<br>Accordingly, the term should be understood within the meaning<br>of the definition in Regulation (EU) 2019/881 of the European<br>Parliament and of the Council of 17 April 2019 on ENISA (the<br>European Union Agency for Cybersecurity), in particular<br>‘activities necessary to protect network and information<br>systems, the users of such systems, and other persons affected<br>by cyber threats’. Accordingly, the ESAs have changed the type<br>of incidents to ‘cybersecurity-related’, which would include, inter<br>alia, the term "cyber breach" (although DORA uses the term<br>"cyber-attack" in this context).<br>The ESAs do not consider that further clarification of the other<br>terms from the data field ‘type of incident’ is needed. The terms<br>of 'process failure', 'system failure' and 'external event' are<br>general and broad, and the possibility to tick more than one and<br>provide additional context is sufficient.<br>With regard to the proposal to align the template with the MITRE<br>ATT&CK framework, the ESAs would like to highlight that key<br>attributes from the MITRE ATT&CK framework have already been<br>reflected in the template. The ESAs, for proportionality reasons,<br>do not find merit in fully aligning with said framework, to avoid<br>posing burden on smaller entities.<br>Finally, to ensure clarity for the industry and better quality data,<br>the ESAs have split the field on other types of incidents and other<br>threats and techniques used into two..||

<!-- page 118 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|Clarifications of<br>data fields|Some<br>respondents<br>suggested<br>introducing<br>various<br>clarifications to the data fields.<br>One group of respondents suggested clarifying how the<br>incident reference number provided by the CA will be<br>communicated to the FE.<br>A few respondents suggested that the field data and time<br>of occurrence of recurring incidents should be conditional.<br>A few respondents sough clarity on the fields related to<br>reporting to other authorities and highlighted that the<br>template does not cover authorities outside of the EU. In<br>addition, it was highlighted that communication with<br>authorities can be confidential.<br>A few respondents sought clarification on what is meant<br>by ‘temporary actions’ and whether the relevant field<br>would include manual workarounds for business or<br>temporary IT/security fixes.|In relation to the incident reference number, the ESAs are of the<br>view that CAs have discretion on how to assign it and provide it<br>to the FE. That is the reason why the field is optional since not all<br>CAs have the practice to appoint such numbers.<br>On the field ‘data and time of occurrence of recurring incidents’,<br>the ESAs agree it would not apply to all incidents and have<br>amended the field as ‘conditional’ and not ‘mandatory’. In<br>addition, as indicated in other points, the field was moved to the<br>Final report.<br>On the communication with authorities, it should be noted that<br>the information is relevant for CAs to assess the actions that need<br>to be taken and whether and, if so, what information should be<br>shared. No changed have been introduced to the RTS.<br>In relation to the request for more detail around ‘temporary<br>actions’, the ESAs are of the view that the instructions provided<br>are sufficient for the reporting purposes. It should be noted that<br>the include 'manual workarounds for business or temporary<br>IT/security fixes’.|Change the nature of the<br>field ‘data and time of<br>occurrence of recurring<br>incidents’ from mandatory<br>to conditional.|
|**Feedback on re**|**sponses toquestion 4(final report)**|||
|Root cause|Some respondents questioned whether root cause<br>analysis should be covered within the incident reporting<br>framework.<br>Some of these respondents also indicated that the term<br>‘cybersecurity’ has been interchangeably across different<br>reporting fields (e.g. type of incidents, techniques used<br>and root cause) and requested clarification on its use to<br>avoid misunderstandings.|The ESAs would like to highlight that reporting information about<br>the root cause is of paramount importance to supervisors to<br>ensure effective incident management. In addition, DORA itself<br>envisages the submission of the information by linking in Article<br>19(4)(c) the completion of the root cause analysis to the<br>submission of the final report.<br>Regarding the reference to ‘cybersecurity’, the ESAs agree with<br>the comment and have removed the reference to cybersecurity<br>from the root cause(fields 4.1 of Annex II to the ITS),to avoid|Clarification about the<br>root cause of recurring<br>incidents has been<br>introduced in the<br>instructions to field 4.1.<br>The reference to<br>‘cybersecurity’ as a type of<br>root cause has been<br>deleted.|

<!-- page 119 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||Some respondents also expressed concerns about the<br>potential security risks associated with the detailed<br>disclosure of descriptive information about the root cause<br>in field 4.3 (as well as the fields related to the description<br>of the actions take and the assessment of their<br>effectiveness), which may require security controls while<br>sharing of information and adjustment of the reporting<br>timelines.<br>Finally, in relation to the root cause of recurring non-major<br>incidents that together would qualify as one major<br>incidents, several respondents expressed concerns that<br>there is no detailed specification for identifying the root<br>cause of these recurring incidents.|misalignment between incident type and cause. In addition, the<br>ESAs have changed the type of incident ‘cybersecurity’ to<br>cybersecurity-related’ in the respective field of the intermediate<br>report.<br>On the comment related to security concerns for sharing<br>information, please refer to the relevant row in the General<br>feedback part of this Feedback table.<br>Finally, in relation to the root cause of recurring incidents, the<br>ESAs would like to clarify that the assessment should be<br>performed against a specific apparent root cause of the incident<br>and not against the broad category level. The ESAs cannot specify<br>it further since the same apparent (and specific) root cause<br>depends on the incident.||
|Streamlining,<br>simplifying and<br>clarifying the final<br>report|Many respondents suggested specific changes to the<br>template of the final report, including deleting and<br>clarifying specific fields.<br>Several respondents indicated that they are not<br>comfortable providing information, or hypothesising,<br>about their inability to comply with legal requirements.<br>Some of them also highlighted that providing this<br>information would require involvement of the compliance<br>team. Accordingly, they propose removing the field.<br>Several other respondents sought clarify and asked for<br>examples.<br>Several respondents indicate that, with regards to the<br>information about breach of contractual arrangements/<br>service level agreements (SLAs), it is unclear regarding<br>how the information in the data field will be used by CAs<br>and how the information correlates to the incident and its<br>impact.  In addition,theyare of the view that contractual|The ESAs understand the concerns raised by the respondents on<br>inability to comply with legal requirements and breach of SLAs,<br>and agree with most of the rationale presented. Accordingly, the<br>ESAs have decided to remove these fields.<br>Regarding the provisions of estimates in the final report, the ESAs<br>disagree. In line with the legal mandate, the final report shall<br>include values that are final amounts (at the time of reporting).<br>The ESAs agree with the proposal to split the data and time when<br>the root cause was addressed from the data and time the<br>incident was resolved.<br>Regarding the field 4.9 from the template of the final report on<br>‘Information relevant for resolution authorities’, the ESAs agree<br>with the respondents and have amended the field by focusing the<br>scope of reporting to the FEs referred to in BRRD and have made<br>the field conditional (if applicable). In addition, following a<br>proposal by the Single Resolution Board, the ESAs have added a|The ESAs have removed<br>the data fields on inability<br>to comply with legal<br>requirements and breach<br>of SLAs from the final<br>reporting template (In<br>Annex II to the draft ITS).<br>The ESAs have separated<br>one data field by splitting<br>data and time when the<br>root cause was addressed<br>and the data and time<br>when the incident was<br>resolved.<br>The ESAs have made the<br>field information relevant<br>for resolution authorities|

<!-- page 120 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||arrangements and SLAs are confidential and include client<br>information that a FE will be uncomfortable in disclosing.<br>This could place legal risk on the FE if costs were able to be<br>linked directly to a client. Accordingly, these stakeholders<br>proposed removing the data field.<br>Some respondents suggest having the possibility to<br>provide estimates of the financial information in the final<br>report, the same as for the initial and intermediate<br>reports.<br>Several respondents indicated that the date and time<br>when the incident was resolved should be distinguished<br>from the date and time when the root cause is addressed.<br>They recommend this data field is split into two data fields.<br>Several respondents indicated that the incidents that<br>would require the need to contact the Resolution<br>Authority are rare. In addition, a few of them highlighted<br>that some FEs are exempted from the requirements of<br>Directive 2014/59/EU establishing a framework for the<br>recovery and resolution of credit institutions and<br>investment firms (BRRD). Accordingly, these respondents<br>recommended the field to be made conditional (if<br>applicable).<br>Some respondents indicated that the description of<br>measures and actions taken for the permanent resolution<br>of the incidents should usually be covered in the problem<br>management process and are also part of the long-term<br>action plan, and not the incident resolution. In their view,<br>it would in practice include change, which can be a long-<br>tailed process and is part of other level 1 obligations under<br>DORA that do not require reporting. Theysuggest limiting|complementary conditional field on the assessment of risk to<br>critical functions for resolution purposes, which should serve to<br>identify incidents that are relevant to resolution authorities.<br>Regarding the field on resolution of the incident, in line with the<br>description of the data field, it requires what are the measures<br>the FE put in place to permanently resolve the incident and to<br>prevent that incident from happening again in the future. With<br>the use of the term “permanent”, the ESAs aim to differentiate<br>these “permanent” measures from the “temporary” measures<br>that are usually linked to work-around and fall-back procedures<br>as well BCP activation. The ESAs consider that after 1 month from<br>the incident, the FE have sufficient information to indicate what<br>are the measures that can permanently solve the incident, this<br>does not mean that these measures have to necessary be<br>implemented at the time of the reporting of the final report. In<br>addition, the ESAs would like to underline that where FEs identify<br>additional actions that can be implemented after having sent the<br>final report, there is no need to provide such information through<br>an incident report.  For clarity the ESAs have amended the field<br>name to incident resolution summary and included the lessons<br>learnt.<br>The ESAs also agreed with the arguments provided for removing<br>the field on the assessment of the effectiveness of the measures<br>taken and have removed it from the template.|conditional and have<br>narrowed down the scope<br>of reporting FEs.<br>The ESAs have added a<br>field on the assessment of<br>risk to critical functions for<br>resolution purposes.<br>The ESAs have merged the<br>fields on actions taken to<br>resolve the incident and<br>lessons learnt under the<br>field ‘incident resolution<br>overview’.<br>The ESAs have removed<br>the data field<br>‘effectiveness of the<br>measures taken’.|

<!-- page 121 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||to the measures and actions taken to restore business<br>service and identify root cause.<br>Several respondents expressed concerns on the reporting<br>of the assessment of the effectiveness of the measures<br>taken. In their view, this information is subjective, may<br>expose confidential information and is sensitive to report.<br>Accordingly, they proposed removing the field.|||
|Information on<br>costs and losses<br>**Feedback on re**|Many respondents expressed concerns on the provision of<br>detailed breakdown on the costs and losses from the<br>incident. These respondents stressed on the reporting<br>burden posed to FEs and on the unclear use of the detailed<br>information by CAs, they suggested providing the total<br>number of costs and losses or streamlining the fields<br>significantly.<br>Several respondents indicated that the costs and losses<br>figures cannot be provided within 1 month following the<br>detection of the incident.<br>Several respondents suggested changing the type of fields<br>from mandatory, to conditional.<br>**sponses toquestion 5(significant cyber threats)**|The ESAs agree with the respondents and taking into account<br>that individual information about the costs and losses can be<br>requested by CAs in the course of their supervisory engagement<br>with FEs, if needed, the ESAs have decided not requiring detailed<br>breakdown of the amounts of each type of cost and loss.<br>However, to retain clarity on what should be taken into account<br>by FEs when calculating the costs and losses, the ESAs have<br>moved the description and instructions fields for each type of<br>costs and losses in a single field 4.11 on the ‘Amount of gross<br>direct and indirect costs and losses’.<br>The ESAs would like to stress that the information about the<br>amount of costs and losses incurred by the incident is crucial and<br>have retained it mandatory. In the cases where the FE has not<br>incurred costs,theycan indicate ‘0’.|The ESAs have deleted the<br>fields requesting detailed<br>breakdown<br>on<br>the<br>amounts of different types<br>of costs and losses from<br>the final report.|
|Optional data<br>fields|Several respondents suggested to change particular data<br>fields (fields 10, 11, 12, 18, 19, 20 in Annex IV) from<br>mandatory to optional, as a threat report without these<br>fields is still valuable and each field adds time to prepare<br>the report.|The reporting of significant cyber threats is of a voluntary nature<br>and the provided template is very simple and streamlined<br>requesting the very basic information about the cyber threats.<br>Accordingly, to ensure data quality and receive meaningful|Change of data fields 10, 11<br>and 12 of Annex IV from<br>mandatory to conditional<br>(where the information is<br>available)|

<!-- page 122 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||Several respondents also suggested that all fields should<br>be optional, except three: information about the FE,<br>description of the threat including causes, and information<br>on remediation.<br>Many respondents supported the approach taken with the<br>consultation paper.|information, the ESAs have retained the mandatory nature of<br>most fields.<br>Nevertheless, to simplify further the template, the ESAs have<br>amended data fields 10-12 of Annex IV that relate to secondary<br>contact person from mandatory to conditional (where the<br>information is available).||
|Confidentiality of<br>data|A few respondents suggested reassuring FEs about the<br>confidentiality of information provided by FEs in cyber<br>threat reports, for instance by specifying where the data<br>will be stored.<br>Two respondents suggested to add a paragraph to Article<br>7 of the ITS with requirements for secure electronic<br>channels for reporting, and a possibility for FEs to evaluate<br>this channel.|This proposal goes beyond the scope of the legal mandate<br>conferred by DORA to the ESAs.<br>Regarding the confidentiality of some data fields, the ESAs would<br>like to clarify that requesting such information is in line with<br>DORA. As already articulated in the general section of this<br>feedback table, the ESAs envisage that the information will be<br>exchanged securely, ensuring data confidentiality, and that<br>receiving authorities are subject to professional secrecy<br>requirements.<br>Finally, reporting channels used by the ESAs have appropriate<br>security measures and controls in place. They are not subject to<br>assessment of FEs.|No change.|
|Significant cyber<br>threat definition|Two respondents asked for a clear definition of significant<br>cyber threats.<br>Two other respondents asked to clarify the difference<br>between incident and threat.|The ESAs would like to clarify that significant cyber threat is<br>defined in DORA. The Commission Delegated Regulation, which<br>will be based on the Commission Delegated Regulation specifying<br>Article 18(3) of Regulation (EU) 2022/2554 provides further<br>information about the nature of these cyber threats. Relatedly,<br>the definition of a major ICT-related incident is provided in DORA<br>and the approach for classifying major incidents set out in the<br>aforementioned Commission Delegated Regulation.<br>Accordingly, no changes have been introduced in the draft RTS<br>and ITS.|No change|

<!-- page 123 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|Description of the<br>significant cyber<br>threat”|A few respondents suggested requesting information<br>about the modus operandi of the threat, if known.<br>A few respondents suggested removing the risks arising<br>from the threat, as the topic is already covered in data field<br>15 “Information about potential impact”.<br>Several respondents suggested removing the information<br>about vulnerabilities, which in their view are confidential.<br>Several respondents suggested that the information on<br>vulnerabilities be requested only at an abstract level, to<br>avoid risk of leakage of the notification.<br>A few respondents suggested adding a data field for the<br>source of information about the threat.<br>One respondent identified a typo (duplicative entry and<br>suggested deletingit)|The ESAs would like to clarify that data field 14 covers the most<br>relevant parts of information about the significant cyber threat<br>related to the FE.<br>The ESAs disagree that the ‘probability’ of materialisation, which<br>is part of the risk assessment, is important since together with<br>data field 15 about the ’impact’ define the risk with its two<br>dimensions.<br>The ESAs agree with the proposal to capture information about<br>the ‘source of information about the threat’ and included it in<br>Data dield 14 of Annex IV accordingly.<br>Finally, the ESAs have deleted the duplicative entry related to the<br>‘information about the probability of materialisation of the<br>significant cyber threat’|Changes to data field 14 of<br>Annex IV.|
|**Feedback on res**|**ponses toquestion 6(process and format of rep**|**orting)**||
|Aggregated<br>reporting|Many respondents were of the view that it should be<br>possible for ICT third-party providers or for financial<br>groups to submit one aggregated/consolidated report for<br>all affected FEs. They argue that disallowing such<br>aggregated or consolidated reporting will pose reporting<br>burden since:<br>- ICT service providers would have to report the same<br>incident multiple times or would have to answer many<br>questions of FEs within the first hours such that they can<br>fill out reports;<br>- FEs would need to collect all information about the<br>incident from TPPs, including intragroup providers;|The ESAs would like to highlight that the CP already envisaged<br>the possibility that there may be cases where several FEs<br>outsource the incident reporting activities to a third-party service<br>provider, including members within a financial group, in<br>accordance with Article 19(5) of DORA and that in these cases,<br>subject to an agreement between the FEs and their CA, it may be<br>possible for said third-party service providers to provide one<br>report at national level for the FEs supervised by the same CA<br>containing the relevant individual information for each FE that<br>would classify the incident as major.<br>Having assessed the feedback from the respondents and the<br>arguments presented the ESAs have decided to introduce<br>explicitlythepossibilityfor submission byan ICT TPPs or|The ESAs have introduced<br>in the ITS a new Article 7 on<br>aggregated reporting.<br>The ESAs have introduced<br>changes to the instructions<br>fields in Annex II to the ITS<br>clarifying<br>how<br>specific<br>information<br>about<br>the<br>incident<br>should<br>be<br>reported in an aggregated<br>manner.|

<!-- page 124 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
||- Financial groups would need to report the same incident<br>multiple times;<br>- CAs that have to analyse multiple reports of the same<br>incident and face difficulties in aggregating the impact of<br>the incident.<br>Some of these respondents were of the view that the<br>information about the incident should also be reported in<br>an<br>aggregated<br>way<br>without<br>including<br>individual<br>information for each FE.<br>The respondents propose that TPPs and financial groups<br>should be allowed to submit one consolidated report<br>including a list of all affected FEs to reduce the burden and<br>to make incident reporting more efficient.|intragroup TPPs of a single aggregate report for multiple FEs<br>affected by the same incidents. The main rationale for<br>introducing such aggregated reporting is that it provides a<br>holistic overview of the impact of the incident and whether it is<br>of systemic relevance and to decrease the reporting effort by FEs<br>and CAs. The ESAs also took into account that most of the<br>information about the incident is likely to be available to the TPP<br>if the incident originates from it.<br>However, the ESAs have introduced the following conditions to<br>ensure that such aggregated reporting is aligned with the<br>requirements of DORA:<br>- The incident originates or is being caused by a TPP;<br>- The third-party provider provides relevant ICT services to more<br>than one Fem or to a group, in the Member State;<br>- The FEs impacted by the incident have outsourced the<br>reporting obligations to a TPP in accordance with Art. 19(5) of<br>DORA and Article 6 of the draft ITS;<br>- The impact of the incident is assessed for each FE and has been<br>classified as major individually by each FE covered in the<br>aggregated report;<br>- The incident has an impact in a single Member State and the<br>aggregated report relates to FEs, which are supervised by the<br>same CA;<br>- The aggregated report should contain aggregated information<br>about the impact of the incident on all FEs covered in the<br>report;||

<!-- page 125 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|||- The aggregated report should not cover information about<br>significant credit institutions and central counterparties, which<br>should always report individually;<br>- CAs have explicitly permitted aggregated reporting to those<br>FEs;<br>- CAs can request the submission of an individual report from<br>each FE; and<br>- The list of names and LEI codes need to be provided for all FEs<br>covered by the aggregated report.<br>Accordingly, the ESAs have introduced in the ITS a new Article 7<br>on aggregated reporting.<br>The ESAs have also introduced changes to the instructions fields<br>in Annex II to the ITS clarifying how specific information about<br>the incident should be reported in an aggregated manner.||
|Outsourcing of<br>incident<br>reporting|Many respondents pointed out that it should be sufficient<br>if FEs inform CAs just once about existing outsourcing<br>arrangement as well as of any changes but not in case of<br>submission of each incident.<br>One respondent was of the view that the initial<br>notification/general information about the FE provides<br>information about outsourcing arrangements such that<br>further information are not necessary.<br>One respondent is of the view that the ITS should provide<br>clarifications on whether FEs need an authorisation from<br>their CA on the delegation of reporting requirements to<br>third-party service providers and whether this delegation<br>is just based on the contractual relationship between FE<br>and the serviceprovider.|The ESAs agree that it is sufficient to inform CAs ones about name<br>and contact and identification details of the third-party that will<br>submit the report in accordance with Article 19(5) Regulation<br>(EU) 2022/2554. This information must be submitted to the<br>corresponding CA prior to the first report submitted by the<br>specific third-party.<br>The ESAs have amended Article 6 of the draft ITS to reflect on<br>that point better.<br>Regarding the information about the reporting TPP on behalf of<br>the FEs in the initial notification, the ESAs would like to highlight<br>that it serves for identification of the correct submitted of the<br>incident report. Accordingly, provision of prior information about<br>existing outsourcing arrangements is needed whenever a third-|The ESAs have amended<br>Article 6 of the draft ITS by<br>merging<br>the<br>existing<br>paragraphs and clarifying<br>that<br>the<br>outsourcing<br>notification to CAs should<br>happen only once.|

<!-- page 126 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|||party should submit the incident notification or report on behalf<br>of the FE. No change required in the draft ITS.<br>On the prior agreement of CAs with the outsourcing of the<br>reporting of major incidents, it should be noted that CAs are<br>responsible to identity and access management (IAM) for the<br>reporting of major ICT-related incidents. This affects the<br>reporting by any FEs but also the reporting of a third-party, which<br>reports on behalf of any FE under Article 2(2) Regulation (EU)<br>2022/2554. This has also been reflected in Article 6 of the draft<br>ITS.||
|Data accuracy|Some respondents suggest taking into account that data<br>accuracy is not always possible and should only be based<br>on the information at the time of the submission of the<br>reporting since information can be fluid and variable<br>especially in the beginning of an incident. They suggest:<br>-<br>Modify article 1.2 to account for FEs providing<br>complete and accurate information “on a best<br>effort basis” or “to the extent possible”, based<br>on available information at the time of report<br>submission<br>-<br>Delete “accurate” in article 1.3 and refer just to<br>data being not available.<br>One respondent proposes to amend ITS article 1.3 that<br>estimates should be used only when data is not available,<br>rather than “accurate data”.|ESAs want to highlight that Article 1 of the ITS on major incident<br>reporting is developed in such a way that takes into account<br>possible difficulties in providing accurate data at the time of the<br>submission of an incident notification or report.<br>In particular, Article 1(2) requires that the information provided<br>in the incident notification as well as in the intermediate and final<br>reports to be complete and accurate. Article 1(3), however,<br>states if accurate data is not available, which includes cases<br>where no data is available or data is not exact enough to provide<br>accurate information, at the time of the initial notification or the<br>intermediate report, FEs are allowed to refer to estimates based<br>on available data and information to the extent possible. At the<br>latest when the final report is submitted, accurate data must be<br>provided.<br>Accordingly, no changes to the ITS are necessary.|No change.|
|Reporting<br>language|Some respondents point out that English is the default<br>language in many FEs, which is why a possible necessity to<br>translate<br>information<br>into<br>the<br>language<br>of<br>the<br>correspondingnational CA maydelayreporting.|ESAs want to underline that the technical standards will be<br>translated into all EU official languages. The ESAs cannot impose<br>a single language for reporting major ICT-related incidents under<br>DORA.|No change.|

<!-- page 127 -->

|**Topic**|**Summary of responses received**|**ESAs’ analysis**|**Proposed amendments**<br>**to the RTS&ITS**|
|---|---|---|---|
|||In addition, it should be noted that CAs are responsible for the<br>application of the requirements in their jurisdiction, which<br>includes, among others, defining reporting flows and<br>specifications for FEs reporting to CAs, including the language of<br>reporting. Accordingly,no changes to the draft ITS are required.||
|Standardisation<br>reporting process|A few respondents propose a standardised reporting<br>template and reporting portal and ask for information on<br>the reporting format. They suggest having one centralised<br>reporting channel instead of multiple per Member State.<br>Moreover, respondents are of the view that reporting<br>should not be technologically neutral. Standardised<br>specifications for reporting format and interfaces or a<br>common solution for reporting major incidents across all<br>Member States should be established.<br>Furthermore, some respondent expresses concerns that<br>XBRL may be too complex as reporting format and prefers<br>a CSV or JSON solution.|The ESAs want to highlight that the reporting data flow are set<br>out in DORA. The technical solution for reporting of major<br>incidents from FEs to CAs and from CAs to the ESAs and related<br>requirements are outside of the scope of the mandate. The<br>possibility of further harmonisation of reporting is explored in a<br>separate feasibility study concerning the establishment of a<br>single EU Hub for major ICT-related incident reporting according<br>to Article 21 of DORA.<br>Accordingly, the ESAs have not introduced changes to the ITS.|No change.|
|Data precision|Respondent suggested to better align the approach to<br>precision and reporting of numerical values across other<br>DORA standards, notably ITS on Registers of Information<br>of contractual arrangements with ICT third-party<br>providers. Furthermore, respondents suggested to limit<br>data precision to just one decimal for data points with the<br>data type ‘percentage’.|ESAs have aligned the requirements for data precision to align<br>with the DORA ITS on Registers of Information, including by<br>deleting Annex V and reviewed the approach to setting<br>precisions in the reporting of numeric values. In particular it was<br>clarified that (1) all monetary values shall be reporting in units<br>with a possibility to round precision to thousands of units, e.g. a<br>value of 5680 EUR shall be reported as 5680 or 6000, and (2) the<br>precision of ‘percentage’ data points has been reduced to<br>equivalent of one decimal.<br>For clarity, below is an example on how to provide percentage<br>values to provide more clarity on this question.<br>‘Example: if 30.35% are affected, data submitted should be equal<br>to 0.30’|Article 8(1)(a)(i) of the<br>draft ITS has been revised<br>and Annex V has been<br>deleted.|

<!-- page 128 -->
